#!/usr/bin/env python3
"""Pure-Python (standard library only) verifier for one arc cell of a projective Hjelmslev plane.

Usage: python3 verify_arc.py FILE

This copy checks one cell only: m_23(Z25) >= 567.
It builds the ring from its definition, checks the ring axioms, enumerates the canonical
points and lines of PHG(2,R) from scratch, checks every input point, and counts the arc
points on every line with the incidence rule a . x = a0*x0 + a1*x1 + a2*x2 == 0.

Exit status: 0 accepted, 1 mathematical rejection (a line starting with "REJECT: "),
2 usage error or unreadable file.
"""
import sys

# ---- the single cell checked by this copy -------------------------------------------
RING = "Z25"
N_LIM = 23          # arc parameter n: at most n arc points on any line
K_CLAIM = 567        # size of the claimed arc
LIVE_LB = 565       # live lower bound for m_n(R) in arXiv:2409.02099
LIVE_UB = 585       # published upper bound
TABLE = "Table 6"
# -------------------------------------------------------------------------------------


def reject(msg):
    print("REJECT: " + msg)
    return 1


def build_ring(name):
    """Return (q, add, mul, description). Elements are integers 0..q*q-1."""
    if name in ("S4", "T4"):
        q = 4
        # F4 = {0, 1, w, w+1}, coded 0, 1, 2, 3; w^2 = w + 1.
        f4_add = [[a ^ b for b in range(4)] for a in range(4)]
        f4_mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
        f4_sq = [f4_mul[a][a] for a in range(4)]
        skew = name == "T4"
        add = [[0] * 16 for _ in range(16)]
        mul = [[0] * 16 for _ in range(16)]
        for x in range(16):
            a, b = x % 4, x // 4          # x = a + b*X
            for y in range(16):
                c, d = y % 4, y // 4      # y = c + d*X
                add[x][y] = f4_add[a][c] + 4 * f4_add[b][d]
                # (a + bX)(c + dX) = ac + (a d + b sigma(c)) X, sigma = id (S4) or c -> c^2 (T4)
                r0 = f4_mul[a][c]
                r1 = f4_add[f4_mul[a][d]][f4_mul[b][f4_sq[c] if skew else c]]
                mul[x][y] = r0 + 4 * r1
        desc = ("S4 = F4[X]/(X^2), element code a + 4*b means a + b*X with a, b in F4 = {0,1,w,w+1} coded 0,1,2,3"
                if not skew else
                "T4 = F4[X; a->a^2]/(X^2) (skew: X*a = a^2*X), element code a + 4*b means a + b*X with a, b in F4 = {0,1,w,w+1} coded 0,1,2,3")
        return q, add, mul, desc
    if name == "Z25":
        add = [[(a + b) % 25 for b in range(25)] for a in range(25)]
        mul = [[(a * b) % 25 for b in range(25)] for a in range(25)]
        return 5, add, mul, "Z25 = Z/25Z, elements coded by their residues 0..24"
    if name == "S5":
        add = [[0] * 25 for _ in range(25)]
        mul = [[0] * 25 for _ in range(25)]
        for x in range(25):
            a, b = x % 5, x // 5
            for y in range(25):
                c, d = y % 5, y // 5
                add[x][y] = (a + c) % 5 + 5 * ((b + d) % 5)
                mul[x][y] = (a * c) % 5 + 5 * ((a * d + b * c) % 5)
        return 5, add, mul, "S5 = F5[X]/(X^2), element code a + 5*b means a + b*X with a, b in 0..4"
    raise ValueError(name)


