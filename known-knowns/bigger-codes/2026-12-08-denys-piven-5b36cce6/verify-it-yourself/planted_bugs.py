"""Negative controls: three broken copies of the object, each of which check_cw.py must reject.
Usage: python3 planted_bugs.py OBJECT n d w   (prints PLANTED_BUGS: PASS when all are rejected)"""
import os, subprocess, sys, tempfile

obj, n, d, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
lines = [l.rstrip("\n") for l in open(obj) if l.strip() and not l.startswith("#")]
here = os.path.dirname(os.path.abspath(__file__))


def near(word):
    # swap one 1 and one 0: same weight, distance 2 from the original word
    i, j = word.index("1"), word.index("0")
    s = list(word); s[i], s[j] = "0", "1"
    return "".join(s)


def wrong_weight(word):
    j = word.index("0")
    return word[:j] + "1" + word[j + 1:]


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
