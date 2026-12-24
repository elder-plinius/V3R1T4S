"""Check one row: python3 verify.py INSTANCE.wcnf.xz OBJECT EXPECTED_COST MUST_BE_BELOW      (Python standard library only)
OBJECT is <hash>.sol.xz ('v' and one signed literal per variable 1..n) or <hash>.bits.xz (compact form, rebuilt by decode.py).
Formats read: new ('h' = hard clause) and old ('p wcnf n m top', weight >= top = hard). The instance is read once as a stream:
every hard clause needs a true literal, and the cost is the total weight of soft clauses without one.
Prints 'hard H broken B soft S cost C', then PASS or FAIL. PASS: every variable assigned exactly once, B = 0,
C = EXPECTED_COST and C < MUST_BE_BELOW."""
import lzma, os, sys

def read_object(inst, obj):
    if obj.endswith('.bits.xz'):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import decode
        return decode.decode(inst, obj)
    toks = lzma.open(obj, 'rb').read().split()
    if not toks or toks[0] != b'v': raise ValueError('object must start with v')
    if len(toks) == 2 and toks[1].strip(b'01') == b'':   # compact form (MaxSAT Evaluation 2022+): one character per variable, 1 = true
        return bytearray([2]) + bytes(c == 49 for c in toks[1])
    n = len(toks) - 1; val = bytearray([2]) * (n + 1)
    for t in toks[1:]:
        x = int(t); v = abs(x)
        if x == 0 or v > n or val[v] != 2: raise ValueError('variable %d missing, repeated or out of range' % v)
        val[v] = x > 0
    return val

def check(inst, val):
    n = len(val) - 1; hard = broken = soft = cost = 0; top = None; seen = 0
    with lzma.open(inst, 'rb') as f:
        for line in f:
            c = line[:1]
            if c == b'c' or not line.strip(): continue
            t = line.split()
            if c == b'p': top = int(t[4]); seen = max(seen, int(t[2])); continue
            if t[-1] != b'0': raise ValueError('clause without closing 0')
            ok = False
            for s in t[1:-1]:
                x = int(s); v = x if x > 0 else -x
                if v > seen: seen = v
                if v > n: raise ValueError('variable %d not in the object' % v)
                if (val[v] == 1) == (x > 0): ok = True
            if c == b'h' or (top is not None and int(t[0]) >= top):
                hard += 1; broken += not ok
            else:
                soft += 1; cost += 0 if ok else int(t[0])
    if seen != n: raise ValueError('object has %d variables, the file has %d' % (n, seen))
    return hard, broken, soft, cost

if __name__ == '__main__':
    inst, obj, want, below = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    try: h, b, s, c = check(inst, read_object(inst, obj))
    except (ValueError, AssertionError, OverflowError, IndexError) as e: print('INVALID:', e); print('FAIL'); sys.exit(1)
    print('hard %d broken %d soft %d cost %d' % (h, b, s, c))
    good = b == 0 and c == want and c < below
    print('PASS' if good else 'FAIL'); sys.exit(0 if good else 1)
