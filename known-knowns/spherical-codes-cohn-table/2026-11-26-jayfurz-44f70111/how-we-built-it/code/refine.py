#!/usr/bin/env python3
"""refine.py: refine a posted spherical code on its contact system to high precision.

Definition used (bank target spherical-codes-cohn-table): N unit vectors x_1..x_N in R^d; the cosine of the minimal
angle is c = max_{i<j} <x_i, x_j>. The contact pairs are the pairs that attain c.

Contact system, unknowns (x_1..x_N, c):
    <x_i, x_i> - 1 = 0          for every i
    <x_i, x_j> - c = 0          for every contact pair {i, j}
Points with no contact pair ("rattlers") are reported and left out of the system; below, N counts the points of
the system. Gauge: an orthogonal change of axes Q (from a QR decomposition; it may include a reflection; inner
products are kept) is applied so that point k of the system (k = 0..d-2, in the order of the file) has
zero coordinates k+1..d-1; those d(d-1)/2 coordinates are held at 0 and are not unknowns. Free unknowns:
n = N d - d(d-1)/2 + 1. (Both counts are for a system of at least d - 1 points; for d = 3 that is any system
with a contact pair. With fewer points only the coordinates named above of points that exist are held at 0, and
n is larger.) "Rigid" here means: the Jacobian of the contact system with respect to the n free unknowns has
rank n.

Steps: (1) the contact pairs are the pairs within --tol of the largest inner product of the posted coordinates;
double precision Gauss-Newton on that system; the pairs are determined again at the converged point (and the
system solved again if they changed); (2) Newton on the normal equations in ball arithmetic (python-flint arb),
working precision roughly doubled each step, midpoints kept, until every equation is below 2^-(digits*log2(10)+64).
The working precision never exceeds a cap, at first target + 64 bits (target = digits*log2(10)+64, rounded down).
If a step made at the cap, from a point whose residual r (in bits) had 2r - 8 >= target, leaves the residual
short of the target, the cap is raised by the shortfall (rounded down) plus 64 bits and the loop goes on; every
such raise is listed in the summary ("cap_raises": [old cap, new cap]);
(3) reported: c, the residual (residual_bits = -log2 of the largest |equation| at the last point), the smallest gap
c - <x_i,x_j> over the non-contact pairs of the system, and the rank test at the last point (rank_ok: the ball
computed for det(J^T J) excludes 0).

Other ways to end. If the Jacobian with respect to the n free unknowns, computed in double precision after step
(1), does not have rank n (singular values above 1e-9 of the largest are counted), or there are fewer equations
than free unknowns, the program writes only prefix.json, without "c" and with the "status"
"not rigid in double precision: no high-precision refinement", and stops: no step (2), no prefix.cfg.txt, no
export. If the loop of step (2) has evaluated the equations more than 60 times without reaching the target, it
makes one more step and stops with "status": "Newton did not converge"; step (3), prefix.cfg.txt and the export
are then still written; "residual_bits" and the rank test are then those of the last evaluation, while "c", the
gap, prefix.cfg.txt and the export are those of the point one step later. Otherwise "status" is "ok". Read
"status" and "residual_bits" before using the output.

Usage: refine.py coordinates.txt --digits 2000 --out prefix [--tol 1e-8] [--export folder]
Writes prefix.json (summary; "c" is the cosine with digits+10 significant digits) and prefix.cfg.txt (refined
coordinates of the points of the system, 60 significant digits). With --export also config.txt (all points, digits+15
significant digits, gauge coordinates written as 0.0), contacts.txt (0-based pairs in the numbering of the posted
file) and cosine.txt (c cut to --digits decimals).
"""
import sys, json, argparse, time
import numpy as np
from flint import arb, arb_mat, ctx


def load(path):
    X = []
    for line in open(path):
        line = line.strip()
        if line:
            X.append([float(t) for t in line.replace(',', ' ').split()])
    return np.array(X)


def contacts_of(X, tol):
    N = X.shape[0]
    G = X @ X.T
    iu = np.triu_indices(N, 1)
    c = G[iu].max()
    pairs = [(int(i), int(j)) for i, j in zip(*iu) if G[i, j] > c - tol]
    return c, pairs


