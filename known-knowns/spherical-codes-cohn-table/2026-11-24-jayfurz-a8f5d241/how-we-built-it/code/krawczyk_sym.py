#!/usr/bin/env python3
"""krawczyk_sym.py: computer-assisted existence proof for a code with an exact contact structure, for a code whose
symmetry group consists of commuting involutions (half-turns and reflections), using ball arithmetic (python-flint).

Why: the full contact system (one equation per point and one per contact pair, unknowns: all coordinates and c) of
such a code can have more equations than unknowns, and then a square interval test does not apply. Restricted to
configurations with the same symmetry it can be square.

Input: config.txt, contacts.txt, cosine.txt as written by refine.py --export (N points in R^d, 0-based contact
pairs, c as a decimal string).

Steps.
 1 (floating point, only to set things up) Find the orthogonal maps Q that permute the points of the saved
   configuration. Require: each Q is symmetric (an involution) and all Q commute. Find an orthogonal frame V in
   which every Q is a diagonal matrix of signs D_g. Split the points into orbits and pick one representative per
   orbit; point i is then written as (representative r(i)) . D_{g(i)}. Require: the set of contact pairs is mapped
   to itself by every permutation; split it into orbits and pick one representative pair per orbit.
 2 Reduced system. Unknowns: the coordinates of the representatives in the frame V (a coordinate is dropped and
   held at 0 if some group element fixing the representative changes its sign) and c. Equations: |y_r|^2 = 1 for
   every representative, <x_i, x_j> = c for every representative contact pair, where every point is its
   representative times its sign matrix. Require: as many equations as unknowns.
 3 Newton's method on the reduced system in ball arithmetic from the saved configuration (rotated by V), then the
   Krawczyk test on a box of radius 10^-K around the result: if K(X) = x0 - Y F(x0) + (I - Y F'(X)) (X - x0) lies in
   the interior of X, the reduced system has exactly one zero in X.
 4 Consequences. (a) and (b) hold identically in the unknowns; (c), (d), (e) are checked with balls over the
   whole box:
   (a) the zero gives N points x_i = y_r(i) D_g(i), all of norm exactly 1 (D_g is a sign matrix);
   (b) every contact pair {i, j} has the same two representatives (r(i), r(j)) and the same product of sign
       vectors D_g(i) D_g(j) as one of the representative pairs. Since x_i = y_r(i) D_g(i), the inner product
       <x_i, x_j> = sum_q y_r(i)[q] y_r(j)[q] (D_g(i) D_g(j))[q] is then the same polynomial in the unknowns as
       that of the representative pair, so all contact pairs have inner product exactly c^ (the c-coordinate of
       the zero). This is an exact check on integers (the tables r, g and the signs); it does not use the
       permutations or any floating-point number;
   (c) every other pair has inner product below c - 1e-8 on the box, so c^ is the largest inner product;
   (d) with J the Jacobian of the FULL contact system (all coordinates and c) and R the d(d-1)/2 infinitesimal
       rotations, the balls for det((J;R)^T (J;R)) and for det(R R^T) over the box exclude 0. The rotations are in
       the kernel of J and are independent, so J has rank N d + 1 - d(d-1)/2 at the zero: the full contact
       structure is infinitesimally rigid there.
   (e) the Gram matrix of the saved configuration and c of cosine.txt lie within the printed distances of the
       box; both distances must be at most 10^-(K-5).
Prints KRAWCZYK_SYM: PASS only if the test of step 3 succeeds and (b), (c), (d), (e) hold ((a) follows from the
reduced equations); NOT APPLICABLE if a requirement of step 1 or 2 fails or contacts.txt is malformed.
The script proves nothing about which polynomial c^ satisfies.
Usage: krawczyk_sym.py d N folder [--rdigits K]     (default K = decimals of cosine.txt minus 40)
"""
import sys, argparse, itertools, time
import numpy as np
from flint import arb, arb_mat, ctx

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

ap = argparse.ArgumentParser()
ap.add_argument('d', type=int); ap.add_argument('N', type=int); ap.add_argument('dir')
ap.add_argument('--rdigits', type=int, default=None)
a = ap.parse_args()
d, N = a.d, a.N
t0 = time.time()

def stop(msg):
    print('KRAWCZYK_SYM: NOT APPLICABLE (%s)' % msg)
    sys.exit(2)

