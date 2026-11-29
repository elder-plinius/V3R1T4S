"""Task E: pseudo-Latin representability of instances, on full lists and on lists restricted to stable pairs.

  python -I represent_E.py FILE [FILE ...]
A file is an instance (.prefs: men's lists then women's lists) or a pseudo-Latin matrix (.txt in built/).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402


def load(path):
    if path.endswith(".prefs"):
        return T.read_prefs(path), None
    P = [[int(x) for x in ln.split()] for ln in open(path, encoding="utf-8") if ln.strip() and not ln.startswith("#")]
    return T.pl_instance(P), P


for path in sys.argv[1:]:
    inst, P = load(path)
    n = inst[0]
    full_ok, M, cyc = T.pl_representable(inst)
    if full_ok:
        assert T.pl_instance(M) == inst          # the matrix found reads back to the same lists
    c, pairs = T.stable_pairs(inst)
    st_ok, M2, cyc2 = T.pl_representable(inst, pairs)
    if not full_ok:
        cyc_txt = " -> ".join("(m%d,w%d)" % (i + 1, j + 1) for i, j in cyc)
    name = path.replace("\\", "/").split("/")[-2:]
    print("%s: order %d, %d stable matchings, %d stable pairs" % ("/".join(name), n, c, len(pairs)))
    print("  full lists: %s" % ("pseudo-Latin representable (a matrix was built and reads back to the same lists)"
                                if full_ok else "NOT representable; a cycle of length %d: %s" % (len(cyc), cyc_txt)))
    if st_ok:
        print("  lists restricted to stable pairs: representable")
    else:
        print("  lists restricted to stable pairs: NOT representable; cycle of length %d: %s"
              % (len(cyc2), " -> ".join("(m%d,w%d)" % (i + 1, j + 1) for i, j in cyc2)))
    sys.stdout.flush()