def gn_double(X, pairs, c, iters=50):
    """Gauss-Newton (minimum-norm least squares) in double precision on the contact system."""
    N, d = X.shape
    m = N + len(pairs)
    for it in range(iters):
        F = np.zeros(m)
        J = np.zeros((m, N * d + 1))
        for i in range(N):
            F[i] = X[i] @ X[i] - 1.0
            J[i, i * d:(i + 1) * d] = 2 * X[i]
        for k, (i, j) in enumerate(pairs):
            F[N + k] = X[i] @ X[j] - c
            J[N + k, i * d:(i + 1) * d] = X[j]
            J[N + k, j * d:(j + 1) * d] = X[i]
            J[N + k, N * d] = -1.0
        step = np.linalg.lstsq(J, -F, rcond=1e-11)[0]
        X = X + step[:N * d].reshape(N, d)
        c = c + step[N * d]
        if np.abs(step).max() < 1e-15:
            break
    return X, c, float(np.abs(F).max())


def gauge(X):
    """Apply an orthogonal change of axes Q (from a QR decomposition; it may include a reflection) so that point k
    (k = 0..d-2) has zeros in coordinates k+1..d-1. Returns the transformed points Y = X Q (points are rows), the
    smallest pivot and Q."""
    N, d = X.shape
    A = X[:d - 1]                     # (d-1) x d
    Q, R = np.linalg.qr(A.T, mode='complete')   # A^T = Q R, so A Q = R^T (lower triangular)
    Y = X @ Q
    return Y, float(np.abs(np.diag(R[:d - 1, :d - 1])).min()), Q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('coords')
    ap.add_argument('--digits', type=int, default=1000)
    ap.add_argument('--tol', type=float, default=1e-8)
    ap.add_argument('--out', required=True)
    ap.add_argument('--export', help='folder for config.txt (all points, --digits+15 significant digits), '
                                     'contacts.txt (0-based pairs, numbering of the posted file) and cosine.txt '
                                     '(c truncated to --digits decimals)')
    a = ap.parse_args()
    t0 = time.time()
    X = load(a.coords)
    N, d = X.shape
    X = X / np.linalg.norm(X, axis=1)[:, None]
    c0, pairs = contacts_of(X, a.tol)
    X, c, res = gn_double(X, pairs, c0)
    # contact set again after convergence; if it changed, the system is solved again with the new set, and whether
    # the set then stays the same is recorded as contact_set_stable
    G = X @ X.T
    iu = np.triu_indices(N, 1)
    vals = sorted(((c - G[i, j]), int(i), int(j)) for i, j in zip(*iu))
    pairs2 = [(i, j) for g, i, j in vals if g < a.tol]
    stable = sorted(pairs2) == sorted(pairs)
    if not stable:
        pairs = sorted(pairs2)
        X, c, res = gn_double(X, pairs, c)
        G = X @ X.T
        vals = sorted(((c - G[i, j]), int(i), int(j)) for i, j in zip(*iu))
        pairs2 = [(i, j) for g, i, j in vals if g < a.tol]
        stable = sorted(pairs2) == sorted(pairs)
    M = len(pairs)
    gap_double = min(g for g, i, j in vals if (i, j) not in set(pairs))
    worst_contact = max(abs(g) for g, i, j in vals if (i, j) in set(pairs))
    deg = [0] * N
    for i, j in pairs:
        deg[i] += 1
        deg[j] += 1
    # rattlers (points with no contact pair) are left out of the system
    rattlers = [i for i in range(N) if deg[i] == 0]
    Xfull, pairs_full, Nfull = X.copy(), list(pairs), N
    rattler_gap = None
    bb = list(range(N))
    if rattlers:
        Gf = Xfull @ Xfull.T
        rattler_gap = float(min(c - Gf[i, j] for i in rattlers for j in range(Nfull) if j != i))
        bb = [i for i in range(N) if deg[i] > 0]
        new = {old: k for k, old in enumerate(bb)}
        X = X[bb]
        pairs = [(new[i], new[j]) for i, j in pairs]
        N = len(bb)
    X, gauge_min, Qrot = gauge(X)
    fixed = set((k, q) for k in range(d - 1) for q in range(k + 1, d))
    free = [(i, q) for i in range(N) for q in range(d) if (i, q) not in fixed]
    n = len(free) + 1
    m = N + M
    col = {v: k for k, v in enumerate(free)}
    summary = dict(d=d, N=Nfull, backbone_points=N, contacts=M, equations=m, unknowns=n, contact_degrees=deg,
                   rattlers=rattlers, rattler_min_gap_double=rattler_gap, contact_set_stable=stable,
                   double_residual=res, double_gap_noncontact=gap_double, double_worst_contact=worst_contact,
                   gauge_min_pivot=gauge_min, c_double=repr(float(c)))
    # singular values of the double-precision Jacobian in the free unknowns
    Jd = np.zeros((m, n))
    for i in range(N):
        for q in range(d):
            if (i, q) in col:
                Jd[i, col[(i, q)]] = 2 * X[i, q]
    for k, (i, j) in enumerate(pairs):
        for q in range(d):
            if (i, q) in col:
                Jd[N + k, col[(i, q)]] = X[j, q]
            if (j, q) in col:
                Jd[N + k, col[(j, q)]] = X[i, q]
        Jd[N + k, n - 1] = -1.0
    sv = np.linalg.svd(Jd, compute_uv=False)
    rank_d = int((sv > 1e-9 * sv[0]).sum())
    summary.update(double_rank=rank_d, double_sv_min=float(sv[min(n, m) - 1]) if min(n, m) > 0 else None,
                   double_sv_max=float(sv[0]), rigid_double=(rank_d == n))
    print(json.dumps({k: summary[k] for k in ('d', 'N', 'backbone_points', 'contacts', 'equations', 'unknowns', 'rattlers',
                                                 'double_rank', 'rigid_double', 'double_sv_min',
                                                 'double_gap_noncontact', 'double_worst_contact',
                                                 'contact_set_stable')}), flush=True)
    if rank_d != n or m < n:
        summary['status'] = 'not rigid in double precision: no high-precision refinement'
        json.dump(summary, open(a.out + '.json', 'w'), indent=1)
        return
    # ---- ball arithmetic Newton on the normal equations
    target_bits = int(a.digits * 3.3219280948873626) + 64
    cap = target_bits + 64
    cap_raises = []
    prec = 192
    ctx.prec = prec
    Xa = [[arb(float(X[i, q])) if (i, q) in col else arb(0) for q in range(d)] for i in range(N)]
    ca = arb(float(c))
    good_bits = 45.0
    hist = []
    while True:
        prec = int(min(cap, max(192, 2.0 * good_bits + 96)))
        ctx.prec = prec
        F = arb_mat(m, 1)
        J = arb_mat(m, n)
        for i in range(N):
            s = arb(0)
            for q in range(d):
                s += Xa[i][q] * Xa[i][q]
                if (i, q) in col:
                    J[i, col[(i, q)]] = 2 * Xa[i][q]
            F[i, 0] = s - 1
        for k, (i, j) in enumerate(pairs):
            s = arb(0)
            for q in range(d):
                s += Xa[i][q] * Xa[j][q]
                if (i, q) in col:
                    J[N + k, col[(i, q)]] = Xa[j][q]
                if (j, q) in col:
                    J[N + k, col[(j, q)]] = Xa[i][q]
            J[N + k, n - 1] = arb(-1)
            F[N + k, 0] = s - ca
        logs = []   # log2 |F_r| for every equation
        for r in range(m):
            v = F[r, 0].mid()
            if v.is_zero():
                logs.append(-1e9)
            else:
                logs.append(float((v.abs_upper()).log() / arb(2).log()))
        res_bits = -max(logs)
        hist.append((prec, round(res_bits, 1)))
        if res_bits >= target_bits:
            break
        if len(hist) >= 2 and hist[-2][0] == cap and 2.0 * hist[-2][1] - 8 >= target_bits:
            # the step that led to this point was made at the cap, from a point whose residual r had
            # 2r - 8 >= target: raise the cap by the shortfall plus 64 bits and evaluate this point again
            cap_raises.append([cap, cap + int(target_bits - res_bits) + 64])
            cap = cap_raises[-1][1]
            continue
        Jt = J.transpose()
        A = Jt * J
        b = Jt * F
        delta = A.solve(b)
        for (i, q), k in col.items():
            Xa[i][q] = (Xa[i][q] - delta[k, 0]).mid()
        ca = (ca - delta[n - 1, 0]).mid()
        good_bits = max(good_bits, min(2.0 * res_bits - 8, prec - 16)) if res_bits > 20 else good_bits
        if len(hist) > 60:
            summary['status'] = 'Newton did not converge'
            break
    ctx.prec = target_bits + 64
    # rank test with the Jacobian of the last evaluation (at the refined point when "status" is "ok"):
    # det(J^T J) as a ball must exclude 0
    detA = (J.transpose() * J).det()
    rank_ok = bool(detA.abs_lower() > 0)
    # gaps of the non-contact pairs of the system at the point that is written (20 digits go to the summary)
    pset = set(pairs)
    mingap = None
    for i in range(N):
        for j in range(i + 1, N):
            if (i, j) in pset:
                continue
            s = arb(0)
            for q in range(d):
                s += Xa[i][q] * Xa[j][q]
            g = ca - s
            if mingap is None or g < mingap:
                mingap = g
    summary.update(status=summary.get('status', 'ok'), digits=a.digits, newton_history=hist, cap_raises=cap_raises,
                   residual_bits=res_bits, rank_full_at_refined_point=rank_ok,
                   log10_lower_bound_abs_det_JtJ=float(detA.abs_lower().log() / arb(10).log()) if rank_ok else None,
                   min_gap_noncontact=mingap.str(20, radius=False) if mingap is not None else None,
                   pairs=pairs, seconds=round(time.time() - t0, 1),
                   c=ca.str(a.digits + 10, radius=False))
    json.dump(summary, open(a.out + '.json', 'w'), indent=1)
    with open(a.out + '.cfg.txt', 'w') as f:
        for i in range(N):
            f.write(' '.join(Xa[i][q].str(60, radius=False) for q in range(d)) + '\n')
    if a.export:
        import os
        os.makedirs(a.export, exist_ok=True)
        sd = a.digits + 15
        rows_out = {}
        for k, i in enumerate(bb):
            rows_out[i] = [('0.0' if (k, q) in fixed else Xa[k][q].str(sd, radius=False)) for q in range(d)]
        for i in rattlers:
            # rattlers: the posted point, moved by the same (double precision) change of axes Q, then normalised in ball arithmetic
            v = [arb(float(t)) for t in (Xfull[i] @ Qrot)]
            nrm = sum((t * t for t in v), arb(0)).sqrt()
            rows_out[i] = [(t / nrm).str(sd, radius=False) for t in v]
        with open(os.path.join(a.export, 'config.txt'), 'w') as f:
            for i in range(Nfull):
                f.write(' '.join(rows_out[i]) + '\n')
        with open(os.path.join(a.export, 'contacts.txt'), 'w') as f:
            for i, j in sorted((min(bb[i], bb[j]), max(bb[i], bb[j])) for i, j in pairs):
                f.write('%d %d\n' % (i, j))
        cs = ca.str(a.digits + 15, radius=False)
        assert cs.startswith('0.') and 'e' not in cs
        with open(os.path.join(a.export, 'cosine.txt'), 'w') as f:
            f.write(cs[:2 + a.digits] + '\n')
    print('refined', a.coords, 'digits', a.digits, 'residual_bits', round(res_bits, 1), 'rank_ok', rank_ok,
          'c =', ca.str(30, radius=False), 'min gap', summary['min_gap_noncontact'], 'sec', summary['seconds'],
          flush=True)


if __name__ == '__main__':
    main()