def l10(x):
    """log10 of an upper bound of |x|, rounded UP to one decimal (so that "at most 10^value" stays true)."""
    import math
    u = x.abs_upper()
    return float('-inf') if u == 0 else math.ceil(float((u.log() / arb(10).log()).upper().str(15, radius=False)) * 10) / 10

cstr = open(a.dir + '/cosine.txt').read().strip()
P = len(cstr.split('.')[1])
K = a.rdigits if a.rdigits is not None else P - 40
rows = [l.split() for l in open(a.dir + '/config.txt') if l.strip()]
assert len(rows) == N and all(len(r) == d for r in rows)
try:
    pairs = sorted(tuple(int(t) for t in l.split()) for l in open(a.dir + '/contacts.txt') if l.strip())
except ValueError:
    stop('contacts.txt must hold distinct pairs i j with 0 <= i < j < N')
pset = set(pairs)
if len(pset) != len(pairs) or any(len(p_) != 2 or not (0 <= p_[0] < p_[1] < N) for p_ in pairs):
    stop('contacts.txt must hold distinct pairs i j with 0 <= i < j < N')
Xd = np.array([[float(t) for t in r] for r in rows])

# ---- step 1: symmetry group in floating point
G = Xd @ Xd.T
frame = [0]
while len(frame) < d:
    best, bi = -1, None
    for i in range(N):
        if i in frame:
            continue
        s = np.linalg.svd(Xd[frame + [i]], compute_uv=False)[-1]
        if s > best:
            best, bi = s, i
    frame.append(bi)
Finv = np.linalg.inv(Xd[frame])
group = []
def rec(assign):
    k = len(assign)
    if k == d:
        Q = Finv @ Xd[assign]
        if abs(np.linalg.norm(Q @ Q.T - np.eye(d))) > 1e-6:
            return
        Dm = (Xd @ Q) @ Xd.T
        perm = Dm.argmax(axis=1)
        if np.all(Dm[np.arange(N), perm] > 1 - 1e-9) and len(set(perm.tolist())) == N:
            group.append((tuple(int(t) for t in perm), Q))
        return
    for t in range(N):
        if t in assign:
            continue
        if all(abs(G[t, assign[l]] - G[frame[k], frame[l]]) < 1e-9 for l in range(k)):
            rec(assign + [t])
rec([])
print('row (%d,%d): %d contact pairs; orthogonal maps permuting the points (floating point): %d' % (d, N, len(pairs), len(group)))
for perm, Q in group:
    if np.linalg.norm(Q - Q.T) > 1e-6:
        stop('a symmetry is not an involution')
for (p1, Q1), (p2, Q2) in itertools.combinations(group, 2):
    if np.linalg.norm(Q1 @ Q2 - Q2 @ Q1) > 1e-6:
        stop('two symmetries do not commute')
w = np.linspace(1.0, 2.0, len(group))
S = sum(wi * Q for wi, (perm, Q) in zip(w, group))
ev, V = np.linalg.eigh((S + S.T) / 2)
signs = []
for perm, Q in group:
    Dg = V.T @ Q @ V
    if np.linalg.norm(Dg - np.diag(np.round(np.diag(Dg)))) > 1e-6 or not np.allclose(np.abs(np.round(np.diag(Dg))), 1):
        stop('the symmetries are not simultaneously diagonal with signs')
    signs.append(tuple(int(round(t)) for t in np.diag(Dg)))
perms = [perm for perm, Q in group]
print('sign matrices of the group in the frame V:', sorted(set(signs)))
# orbits of points: point i = representative r(i) mapped by group element g(i)   (x_{perm[i]} = x_i Q)
rep = [None] * N; gidx = [None] * N
reps = []
for i in range(N):
    if rep[i] is None:
        reps.append(i)
        for k, perm in enumerate(perms):
            j = perm[i]
            if rep[j] is None:
                rep[j] = i; gidx[j] = k
for perm in perms:
    if set((min(perm[i], perm[j]), max(perm[i], perm[j])) for i, j in pairs) != pset:
        stop('the contact pairs are not mapped to themselves')
seen = set(); rep_pairs = []
for (i, j) in pairs:
    if (i, j) in seen:
        continue
    rep_pairs.append((i, j))
    for perm in perms:
        seen.add((min(perm[i], perm[j]), max(perm[i], perm[j])))
