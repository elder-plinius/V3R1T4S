"""Negative controls: three broken copies of the object, each of which check_cw.py must reject.
Usage: python3 planted_bugs.py OBJECT n d w   (prints PLANTED_BUGS: PASS when all are rejected)"""
import os, subprocess, sys, tempfile

obj, n, d, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from check_cw import ALPHA, parse_line  # noqa: E402

lines = [l.strip() for l in open(obj) if l.strip() and not l.startswith("#")]
positions = len(lines[0]) != n  # the file's line format (see check_cw.py)


def ones(line):
    x = parse_line(line, n, w)[0]
    return [i for i in range(n) if x >> i & 1]


def write(pos):
    if positions:
        return "".join(ALPHA[i] for i in sorted(pos))
    return "".join("1" if i in pos else "0" for i in range(n))


def near(line):
    # exchange one 1 for one 0: same weight, distance 2 from the original word
    p = ones(line)
    z = next(i for i in range(n) if i not in p)
    return write(p[1:] + [z])


def wrong_weight(line):
    p = ones(line)
    return write(p + [next(i for i in range(n) if i not in p)])


cases = {
    "pair at distance 2": lines + [near(lines[0])],
    "word of wrong weight": lines[:-1] + [wrong_weight(lines[-1])],
    "duplicated word": lines + [lines[len(lines) // 2]],
}
ok = True
for name, body in cases.items():
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write("\n".join(body) + "\n")
    r = subprocess.run([sys.executable, "-I", os.path.join(here, "check_cw.py"), f.name, str(n), str(d), str(w)],
                       capture_output=True, text=True)
    os.unlink(f.name)
    last = r.stdout.strip().splitlines()[-1]
    rejected = r.returncode != 0 and last == "FAIL"
    print("planted bug '%s': %s" % (name, "rejected" if rejected else "NOT REJECTED"))
    ok &= rejected
print("PLANTED_BUGS: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