def check_ring(q, add, mul):
    """Check the ring axioms from scratch. Returns (units, radical, commutative) or raises ValueError."""
    m = q * q
    zero, one = 0, 1
    for a in range(m):
        if add[zero][a] != a or add[a][zero] != a:
            raise ValueError("0 is not an additive identity")
        if mul[one][a] != a or mul[a][one] != a:
            raise ValueError("1 is not a multiplicative identity")
        if mul[zero][a] != zero or mul[a][zero] != zero:
            raise ValueError("0 is not absorbing")
        if not any(add[a][b] == zero for b in range(m)):
            raise ValueError("element %d has no additive inverse" % a)
        for b in range(m):
            if add[a][b] != add[b][a]:
                raise ValueError("addition is not commutative")
            for c in range(m):
                if add[add[a][b]][c] != add[a][add[b][c]]:
                    raise ValueError("addition is not associative")
                if mul[mul[a][b]][c] != mul[a][mul[b][c]]:
                    raise ValueError("multiplication is not associative")
                if mul[a][add[b][c]] != add[mul[a][b]][mul[a][c]]:
                    raise ValueError("left distributivity fails")
                if mul[add[a][b]][c] != add[mul[a][c]][mul[b][c]]:
                    raise ValueError("right distributivity fails")
    units, left_units, right_units = [], [], []
    for a in range(m):
        if any(mul[a][b] == one and mul[b][a] == one for b in range(m)):
            units.append(a)
        if any(mul[b][a] == one for b in range(m)):
            left_units.append(a)
        if any(mul[a][b] == one for b in range(m)):
            right_units.append(a)
    if len(units) != q * q - q:
        raise ValueError("unit count %d, expected %d" % (len(units), q * q - q))
    if left_units != units or right_units != units:
        raise ValueError("one-sided units differ from two-sided units")
    rad = [a for a in range(m) if a not in units]
    if len(rad) != q:
        raise ValueError("radical size %d, expected %d" % (len(rad), q))
    for a in rad:
        for b in rad:
            if mul[a][b] != zero:
                raise ValueError("radical squared is not zero")
            if add[a][b] not in rad:
                raise ValueError("non-units are not closed under addition")
        for b in range(m):
            if mul[a][b] not in rad or mul[b][a] not in rad:
                raise ValueError("non-units are not an ideal")
    cosets = set()
    seen = set()
    for a in range(m):
        if a not in seen:
            cosets.add(a)
            for r in rad:
                seen.add(add[a][r])
    if len(cosets) != q:
        raise ValueError("residue ring does not have q elements")
    commutative = all(mul[a][b] == mul[b][a] for a in range(m) for b in range(m))
    return units, rad, commutative


def canonical_sets(m, units):
    """Canonical representatives: triples with at least one unit coordinate whose leftmost
    unit coordinate equals 1 (points x*R of the right module R^3_R; line coefficient rows)."""
    us = set(units)
    out = []
    for x0 in range(m):
        for x1 in range(m):
            for x2 in range(m):
                if x0 in us:
                    if x0 == 1:
                        out.append((x0, x1, x2))
                elif x1 in us:
                    if x1 == 1:
                        out.append((x0, x1, x2))
                elif x2 in us:
                    if x2 == 1:
                        out.append((x0, x1, x2))
    return out


def leftmost_unit_index(p, us):
    for i in range(3):
        if p[i] in us:
            return i
    return -1