# free coordinates of the representatives
free = []
for r in reps:
    stab = [k for k, perm in enumerate(perms) if perm[r] == r]
    for q in range(d):
        if all(signs[k][q] == 1 for k in stab):
            free.append((r, q))
col = {v: k for k, v in enumerate(free)}
n = len(free) + 1
m = len(reps) + len(rep_pairs)
print('orbits of points: %d; orbits of contact pairs: %d; reduced system: %d equations, %d unknowns' % (len(reps), len(rep_pairs), m, n))
if m != n:
    stop('the reduced system is not square')

# ---- step 2/3: reduced system in ball arithmetic
def point(Y, i):
    """Point i from the table Y of representative coordinates: y_rep(i) times the sign matrix of g(i)."""
    r, k = rep[i], gidx[i]
    return [Y[r][q] * signs[k][q] for q in range(d)]

def build(Y, c):
    F = arb_mat(n, 1); J = arb_mat(n, n)
    for e, r in enumerate(reps):
        s = arb(0)
        for q in range(d):
            s += Y[r][q] * Y[r][q]
            if (r, q) in col:
                J[e, col[(r, q)]] = 2 * Y[r][q]
        F[e, 0] = s - 1
    for e2, (i, j) in enumerate(rep_pairs):
        e = len(reps) + e2
        xi, xj = point(Y, i), point(Y, j)
        s = arb(0)
        for q in range(d):
            s += xi[q] * xj[q]
        # derivative with respect to the coordinates of the representatives (chain rule through the signs)
        for q in range(d):
            ri, ki = rep[i], gidx[i]
            rj, kj = rep[j], gidx[j]
            if (ri, q) in col:
                J[e, col[(ri, q)]] = J[e, col[(ri, q)]] + signs[ki][q] * xj[q]
            if (rj, q) in col:
                J[e, col[(rj, q)]] = J[e, col[(rj, q)]] + signs[kj][q] * xi[q]
        J[e, n - 1] = arb(-1)
        F[e, 0] = s - c
    return F, J

target_bits = int((P + 30) * 3.3219280948873626)
ctx.prec = target_bits + 128
Xs = [[arb(t) for t in r] for r in rows]
Va = [[arb(float(V[p][q])) for q in range(d)] for p in range(d)]
Y = {}
for r in reps:
    Y[r] = [sum((Xs[r][p] * Va[p][q] for p in range(d)), arb(0)).mid() if (r, q) in col else arb(0) for q in range(d)]
c = arb(cstr)
for it in range(200):
    F, J = build(Y, c)
    res = max(l10(F[e, 0]) for e in range(n))
    if res <= -(P + 25):
        break
    # precision: the frame V is only a floating-point rotation, so the start is off by about 1e-16; Newton doubles
    delta = J.solve(F)
    for (r, q), k in col.items():
        Y[r][q] = (Y[r][q] - delta[k, 0]).mid()
    c = (c - delta[n - 1, 0]).mid()
print('Newton on the reduced system: %d steps, largest |equation| 10^%.1f' % (it, res))
rad = arb(10) ** (-K)
F0, J0 = build(Y, c)
Yinv = J0.inv()
Yinv = arb_mat(n, n, [Yinv[i, j].mid() for i in range(n) for j in range(n)])
YB = {r: [(Y[r][q] + arb(0, 1) * rad) if (r, q) in col else Y[r][q] for q in range(d)] for r in reps}
cB = c + arb(0, 1) * rad
_, JB = build(YB, cB)
I = arb_mat(n, n, [arb(1) if i == j else arb(0) for i in range(n) for j in range(n)])
M = I - Yinv * JB
box = arb_mat(n, 1, [arb(0, 1) * rad for _ in range(n)])
Kx = (Yinv * F0) * arb(-1) + M * box
worst = max(l10(Kx[i, 0] / rad) for i in range(n))
inside = all(Kx[i, 0].abs_upper() < rad for i in range(n))
print('Krawczyk: box radius 10^-%d; largest |K(X) - x0| / radius is at most 10^%.1f (must be below 10^0): %s' % (K, worst, inside))

# ---- step 4
XB = [point(YB, i) for i in range(N)]
# (b) every contact pair has the representatives and the sign product of a representative pair (exact, integers)
def key(i, j):
    """(two representatives in increasing order, product of the two sign vectors): determines <x_i, x_j> as a
    polynomial in the unknowns, because point i is y_rep[i] times the sign vector signs[gidx[i]]."""
    prod = tuple(signs[gidx[i]][q] * signs[gidx[j]][q] for q in range(d))
    return (min(rep[i], rep[j]), max(rep[i], rep[j]), prod)
