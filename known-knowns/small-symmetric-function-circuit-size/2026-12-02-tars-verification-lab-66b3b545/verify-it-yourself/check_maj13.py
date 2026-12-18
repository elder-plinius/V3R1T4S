#!/usr/bin/env python3
"""Standalone checker for a B2 straight-line program computing MAJ_13.
MAJ_13(x1..x13) = [x1+...+x13 > 13/2] = [popcount >= 7].
Format: header 'n G m', input names, G lines 'out in1 in2 tttt', then the output wire.
TRUTH-TABLE CONVENTION: tttt = f(0,0) f(0,1) f(1,0) f(1,1), first argument = value of in1, second = value of in2,
i.e. the gate output is tttt[2*in1 + in2].
Usage: python3 check_maj13.py FILE [EXPECTED_GATES] [--reversed-table]
  EXPECTED_GATES defaults to 40 (the claim); use 46 for the published calibration file.
  --reversed-table reads every table as f(0,0) f(1,0) f(0,1) f(1,1) instead (tttt[2*in2 + in1]) and only
  reports the number of wrong inputs (a convention test, no PASS/FAIL line).
Python 3, standard library only.
"""
import sys

def load(path):
    raw = open(path, encoding="utf-8").read().splitlines()
    lines = [l.split() for l in raw if l.strip()]
    if not lines:
        return None, "empty file"
    try:
        n, G, m = map(int, lines[0])
    except ValueError:
        return None, "bad header %r" % lines[0]
    if n != 13 or m != 1 or G < 1 or len(lines) < 2 + G + 1:
        return None, "bad header or truncated file %r" % lines[0]
    names = lines[1]
    if len(names) != 13 or len(set(names)) != 13:
        return None, "expected 13 distinct input names"
    body = lines[2:2 + G]
    outs = [w for l in lines[2 + G:] for w in l]
    if len(body) != G or len(outs) != 1:
        return None, "gate-line count or output count mismatch"
    defined = set(names); prog = []
    for l in body:
        if len(l) != 4 or len(l[3]) != 4 or set(l[3]) - set("01"):
            return None, "bad gate line %r" % l
        out, a, b, tt = l
        if a not in defined or b not in defined:
            return None, "use before definition %r" % l
        if out in defined:
            return None, "redefined wire %s" % out
        defined.add(out); prog.append((out, a, b, tt))
    if outs[0] not in defined:
        return None, "unknown output %s" % outs[0]
    return (names, prog, outs[0], G), None

def mismatches(names, prog, outw, reversed_table):
    bad = 0
    for x in range(1 << 13):
        v = {nm: (x >> k) & 1 for k, nm in enumerate(names)}
        for out, a, b, tt in prog:
            idx = 2 * v[b] + v[a] if reversed_table else 2 * v[a] + v[b]
            v[out] = int(tt[idx])
        if v[outw] != (1 if bin(x).count("1") >= 7 else 0):
            bad += 1
    return bad

def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    rev = "--reversed-table" in argv
    if not args:
        print("usage: python3 check_maj13.py FILE [EXPECTED_GATES] [--reversed-table]"); print("FAIL"); return 1
    expected = int(args[1]) if len(args) > 1 else 40
    parsed, err = load(args[0])
    if err:
        print(err); print("FAIL"); return 1
    names, prog, outw, G = parsed
    bad = mismatches(names, prog, outw, rev)
    if rev:
        print("reversed-table gates", G, "mismatches", bad, "inputs_checked", 1 << 13)
        return 0
    print("gates", G, "mismatches", bad, "inputs_checked", 1 << 13)
    ok = bad == 0 and G == expected
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