def parse(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    header_seen = False
    header_k = None
    pts = []
    for idx, raw in enumerate(lines, start=1):
        s = raw.strip()
        if s == "":
            continue
        if s.startswith("#"):
            if header_seen or pts:
                return None, "malformed line %d: unexpected comment line" % idx
            header_seen = True
            tok = s.split()
            want = ["#", "ring=" + RING, "n=%d" % N_LIM]
            if len(tok) != 6 or tok[:3] != want or not tok[3].startswith("k=") \
                    or tok[4] != "live_LB=%d" % LIVE_LB or tok[5] != "live_UB=%d" % LIVE_UB:
                return None, ("malformed line %d: header must be '# ring=%s n=%d k=<k> live_LB=%d live_UB=%d'"
                              % (idx, RING, N_LIM, LIVE_LB, LIVE_UB))
            kk = tok[3][2:]
            if not kk.isdigit():
                return None, "malformed line %d: header k is not a non-negative integer" % idx
            header_k = int(kk)
            continue
        tok = s.split()
        if len(tok) != 3 or not all(t.isdigit() for t in tok):
            return None, "malformed line %d: expected three non-negative integers" % idx
        pts.append((idx, tuple(int(t) for t in tok)))
    if not header_seen:
        return None, "malformed file: missing header line '# ring=%s n=%d k=<k> live_LB=%d live_UB=%d'" % (RING, N_LIM, LIVE_LB, LIVE_UB)
    return (header_k, pts), None


def main(argv):
    if len(argv) != 1:
        print("usage: python3 verify_arc.py FILE")
        return 2
    try:
        parsed, err = parse(argv[0])
    except OSError as e:
        print("usage: cannot read %s: %s" % (argv[0], e.strerror))
        return 2

    q, add, mul, desc = build_ring(RING)
    m = q * q
    try:
        units, rad, commutative = check_ring(q, add, mul)
    except ValueError as e:
        return reject("ring axiom check failed for %s: %s" % (RING, e))
    us = set(units)
    print("Python verifier: ring %s: %s" % (RING, desc))
    print("Python verifier: ring axioms OK: addition abelian group, multiplication associative, both distributive laws, "
          "identity 1, units=%d == q^2-q=%d, radical=%d elements with radical^2=0, residue field of size %d, commutative=%s"
          % (len(units), q * q - q, len(rad), q, "yes" if commutative else "no"))
    if RING == "T4":
        print("Python verifier: T4 left/right multiplication: X*w = %d, w*X = %d (points are free rank-1 right submodules, "
              "scaled on the right; lines are given by left coefficient rows)" % (mul[4][2], mul[2][4]))

    def dot0(a, x):
        return add[add[mul[a[0]][x[0]]][mul[a[1]][x[1]]]][mul[a[2]][x[2]]] == 0

    P = canonical_sets(m, units)
    L = list(P)
    expect_pl = q * q * (q * q + q + 1)
    if len(P) != expect_pl:
        return reject("enumerated %d canonical points, expected %d" % (len(P), expect_pl))
    line_size = q * (q + 1)
    for a in L:
        c = sum(1 for x in P if dot0(a, x))
        if c != line_size:
            return reject("a line contains %d points, expected %d" % (c, line_size))
    print("Python verifier: PHG(2,%s): canonical points=%d, lines=%d, each line has %d points"
          % (RING, len(P), len(L), line_size))

    if err:
        return reject(err)
    header_k, rows = parsed

    arc = []
    seen = {}
    for ln, p in rows:
        for v in p:
            if v >= m:
                return reject("ring element out of range at line %d: %d is not in 0..%d" % (ln, v, m - 1))
        i = leftmost_unit_index(p, us)
        if i < 0:
            return reject("point at line %d is not a free point: (%d %d %d) has no unit coordinate" % ((ln,) + p))
        if p[i] != 1:
            return reject("point at line %d is not canonical: (%d %d %d), leftmost unit coordinate is %d, not 1" % ((ln,) + p + (p[i],)))
        if p in seen:
            return reject("duplicate point at line %d: (%d %d %d) already appears at line %d" % ((ln,) + p + (seen[p],)))
        seen[p] = ln
        arc.append(p)
    k = len(arc)
    if header_k != k:
        return reject("header k=%d does not equal the number of listed points %d" % (header_k, k))

    max_on_line = 0
    worst = None
    spectrum = {}
    for a in L:
        c = sum(1 for x in arc if dot0(a, x))
        spectrum[c] = spectrum.get(c, 0) + 1
        if c > max_on_line:
            max_on_line = c
            worst = a
    print("Python verifier: listed points=%d, all canonical and distinct; incidence checked over all %d lines; "
          "max_on_line=%d; line spectrum %s" % (k, len(L), max_on_line, dict(sorted(spectrum.items()))))
    if max_on_line > N_LIM:
        return reject("max_on_line %d exceeds n=%d (line (%d %d %d) contains %d arc points)" % ((max_on_line, N_LIM) + worst + (max_on_line,)))
    if k > LIVE_UB:
        return reject("arc size k=%d exceeds the published upper bound %d" % (k, LIVE_UB))
    if not k > LIVE_LB:
        return reject("arc size k=%d is not strictly greater than the live lower bound %d" % (k, LIVE_LB))
    if k != K_CLAIM:
        return reject("arc size k=%d does not equal the claimed size %d" % (k, K_CLAIM))
    print("ACCEPT: (%d,%d)-arc of PHG(2,%s): %d distinct canonical points, max_on_line=%d <= %d over all %d lines, "
          "and k=%d > %d (live lower bound, arXiv:2409.02099 %s)"
          % (k, N_LIM, RING, k, max_on_line, N_LIM, len(L), k, LIVE_LB, TABLE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