rep_keys = set(key(a0, b0) for (a0, b0) in rep_pairs)
ok_b = all(key(i, j) in rep_keys for (i, j) in pairs)
print('(b) every one of the %d contact pairs has the two representatives and the sign product of one of the %d '
      'representative pairs: %s' % (len(pairs), len(rep_pairs), ok_b))
# (c) non-contact pairs on the box
gap = None
for i in range(N):
    for j in range(i + 1, N):
        if (i, j) in pset:
            continue
        s = arb(0)
        for q in range(d):
            s += XB[i][q] * XB[j][q]
        g = cB - s
        if gap is None or g.lower() < gap.lower():
            gap = g
ok_c = bool(gap.lower() > arb('1e-8'))
# the lower bound is printed rounded DOWN to 13 decimals, so that "at least" stays true as printed
gap_units = int((gap.lower() * arb(10) ** 13).floor().lower().unique_fmpz())      # in units of 1e-13, rounded down
gap_text = ('-' if gap_units < 0 else '') + '%d.%013d' % divmod(abs(gap_units), 10 ** 13)
print('(c) smallest c - <x_i,x_j> over the %d other pairs on the box: at least %s (must exceed 1e-8): %s'
      % (N * (N - 1) // 2 - len(pairs), gap_text, ok_c))
# (d) rank of the full contact system on the box
nrot = d * (d - 1) // 2
mm = N + len(pairs) + nrot
JJ = arb_mat(mm, N * d + 1)
for i in range(N):
    for q in range(d):
        JJ[i, i * d + q] = 2 * XB[i][q]
for e, (i, j) in enumerate(pairs):
    for q in range(d):
        JJ[N + e, i * d + q] = XB[j][q]
        JJ[N + e, j * d + q] = XB[i][q]
    JJ[N + e, N * d] = arb(-1)
e = N + len(pairs)
for p_ in range(d):
    for q in range(p_ + 1, d):
        for i in range(N):
            JJ[e, i * d + p_] = XB[i][q]
            JJ[e, i * d + q] = -XB[i][p_]
        e += 1
det = (JJ.transpose() * JJ).det()
RR = arb_mat(nrot, N * d + 1, [JJ[N + len(pairs) + a_, b_] for a_ in range(nrot) for b_ in range(N * d + 1)])
detR = (RR * RR.transpose()).det()
ok_d = bool(det.abs_lower() > 0) and bool(detR.abs_lower() > 0)
print('(d) full contact system: %d equations, %d unknowns, %d rotation rows; ball for det((J;R)^T (J;R)) = %s; '
      'ball for det(R R^T) = %s; both exclude 0: %s'
      % (N + len(pairs), N * d + 1, nrot, det.str(10), detR.str(10), ok_d))
# (e) distance to the saved configuration (Gram matrices) and to cosine.txt
gd = arb(0)
for i in range(N):
    for j in range(i, N):
        s1 = arb(0); s2 = arb(0)
        for q in range(d):
            s1 += XB[i][q] * XB[j][q]
            s2 += Xs[i][q] * Xs[j][q]
        df = (s1 - s2).abs_upper()
        if df > gd:
            gd = df
ok_e = (l10(gd) <= -(K - 5)) and (l10(cB - arb(cstr)) <= -(K - 5))
print('(e) largest |Gram entry of the box - Gram entry of the saved configuration| is at most 10^%.1f; '
      '|c of the box - cosine.txt| is at most 10^%.1f; both at most 10^-%d: %s'
      % (l10(gd), l10(cB - arb(cstr)), K - 5, ok_e))
ok = inside and ok_b and ok_c and ok_d and ok_e
print('seconds %.1f' % (time.time() - t0))
if ok:
    print('KRAWCZYK_SYM: PASS: there is an exact code of %d unit vectors in which these %d pairs, and no others, attain '
          'the largest inner product c^; it lies within 10^-%d (in every coordinate of the representatives, in the '
          'frame V, and in c) of the point found by Newton\'s method, and its full contact system has rank %d'
          % (N, len(pairs), K, N * d + 1 - nrot))
else:
    print('KRAWCZYK_SYM: FAIL')
sys.exit(0 if ok else 1)
