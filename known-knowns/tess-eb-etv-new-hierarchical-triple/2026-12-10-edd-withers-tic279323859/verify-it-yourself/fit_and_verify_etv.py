#!/usr/bin/env python3
"""Self-contained period search, weighted Keplerian LTTE fit, alias comparison,
uncertainty estimation, and phase-coverage audit for TIC 279323859.

Depends only on Python stdlib + NumPy. Reproduces the preferred orbit,
alias rejection, >10-sigma test, and sampled-vs-elapsed phase coverage
purely from object/eclipse_times.csv (no stored parameters read).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "object" / "eclipse_times.csv"
SOL_PATH = ROOT / "object" / "etv_solution.json"


def solve_kepler(M: np.ndarray, e: float) -> np.ndarray:
    M_w = np.mod(M + np.pi, 2.0 * np.pi) - np.pi
    E = M_w + e * np.sin(M_w) + 0.5 * (e ** 2) * np.sin(2.0 * M_w)
    for _ in range(14):
        f = E - e * np.sin(E) - M_w
        fp = 1.0 - e * np.cos(E)
        step = f / fp
        E = E - step
        if float(np.max(np.abs(step))) < 1e-13:
            break
    return E


def kepler_basis(t: np.ndarray, P_out: float, T_p: float, e: float) -> tuple[np.ndarray, np.ndarray]:
    """Return dimensionless (X, Y) so LTTE_d = (A/86400)*(X*sin(w) + Y*cos(w))."""
    M = 2.0 * np.pi * (t - T_p) / P_out
    Ea = solve_kepler(M, e)
    sE = np.sin(Ea)
    cE = np.cos(Ea)
    root = math.sqrt(max(1e-12, 1.0 - e * e))
    # (1 - e^2)/(1 + e cos nu) * sin(nu + w) = (cos E - e) sin w + sqrt(1-e^2) sin E cos w
    return (cE - e), (root * sE)


def wls_solve_fixed_shape(
    E_cyc: np.ndarray,
    T: np.ndarray,
    sig_d: np.ndarray,
    is_sec: np.ndarray,
    P_out: float,
    T_p: float,
    e: float,
) -> tuple[float, np.ndarray, float, float]:
    """Exact variable projection for linear params [T0, P_in, dt_sec_d, a_s, a_c]."""
    X, Y = kepler_basis(T, P_out, T_p, e)
    A = np.column_stack([np.ones_like(E_cyc), E_cyc, is_sec, X, Y])
    w = 1.0 / sig_d
    Aw = A * w[:, None]
    Tw = T * w
    coef, *_ = np.linalg.lstsq(Aw, Tw, rcond=None)
    resid = (T - A @ coef) / sig_d
    chi2 = float(np.dot(resid, resid))
    a_s, a_c = float(coef[3]), float(coef[4])
    A_s = math.hypot(a_s, a_c) * 86400.0
    w_deg = math.degrees(math.atan2(a_c, a_s)) % 360.0
    return chi2, coef, A_s, w_deg


def model_eval(params: np.ndarray, E_cyc: np.ndarray, T: np.ndarray, is_sec: np.ndarray) -> np.ndarray:
    """params = [T0, P_in, dt_sec_s, P_out, T_p, e, w_deg, A_s]."""
    T0, P_in, dt_s, P_out, T_p, e, w_deg, A_s = params
    X, Y = kepler_basis(T, P_out, T_p, e)
    w = math.radians(w_deg)
    ltte_d = (A_s / 86400.0) * (X * math.sin(w) + Y * math.cos(w))
    return T0 + P_in * E_cyc + (dt_s / 86400.0) * is_sec + ltte_d


def lm_refine(
    init: np.ndarray,
    E_cyc: np.ndarray,
    T: np.ndarray,
    sig_d: np.ndarray,
    is_sec: np.ndarray,
    max_iter: int = 80,
) -> tuple[np.ndarray, float, np.ndarray]:
    """Pure-NumPy Levenberg-Marquardt weighted nonlinear least squares."""
    p = init.astype(np.float64).copy()
    p[5] = float(np.clip(p[5], 0.001, 0.95))
    steps = np.array([1e-6, 1e-9, 1e-3, 1e-2, 1e-3, 1e-5, 1e-4, 1e-3], dtype=np.float64)
    lam = 1e-3

    def res_vec(x: np.ndarray) -> np.ndarray:
        return (model_eval(x, E_cyc, T, is_sec) - T) / sig_d

    r = res_vec(p)
    chi2 = float(np.dot(r, r))
    for _ in range(max_iter):
        J = np.empty((len(T), len(p)), dtype=np.float64)
        for j in range(len(p)):
            h = steps[j]
            p_hi = p.copy(); p_hi[j] += h
            p_lo = p.copy(); p_lo[j] -= h
            if j == 5:
                p_hi[j] = min(0.98, p_hi[j])
                p_lo[j] = max(1e-4, p_lo[j])
            dh = p_hi[j] - p_lo[j]
            J[:, j] = (res_vec(p_hi) - res_vec(p_lo)) / dh
        JTJ = J.T @ J
        g = J.T @ r
        diag = np.maximum(np.diag(JTJ), 1e-12)
        improved = False
        for _ in range(12):
            H = JTJ + lam * np.diag(diag)
            try:
                dp = -np.linalg.solve(H, g)
            except np.linalg.LinAlgError:
                lam *= 10.0
                continue
            cand = p + dp
            if cand[3] < 200.0 or cand[3] > 20000.0 or cand[5] <= 0.001 or cand[5] >= 0.97 or cand[7] <= 0.0:
                lam *= 10.0
                continue
            cand[6] = cand[6] % 360.0
            rc = res_vec(cand)
            c2 = float(np.dot(rc, rc))
            if c2 < chi2:
                rel = (chi2 - c2) / max(chi2, 1.0)
                p, r, chi2 = cand, rc, c2
                lam = max(lam * 0.3, 1e-12)
                improved = True
                if rel < 1e-12 and float(np.max(np.abs(dp) / np.maximum(np.abs(p), 1.0))) < 1e-9:
                    return p, chi2, J
                break
            lam *= 5.0
        if not improved:
            break
    # Final Jacobian at optimum
    J = np.empty((len(T), len(p)), dtype=np.float64)
    for j in range(len(p)):
        h = steps[j]
        p_hi = p.copy(); p_hi[j] += h
        p_lo = p.copy(); p_lo[j] -= h
        J[:, j] = (res_vec(p_hi) - res_vec(p_lo)) / (p_hi[j] - p_lo[j])
    return p, chi2, J


def scan_fixed_period(
    P_out: float,
    E_cyc: np.ndarray,
    T: np.ndarray,
    sig_d: np.ndarray,
    is_sec: np.ndarray,
    t_min: float,
    e_grid: np.ndarray,
    n_tp: int = 18,
) -> tuple[float, np.ndarray]:
    best_chi2 = float("inf")
    best_p = None
    tp_grid = t_min + np.linspace(0.0, P_out, n_tp, endpoint=False)
    for e in e_grid:
        for tp in tp_grid:
            c2, coef, A_s, w_deg = wls_solve_fixed_shape(E_cyc, T, sig_d, is_sec, P_out, float(tp), float(e))
            if c2 < best_chi2:
                best_chi2 = c2
                best_p = np.array([coef[0], coef[1], coef[2] * 86400.0, P_out, float(tp), float(e), w_deg, A_s])
    # Refine (T_p, e) around best grid point while holding P_out fixed
    p = best_p.copy()
    for d_tp, d_e in ((P_out / n_tp * 0.5, 0.08), (P_out / n_tp * 0.15, 0.03), (8.0, 0.01), (2.0, 0.004)):
        for _ in range(4):
            improved = False
            for tp in (p[4] - d_tp, p[4], p[4] + d_tp):
                for e in (max(0.01, p[5] - d_e), p[5], min(0.92, p[5] + d_e)):
                    c2, coef, A_s, w_deg = wls_solve_fixed_shape(E_cyc, T, sig_d, is_sec, P_out, float(tp), float(e))
                    if c2 < best_chi2:
                        best_chi2 = c2
                        p = np.array([coef[0], coef[1], coef[2] * 86400.0, P_out, float(tp), float(e), w_deg, A_s])
                        improved = True
            if not improved:
                break
    return best_chi2, p


def main() -> int:
    if not CSV_PATH.exists():
        print(f"FAIL: missing {CSV_PATH}")
        return 1

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = len(rows)
    E_cyc = np.array([float(r["epoch"]) for r in rows], dtype=np.float64)
    T = np.array([float(r["t_mid_btjd"]) for r in rows], dtype=np.float64)
    sig_d = np.array([float(r["sigma_d"]) for r in rows], dtype=np.float64)
    is_sec = np.array([1.0 if r["type"].strip() == "secondary" else 0.0 for r in rows], dtype=np.float64)
    sectors = sorted({int(r["sector"]) for r in rows})
    t_min, t_max = float(T.min()), float(T.max())
    baseline_d = t_max - t_min
    csv_sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()

    # 1. Null baselines: linear and quadratic ephemeris (weighted)
    w = 1.0 / sig_d
    Xl = np.column_stack([np.ones_like(E_cyc), E_cyc, is_sec])
    cl, *_ = np.linalg.lstsq(Xl * w[:, None], T * w, rcond=None)
    rl = T - Xl @ cl
    chi2_lin = float(np.sum((rl / sig_d) ** 2))
    rms_lin_s = float(np.std(rl)) * 86400.0

    Xq = np.column_stack([np.ones_like(E_cyc), E_cyc, E_cyc ** 2, is_sec])
    cq, *_ = np.linalg.lstsq(Xq * w[:, None], T * w, rcond=None)
    rq = T - Xq @ cq
    chi2_quad = float(np.sum((rq / sig_d) ** 2))
    rms_quad_s = float(np.std(rq)) * 86400.0

    # 2. Global blind period search over P_out in [400, 6000] d (CSV alone!)
    p_grid = np.geomspace(400.0, 6000.0, 48)
    e_coarse = np.array([0.05, 0.25, 0.45, 0.62, 0.78])
    profile: list[tuple[float, float, np.ndarray]] = []
    for P_try in p_grid:
        c2, p_try = scan_fixed_period(float(P_try), E_cyc, T, sig_d, is_sec, t_min, e_coarse, n_tp=16)
        profile.append((float(P_try), c2, p_try))
    profile.sort(key=lambda x: x[1])

    # Unconstrained 8-param LM polish from top 5 grid seeds
    best_p, best_chi2, best_J = None, float("inf"), None
    for _, _, seed in profile[:5]:
        p_opt, c2_opt, J_opt = lm_refine(seed, E_cyc, T, sig_d, is_sec)
        if c2_opt < best_chi2:
            best_p, best_chi2, best_J = p_opt, c2_opt, J_opt

    # Uncertainties from scaled Jacobian covariance: Cov = chi2_red * (J^T J)^-1
    dof = n - 8
    chi2_red = best_chi2 / dof
    cov_unscaled = np.linalg.inv(best_J.T @ best_J)
    cov_scaled = cov_unscaled * chi2_red
    errs = np.sqrt(np.maximum(np.diag(cov_scaled), 0.0))

    T0, P_in, dt_s, P_out, T_p, e_out, w_deg, A_s = best_p
    pred = model_eval(best_p, E_cyc, T, is_sec)
    resid_s = (T - pred) * 86400.0
    rms_ltte_s = float(np.std(resid_s))
    med_err_s = float(np.median(sig_d) * 86400.0)
    snr_scaled = A_s / errs[7]
    snr_unscaled = A_s / math.sqrt(max(cov_unscaled[7, 7], 1e-30))

    # Honest-sigma (chi2_red = 1.0) and unscaled BIC comparisons
    dbic_honest_quad = ((chi2_quad - best_chi2) / chi2_red) + (4 - 8) * math.log(n)
    dbic_honest_lin = ((chi2_lin - best_chi2) / chi2_red) + (3 - 8) * math.log(n)
    dbic_gauss_quad = n * math.log(chi2_quad / best_chi2) + (4 - 8) * math.log(n)

    # Alias / competing-period table (re-checked from CSV alone)
    alias_periods = [500.0, 1000.0, 1344.0, 1500.0, 2000.0, 2400.0, 3000.0, 4000.0, 5000.0, 5375.0, 6000.0]
    e_alias = np.array([0.05, 0.25, 0.45, 0.62, 0.78])
    alias_rows = []
    for Pa in alias_periods:
        c2a, pa = scan_fixed_period(Pa, E_cyc, T, sig_d, is_sec, t_min, e_alias, n_tp=18)
        alias_rows.append((Pa, c2a, (c2a - best_chi2) / chi2_red, float(pa[5]), float(pa[7])))

    # Derived physical quantities
    AU_M = 1.495978707e11
    C_MS = 299792458.0
    a_ab_sini_au = (A_s * C_MS) / AU_M
    P_yr = P_out / 365.25
    f_m3_msun = (a_ab_sini_au ** 3) / (P_yr ** 2)

    # Primary vs Secondary in-phase check at fitted orbit shape
    X_fit, Y_fit = kepler_basis(T, P_out, T_p, e_out)
    ltte_fit_s = A_s * (X_fit * math.sin(math.radians(w_deg)) + Y_fit * math.cos(math.radians(w_deg)))
    m1 = is_sec == 0.0
    m2 = is_sec == 1.0
    oc1 = (T[m1] - (T0 + P_in * E_cyc[m1])) * 86400.0
    oc2 = (T[m2] - (T0 + P_in * E_cyc[m2] + dt_s / 86400.0)) * 86400.0
    r_prim = float(np.corrcoef(oc1, ltte_fit_s[m1])[0, 1])
    r_sec = float(np.corrcoef(oc2, ltte_fit_s[m2])[0, 1])

    # Free amplitude ratio with orbit shape fixed
    def amp_fit(mask: np.ndarray) -> tuple[float, float]:
        wm = 1.0 / sig_d[mask]
        Xm = np.column_stack([np.ones(int(mask.sum())), E_cyc[mask], ltte_fit_s[mask] / A_s / 86400.0])
        cm, *_ = np.linalg.lstsq(Xm * wm[:, None], T[mask] * wm, rcond=None)
        rm = (T[mask] - Xm @ cm) / sig_d[mask]
        s2 = float(np.dot(rm, rm)) / (int(mask.sum()) - 3)
        cv = np.linalg.inv((Xm * wm[:, None]).T @ (Xm * wm[:, None])) * s2
        return float(cm[2]), math.sqrt(float(cv[2, 2]))

    A_prim, A_prim_err = amp_fit(m1)
    A_sec, A_sec_err = amp_fit(m2)
    amp_ratio = A_sec / A_prim

    # Elapsed span vs directly sampled orbital phase + gap audit
    T_sorted = np.sort(T)
    gaps = np.diff(T_sorted)
    max_gap_idx = int(np.argmax(gaps))
    max_gap_start = float(T_sorted[max_gap_idx])
    max_gap_end = float(T_sorted[max_gap_idx + 1])
    max_gap_d = float(gaps[max_gap_idx])
    elapsed_cov_pct = 100.0 * baseline_d / P_out

    # Union of observed intervals separated by <= 15 d (within-sector continuity; sector gaps excluded)
    merged: list[list[float]] = [[float(T_sorted[0]), float(T_sorted[0])]]
    for tval in T_sorted[1:]:
        if float(tval) - merged[-1][1] <= 15.0:
            merged[-1][1] = float(tval)
        else:
            merged.append([float(tval), float(tval)])
    # Map each merged interval to modulo-1 orbital phase and compute unique covered fraction
    phase_intervals: list[tuple[float, float]] = []
    for a, b in merged:
        pa = (a - T_p) / P_out
        pb = (b - T_p) / P_out
        if pb - pa >= 1.0:
            phase_intervals = [(0.0, 1.0)]
            break
        pa_m = pa % 1.0
        pb_m = pb % 1.0
        if pa_m <= pb_m:
            phase_intervals.append((pa_m, pb_m))
        else:
            phase_intervals.append((pa_m, 1.0))
            phase_intervals.append((0.0, pb_m))
    phase_intervals.sort()
    union_cov = 0.0
    if phase_intervals:
        cs, ce = phase_intervals[0]
        for s, e in phase_intervals[1:]:
            if s <= ce:
                ce = max(ce, e)
            else:
                union_cov += ce - cs
                cs, ce = s, e
        union_cov += ce - cs
    sampled_phase_pct = 100.0 * union_cov
    # 10-bin & 20-bin occupancy (binary, exact phase)
    ph = ((T - T_p) / P_out) % 1.0
    bins10 = int(np.sum(np.histogram(ph, bins=10, range=(0.0, 1.0))[0] > 0))
    bins20 = int(np.sum(np.histogram(ph, bins=20, range=(0.0, 1.0))[0] > 0))
    # Periastron phase window |phi| <= 0.10 directly sampled?
    peri_pts = int(np.sum((ph <= 0.10) | (ph >= 0.90)))
    gap_phase_pct = 100.0 * max_gap_d / P_out
    gap_phi_start = ((max_gap_start - T_p) / P_out) % 1.0
    gap_phi_end = ((max_gap_end - T_p) / P_out) % 1.0

    # Report
    print(f"DATASET: TIC 279323859 | N={n} ({int(m1.sum())}P + {int(m2.sum())}S) | {len(sectors)} sectors | sha256={csv_sha}")
    print(f"BASELINES: linear RMS={rms_lin_s:.2f} s (chi2={chi2_lin:.1f}) | quad RMS={rms_quad_s:.2f} s (chi2={chi2_quad:.1f})")
    print(f"FITTED ORBIT (from CSV alone, 8-param weighted LM):")
    print(f"  T0         = {T0:.8f} +/- {errs[0]:.8f} BTJD")
    print(f"  P_in       = {P_in:.10f} +/- {errs[1]:.10f} d")
    print(f"  dt_sec     = {dt_s:+.2f} +/- {errs[2]:.2f} s")
    print(f"  P_out      = {P_out:.2f} +/- {errs[3]:.2f} d")
    print(f"  T_p        = {T_p:.2f} +/- {errs[4]:.2f} BTJD")
    print(f"  e_out      = {e_out:.4f} +/- {errs[5]:.4f}")
    print(f"  omega (+z) = {w_deg:.2f} +/- {errs[6]:.2f} deg")
    print(f"  A_LTTE     = {A_s:.2f} +/- {errs[7]:.2f} s  ({snr_scaled:.1f} sigma scaled; {snr_unscaled:.1f} sigma unscaled)")
    print(f"  a_AB sin i = {a_ab_sini_au:.4f} AU | f(m3) = {f_m3_msun:.4f} M_sun")
    print(f"  RMS_LTTE   = {rms_ltte_s:.2f} s | med_err = {med_err_s:.2f} s | chi2 = {best_chi2:.2f} | chi2_red = {chi2_red:.4f} (dof={dof})")
    print(f"  dBIC (vs quad, honest chi2_red=1) = {dbic_honest_quad:.1f} | (vs lin) = {dbic_honest_lin:.1f} | (Gaussian MLE) = {dbic_gauss_quad:.1f}")
    print(f"  IN-PHASE: r_prim={r_prim:.5f}, r_sec={r_sec:.5f} | A_prim={A_prim:.2f}+/-{A_prim_err:.2f} s, A_sec={A_sec:.2f}+/-{A_sec_err:.2f} s, ratio={amp_ratio:.4f}")
    print("ALIAS / COMPETING-PERIOD PROFILE (fixed P_out, from CSV alone):")
    for Pa, c2a, dchi2_h, ea, Aa in alias_rows:
        print(f"  P_out={Pa:6.1f} d -> chi2={c2a:9.1f} | honest dchi2={dchi2_h:+9.1f} | e={ea:.3f}, A={Aa:6.1f} s")
    print("PHASE COVERAGE AUDIT (elapsed span vs directly sampled phase):")
    print(f"  Elapsed span: {baseline_d:.2f} d / {P_out:.2f} d = {elapsed_cov_pct:.1f}% (criterion 3 target phrasing: >60% elapsed orbit span)")
    print(f"  Largest gap: BTJD {max_gap_start:.2f} -> {max_gap_end:.2f} ({max_gap_d:.2f} d = {gap_phase_pct:.1f}% of orbit, phi={gap_phi_start:.3f} -> {gap_phi_end:.3f})")
    print(f"  Directly sampled unique phase (<=15 d intra-sector continuity): {sampled_phase_pct:.1f}% ({len(merged)} contiguous blocks)")
    print(f"  Phase bins occupied: {bins10}/10 (10-bin), {bins20}/20 (20-bin) | epochs within |phi|<=0.10 of periastron: {peri_pts}")

    # Cross-check against packaged etv_solution.json (if present) for sanity only — never used for fitting
    if SOL_PATH.exists():
        sol = json.loads(SOL_PATH.read_text(encoding="utf-8"))
        if csv_sha != sol["eclipse_times_csv_sha256"]:
            print(f"FAIL: eclipse_times.csv SHA mismatch vs etv_solution.json: {csv_sha}")
            return 1
        dP = abs(P_out - sol["p_out_d"]) / errs[3]
        dA = abs(A_s - sol["A_ltte_s"]) / errs[7]
        if dP > 1.0 or dA > 1.0:
            print(f"FAIL: refit disagrees with packaged JSON (dP={dP:.2f}s, dA={dA:.2f}s)")
            return 1
        print(f"CROSS-CHECK vs etv_solution.json: P_out diff {dP:.2f} sigma, A_LTTE diff {dA:.2f} sigma (consistent)")

    # Binding hard gates (all derived from CSV refit alone!)
    checks = [
        ("n>=700", n >= 700),
        ("dBIC_honest_quad>20", dbic_honest_quad > 20.0),
        ("r_prim>0.99", r_prim > 0.99),
        ("r_sec>0.99", r_sec > 0.99),
        ("snr_scaled>10", snr_scaled > 10.0),
        ("elapsed_span_pct>60", elapsed_cov_pct > 60.0),
        ("all_aliases_worse_by_dchi2>20", all(dchi2_h > 20.0 for _, _, dchi2_h, _, _ in alias_rows)),
        ("periastron_directly_sampled", peri_pts >= 30),
        ("rms_reasonable", 0.5 < chi2_red < 3.0),
    ]
    failed = [name for name, ok in checks if not ok]
    if failed:
        print(f"FAIL: gates failed: {failed}")
        return 1
    print(f"PASS: TIC 279323859 independently refit from CSV alone (P_out={P_out:.2f}+/-{errs[3]:.2f} d, A={A_s:.2f}+/-{errs[7]:.2f} s [{snr_scaled:.1f} sigma], dBIC={dbic_honest_quad:.1f}, elapsed={elapsed_cov_pct:.1f}%, directly_sampled={sampled_phase_pct:.1f}%, RMS={rms_ltte_s:.2f} s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
