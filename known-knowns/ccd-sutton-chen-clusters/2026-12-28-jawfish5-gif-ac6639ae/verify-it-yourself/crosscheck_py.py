#!/usr/bin/env python3
"""Independent pure-stdlib Python cross-check of the Sutton-Chen p2 audit table.

Recomputes, for every posted point file, the block-1 energy with the true Doye-Wales 1998
parameters (12-6: n=12 m=6 c=144.41; 9-6: n=9 m=6 c=39.432; 10-8: n=10 m=8 c=34.408) using
plain Python floats and math.fsum, and checks it against the parsed_E column of
object/sc_p2_audit.csv (tolerance 1e-6). It also re-derives the reproduced_1e-4 flags from
those energies and the table values, checks the table_E column against the table pages,
checks the CSV shape (234 rows, 8 fields, flags yes/no), and checks polished_E <= parsed_E.
It does not polish; polishing is done by the C verifier. Exit 0 only if everything agrees.
"""
import csv, math, os, re, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "baselines"
OBJ = sys.argv[2] if len(sys.argv) > 2 else "object/sc_p2_audit.csv"
P = {"12-6": (12, 6, 144.41), "9-6": (9, 6, 39.432), "10-8": (10, 8, 34.408)}


def energy(coords, n, m, c):
    N = len(coords)
    rho = [0.0] * N
    rep = []
    for i in range(N):
        xi, yi, zi = coords[i]
        for j in range(i + 1, N):
            dx, dy, dz = xi - coords[j][0], yi - coords[j][1], zi - coords[j][2]
            r2 = dx * dx + dy * dy + dz * dz
            rep.append(r2 ** (-0.5 * n))
            rm = r2 ** (-0.5 * m)
            rho[i] += rm
            rho[j] += rm
    return math.fsum(rep) - c * math.fsum(math.sqrt(r) for r in rho)


def table(variant):
    text = open(os.path.join(BASE, "table.%s.html" % variant), encoding="latin-1").read()
    cells = re.findall(r"<TD[^>]*>(.*?)</TD>", text, flags=re.S | re.I)
    vals = [re.sub(r"<[^>]*>", "", c).strip() for c in cells]
    out = {}
    for k in range(len(vals) - 1):
        if re.fullmatch(r"\d+", vals[k]) and re.fullmatch(r"-?\d+\.\d+", vals[k + 1]):
            out[int(vals[k])] = float(vals[k + 1])
    return out


def block1(variant, N):
    lines = [l for l in open(os.path.join(BASE, "points", variant, str(N))).read().splitlines() if l.strip()]
    return [[float(x) for x in l.split()] for l in lines[1:1 + N]]


def main():
    rows = list(csv.reader(open(OBJ, newline="")))
    header = rows[0]
    want = ["variant", "N", "table_E", "parsed_E", "polished_E", "reproduced_1e-4", "drop_gt_1e-3", "note"]
    bad = 0
    if header != want:
        print("PY: header mismatch", header); bad += 1
    data = rows[1:]
    if len(data) != 234 or any(len(r) != 8 for r in data):
        print("PY: expected 234 rows of 8 fields"); bad += 1
    tables = {v: table(v) for v in P}
    worst = 0.0
    flagged = []
    seen = set()
    for r in data:
        if len(r) != 8:
            continue
        v, N = r[0], int(r[1])
        seen.add((v, N))
        if v not in P or not 3 <= N <= 80:
            print("PY: bad key", v, N); bad += 1; continue
        if abs(tables[v][N] - float(r[2])) > 1e-9:
            print("PY: table_E mismatch", v, N, tables[v][N], r[2]); bad += 1
        coords = block1(v, N)
        if len(coords) != N:
            print("PY: short block", v, N); bad += 1; continue
        e = energy(coords, *P[v])
        d = abs(e - float(r[3]))
        worst = max(worst, d)
        if d > 1e-6:
            print("PY: parsed_E mismatch", v, N, repr(e), r[3]); bad += 1
        repro = "yes" if abs(e - tables[v][N]) <= 1e-4 else "no"
        if repro != r[5]:
            print("PY: reproduced flag mismatch", v, N, repro, r[5]); bad += 1
        if r[5] == "no":
            flagged.append("%s/%d" % (v, N))
        if r[5] not in ("yes", "no") or r[6] not in ("yes", "no"):
            print("PY: flag not yes/no", v, N); bad += 1
        if float(r[4]) > float(r[3]) + 1e-6:
            print("PY: polished_E above parsed_E", v, N); bad += 1
        if r[6] == "yes" and not (tables[v][N] - float(r[4]) > 1e-3):
            print("PY: drop flag inconsistent", v, N); bad += 1
    if len(seen) != 234:
        print("PY: duplicate or missing keys"); bad += 1
    if sorted(flagged) != ["10-8/21", "9-6/23"] or any(len(r) == 8 and r[6] != "no" for r in data):
        print("PY: expected exactly 2 failing files (9-6/23 and 10-8/21) and no polished drops"); bad += 1
    fmt = [r for r in data if len(r) == 8 and r[0] == "10-8" and r[1] == "12"]
    if len(fmt) != 1 or fmt[0][5] != "yes" or "format defect only" not in fmt[0][7]:
        print("PY: expected 10-8/12 to reproduce and be recorded as a format defect only"); bad += 1
    print("PY: %d rows; max |Python block-1 energy - parsed_E| = %.2e (tolerance 1e-6)" % (len(data), worst))
    print("PY: rows with reproduced_1e-4 = no: %s" % (", ".join(flagged) if flagged else "none"))
    print("PY: rows with drop_gt_1e-3 = yes: %s" % (", ".join("%s/%s" % (r[0], r[1]) for r in data if len(r) == 8 and r[6] == "yes") or "none"))
    if bad:
        print("PY: FAIL (%d problems)" % bad); return 1
    print("PY: OK"); return 0


if __name__ == "__main__":
    sys.exit(main())
