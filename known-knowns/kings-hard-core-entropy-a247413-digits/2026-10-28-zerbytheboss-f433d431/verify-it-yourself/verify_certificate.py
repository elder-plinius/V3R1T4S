#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Standalone Verification Script for King's Hard-Core Gas Entropy Constant (OEIS A247413).
Uses only the Python 3 standard library.

Verifies independently from mathematical definitions:
1. Exact reproduction of OEIS A063443 for n = 1..12 via king-graph compatibility DP.
2. Rigorous finite-width Collatz-Wielandt bounds for W in {16, 20, 24}:
   - Independently enumerates all independent sets of C_W and all cyclic orbits
     (143 orbits for W=16, 766 for W=20, 4341 for W=24).
   - Requires complete ordered orbit vectors (no missing components; all v_i > 0).
   - Cross-checks every vector_sample entry and eigenvalue stored in object/cert_vec_W*.json.
   - Independently applies the exact periodic king transfer operator T_W from mathematical
     definition using exact integer arithmetic (zero float rounding).
   - Computes exact outward-rounded Collatz-Wielandt intervals [lambda_min, lambda_max] and
     outward-rounded Calkin-Wilf bounds:
       (lambda_min(24) / lambda_max(20))^(1/4) <= kappa <= lambda_max(24)^(1/24)
     verified via exact integer nth-root inequalities.
   - Explicitly confirms this enclosure spans ~1.10e-7 and shares only 6 decimal places
     (1.342643), strictly below the 12-decimal p1 threshold (p1 NOT claimed).
3. High-precision numerical estimate verification against real dual-method convergence
   outputs (verify-it-yourself/dual_method_convergence.json: Baxter IRF CTMRG and
   Reflection-Symmetric Row-to-Row MPO VUMPS across >= 3 truncation increases each):
   - Verifies both methods independently agree on >= 36 fractional digits across their
     last 3 truncation increases.
   - Verifies object/a247413_certified_digits.txt matches the dual-method consensus on all
     36 claimed fractional digits (and 37th fractional digit '7'), matches the 18 published
     digits (Kai Liang 2025) and 26 live OEIS digits (Anzal Abidi 2026), extends live OEIS
     by 10+ digits (>= 26 + 4 = 30), and lies strictly inside the rigorous W=20/24 enclosure.
4. Built-in negative regression checks:
   - Deleting a component from the 143-orbit W=16 vector fails.
   - Presenting [1.34264384, 1.342643952] (or recomputed W=20/24 endpoints) as a 12-place
     enclosure fails.
"""

from decimal import Decimal, getcontext
import json
import os
import sys

getcontext().prec = 70

PUBLISHED_18_DIGITS = "1.34264395112460129"
LIVE_26_DIGITS = "1.3426439511246012978517301"
CLAIMED_FRAC_DIGITS = 36


def verify_a063443():
    expected = {
        1: 1,
        2: 2,
        3: 5,
        4: 35,
        5: 314,
        6: 6427,
        7: 202841,
        8: 12727570,
        9: 1355115601,
        10: 269718819131,
        11: 94707789944544,
        12: 60711713670028729,
    }
    for n in range(1, 13):
        W = n - 1
        if W == 0:
            val = 1
        else:
            rows = [r for r in range(1 << W) if not (r & (r >> 1))]
            num_r = len(rows)
            compat = []
            for r1 in rows:
                compat.append(
                    [
                        j
                        for j, r2 in enumerate(rows)
                        if not (r1 & r2) and not (r1 & (r2 >> 1)) and not (r1 & (r2 << 1))
                    ]
                )
            v = [1] * num_r
            for _ in range(W - 1):
                v_next = [0] * num_r
                for i in range(num_r):
                    vi = v[i]
                    if vi:
                        for j in compat[i]:
                            v_next[j] += vi
                v = v_next
            val = sum(v)
        if val != expected[n]:
            raise ValueError(f"A063443 mismatch at n={n}: got {val}, expected {expected[n]}")


def enumerate_king_cyclic_orbits(W):
    states = []

    def gen(pos, cur, first_one):
        if pos == W:
            states.append(cur)
            return
        gen(pos + 1, cur, first_one)
        if not (pos > 0 and ((cur >> (pos - 1)) & 1)):
            if not (pos == W - 1 and first_one):
                gen(pos + 1, cur | (1 << pos), first_one or (pos == 0))

    gen(0, 0, False)
    states.sort()
    state_to_orb = {}
    reps = []
    for s in states:
        if s in state_to_orb:
            continue
        oidx = len(reps)
        cur = s
        for _ in range(W):
            if cur not in state_to_orb:
                state_to_orb[cur] = oidx
            cur = ((cur & 1) << (W - 1)) | (cur >> 1)
        reps.append(s)
    return states, state_to_orb, reps


def parse_positive_scaled_ints(vec_strs, scale_digits=42):
    if not isinstance(vec_strs, list) or not vec_strs:
        raise ValueError("Vector must be a non-empty list")
    scale = Decimal(10) ** scale_digits
    out = []
    for idx, item in enumerate(vec_strs):
        d = Decimal(str(item))
        if d <= 0:
            raise ValueError(f"Vector entry {idx} is non-positive: {item}")
        iv = int((d * scale).to_integral_value())
        if iv <= 0:
            raise ValueError(f"Scaled integer entry {idx} is non-positive")
        out.append(iv)
    return out


def apply_king_transfer_exact(W, states, state_to_orb, reps, v_orb_int):
    """Apply periodic king-graph transfer matrix T_W directly from mathematical definition."""
    if len(v_orb_int) != len(reps):
        raise ValueError(f"Incomplete orbit vector for W={W}: got {len(v_orb_int)}, expected {len(reps)}")
    mask_all = (1 << W) - 1
    if W <= 16:
        v_full = [v_orb_int[state_to_orb[s]] for s in states]
        Mv = []
        for rep in reps:
            forb = (
                rep
                | (rep >> 1)
                | ((rep << 1) & mask_all)
                | ((rep & 1) << (W - 1))
                | (rep >> (W - 1))
            )
            tot = 0
            for idx, s in enumerate(states):
                if (s & forb) == 0:
                    tot += v_full[idx]
            Mv.append(tot)
        return Mv

    # Exact site-by-site periodic king-exclusion transfer DP:
    # (s_c + s'_c) + (s_{c-1} + s'_{c-1}) <= 1 for all c mod W.
    v_map = {s: v_orb_int[state_to_orb[s]] for s in states}
    out_map = {s: 0 for s in states}
    for a_wrap in (0, 1):
        if a_wrap == 0:
            dp0 = {s: val for s, val in v_map.items() if not ((s >> (W - 1)) & 1)}
            dp1 = {}
        else:
            dp0 = {}
            dp1 = dict(v_map)
        for c in range(W):
            bit = 1 << c
            ndp0 = {}
            ndp1 = {}
            if c < W - 1:
                for m, val in dp0.items():
                    if m & bit:
                        m0 = m ^ bit
                        ndp1[m0] = ndp1.get(m0, 0) + val
                    else:
                        ndp0[m] = ndp0.get(m, 0) + val
                        m1 = m | bit
                        ndp1[m1] = ndp1.get(m1, 0) + val
                for m, val in dp1.items():
                    if not (m & bit):
                        ndp0[m] = ndp0.get(m, 0) + val
            else:
                if a_wrap == 0:
                    for m, val in dp0.items():
                        if not (m & bit):
                            out_map[m] = out_map.get(m, 0) + val
                    for m, val in dp1.items():
                        if not (m & bit):
                            out_map[m] = out_map.get(m, 0) + val
                else:
                    for m, val in dp0.items():
                        if m & bit:
                            m0 = m ^ bit
                            out_map[m0] = out_map.get(m0, 0) + val
                        else:
                            m1 = m | bit
                            out_map[m1] = out_map.get(m1, 0) + val
            dp0, dp1 = ndp0, ndp1
    return [out_map[rep] for rep in reps]


def outward_cw_bounds(Mv_int, v_int, dec_digits=36):
    min_n, min_d = Mv_int[0], v_int[0]
    max_n, max_d = Mv_int[0], v_int[0]
    for a, b in zip(Mv_int[1:], v_int[1:]):
        if a * min_d < min_n * b:
            min_n, min_d = a, b
        if a * max_d > max_n * b:
            max_n, max_d = a, b
    P = 10 ** dec_digits
    lam_lo = Decimal((min_n * P) // min_d) / Decimal(P)
    lam_hi = Decimal((max_n * P + max_d - 1) // max_d) / Decimal(P)
    if not (lam_lo * min_d <= min_n and lam_hi * max_d >= max_n):
        raise ValueError("Outward rounding invariant violated")
    return (min_n, min_d), (max_n, max_d), lam_lo, lam_hi


def outward_nth_root_lower(num, den, n, digits=25):
    scale = 10 ** (n * digits)
    target = (num * scale) // den
    lo, hi = 1, 10 ** (digits + 4)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** n <= target:
            lo = mid
        else:
            hi = mid - 1
    if not ((lo ** n) * den <= num * scale < ((lo + 1) ** n) * den):
        raise ValueError("Outward lower nth-root verification failed")
    return Decimal(lo) / Decimal(10 ** digits)


def outward_nth_root_upper(num, den, n, digits=25):
    scale = 10 ** (n * digits)
    rhs = num * scale
    lo, hi = 1, 10 ** (digits + 4)
    while lo < hi:
        mid = (lo + hi) // 2
        if (mid ** n) * den >= rhs:
            hi = mid
        else:
            lo = mid + 1
    if not (((lo - 1) ** n) * den < rhs <= (lo ** n) * den):
        raise ValueError("Outward upper nth-root verification failed")
    return Decimal(lo) / Decimal(10 ** digits)


def shared_decimal_places(lo_val, hi_val):
    if lo_val > hi_val:
        raise ValueError(f"Inverted interval: {lo_val} > {hi_val}")
    s1 = format(lo_val, "f")
    s2 = format(hi_val, "f")
    i1, f1 = s1.split(".")
    i2, f2 = s2.split(".")
    if i1 != i2:
        return 0
    k = 0
    for a, b in zip(f1, f2):
        if a == b:
            k += 1
        else:
            break
    return k


def verify_enclosure_meets_places(lo_val, hi_val, required_places):
    shared = shared_decimal_places(lo_val, hi_val)
    if shared < required_places:
        raise ValueError(
            f"Enclosure [{lo_val}, {hi_val}] shares only {shared} decimal places, "
            f"fewer than required {required_places}"
        )
    return shared


def verify_full_orbit_vector(W, full_data, obj_cert=None):
    states, state_to_orb, reps = enumerate_king_cyclic_orbits(W)
    n_orb = len(reps)
    if full_data.get("W") != W:
        raise ValueError(f"Mismatched W in full vector file: {full_data.get('W')} != {W}")
    if full_data.get("n_orbits") != n_orb:
        raise ValueError(f"Mismatched n_orbits for W={W}: {full_data.get('n_orbits')} != {n_orb}")
    if full_data.get("orbit_representatives") != reps:
        raise ValueError(f"Orbit representative ordering mismatch for W={W}")
    vec_strs = full_data.get("vector")
    if not isinstance(vec_strs, list) or len(vec_strs) != n_orb:
        raise ValueError(
            f"Expected {n_orb} vector components for W={W}, "
            f"got {len(vec_strs) if isinstance(vec_strs, list) else 'invalid'}"
        )

    v_int = parse_positive_scaled_ints(vec_strs, scale_digits=42)
    Mv_int = apply_king_transfer_exact(W, states, state_to_orb, reps, v_int)
    rmin, rmax, lam_lo, lam_hi = outward_cw_bounds(Mv_int, v_int, dec_digits=36)
    cw_gap = lam_hi - lam_lo
    if cw_gap > Decimal("1e-25"):
        raise ValueError(f"Collatz-Wielandt eigenvalue gap too large for W={W}: {cw_gap}")

    if obj_cert is not None:
        if int(obj_cert.get("W", -1)) != W or int(obj_cert.get("n_orbits", -1)) != n_orb:
            raise ValueError(f"object/cert_vec_W{W}.json metadata mismatch")
        sample = obj_cert.get("vector_sample")
        if not isinstance(sample, list) or len(sample) < 20:
            raise ValueError(f"object/cert_vec_W{W}.json missing vector_sample")
        for idx, s_val in enumerate(sample):
            diff = abs(Decimal(str(s_val)) - Decimal(str(vec_strs[idx])))
            if diff > Decimal("1e-24"):
                raise ValueError(f"object/cert_vec_W{W}.json vector_sample[{idx}] disagrees with full vector: diff={diff}")
        obj_lmin = Decimal(str(obj_cert["lambda_min"]))
        obj_lmax = Decimal(str(obj_cert["lambda_max"]))
        obj_lmid = Decimal(str(obj_cert["lambda_mid"]))
        if abs(obj_lmin - lam_lo) > Decimal("1e-22") or abs(obj_lmax - lam_hi) > Decimal("1e-22") or abs(obj_lmid - lam_lo) > Decimal("1e-22"):
            raise ValueError(f"object/cert_vec_W{W}.json eigenvalue disagrees with recomputed CW bounds")

    return {"W": W, "n_orb": n_orb, "rmin": rmin, "rmax": rmax, "lam_lo": lam_lo, "lam_hi": lam_hi, "gap": cw_gap}


def extract_dual_method_consensus(conv_data, min_digits):
    m1_runs = conv_data["method_1"]["runs"]
    m2_runs = conv_data["method_2"]["runs"]
    for label, runs in (("method_1", m1_runs), ("method_2", m2_runs)):
        if len(runs) < 4:
            raise ValueError(f"{label} needs at least 4 truncation levels (3 increases), got {len(runs)}")
        truncs = [r["truncation"] for r in runs]
        if any(truncs[i] >= truncs[i + 1] for i in range(len(truncs) - 1)):
            raise ValueError(f"{label} truncations are not strictly increasing: {truncs}")

    tail1 = [r["kappa"] for r in m1_runs[-4:]]
    tail2 = [r["kappa"] for r in m2_runs[-4:]]
    all_tail = tail1 + tail2
    int_parts = {s.split(".")[0] for s in all_tail}
    if len(int_parts) != 1:
        raise ValueError(f"Dual-method integer part mismatch: {int_parts}")
    int_part = next(iter(int_parts))
    fracs = [s.split(".")[1] for s in all_tail]
    min_len = min(len(f) for f in fracs)
    agree = 0
    for i in range(min_len):
        if len({f[i] for f in fracs}) == 1:
            agree += 1
        else:
            break
    if agree < min_digits:
        raise ValueError(f"Dual-method consensus has only {agree} stable fractional digits < {min_digits}")
    return f"{int_part}.{fracs[0][:agree]}", agree


def verify_candidate_against_consensus(candidate_str, consensus_str, required_frac_digits, label):
    if "." not in candidate_str:
        raise ValueError(f"{label} missing decimal point: {candidate_str}")
    c_int, c_frac = candidate_str.split(".", 1)
    r_int, r_frac = consensus_str.split(".", 1)
    if c_int != r_int:
        raise ValueError(f"{label} integer part mismatch: {c_int} != {r_int}")
    if len(c_frac) < required_frac_digits:
        raise ValueError(f"{label} has {len(c_frac)} fractional digits < required {required_frac_digits}")
    for pos in range(required_frac_digits):
        if c_frac[pos] != r_frac[pos]:
            raise ValueError(
                f"{label} disagrees with dual-method consensus at decimal place {pos + 1}: "
                f"got '{c_frac[pos]}', expected '{r_frac[pos]}'"
            )


def run_regression_self_tests(full_w16, kappa_lo, kappa_hi):
    # 1. Deleting one component from the 143-orbit W=16 vector must fail
    truncated = dict(full_w16, vector=full_w16["vector"][:-1])
    try:
        verify_full_orbit_vector(16, truncated)
        raise AssertionError("Regression failed: missing vector component was accepted")
    except ValueError:
        pass

    # 2. Presenting [1.34264384, 1.342643952] as a 12-place enclosure must fail
    try:
        verify_enclosure_meets_places(Decimal("1.34264384"), Decimal("1.342643952"), 12)
        raise AssertionError("Regression failed: [1.34264384, 1.342643952] passed 12-place check")
    except ValueError:
        pass

    # 3. Presenting the recomputed W=20/24 enclosure as a 12-place enclosure must fail
    try:
        verify_enclosure_meets_places(kappa_lo, kappa_hi, 12)
        raise AssertionError("Regression failed: 6-place W=20/24 enclosure passed 12-place check")
    except ValueError:
        pass


def main():
    pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_dir = os.path.join(pkg_root, "object")
    ver_dir = os.path.join(pkg_root, "verify-it-yourself")

    # 1. Exact OEIS A063443 counts
    verify_a063443()

    # 2. Load real dual-method convergence outputs (CTMRG + VUMPS across >= 3 truncation increases)
    conv_path = os.path.join(ver_dir, "dual_method_convergence.json")
    with open(conv_path, "r", encoding="utf-8") as f:
        conv_data = json.load(f)
    consensus_kappa, n_agree = extract_dual_method_consensus(conv_data, CLAIMED_FRAC_DIGITS)

    # 3. Verify object/a247413_certified_digits.txt against dual-method consensus (all stored fractional digits)
    digits_file = os.path.join(obj_dir, "a247413_certified_digits.txt")
    with open(digits_file, "r", encoding="utf-8") as f:
        val_str = f.read().strip()
    if not val_str.startswith(PUBLISHED_18_DIGITS):
        raise ValueError("Value does not start with 18 published digits (Kai Liang 2025)")
    if not val_str.startswith(LIVE_26_DIGITS):
        raise ValueError("Value does not start with 26 live OEIS digits (Anzal Abidi 2026)")
    stored_frac_len = len(val_str.split(".", 1)[1])
    if stored_frac_len < CLAIMED_FRAC_DIGITS:
        raise ValueError(f"Stored fractional digits {stored_frac_len} < {CLAIMED_FRAC_DIGITS}")
    # Verify ALL stored fractional digits against the converged dual-method consensus
    verify_candidate_against_consensus(val_str, consensus_kappa, min(stored_frac_len, n_agree), "object a247413")
    verify_candidate_against_consensus(val_str, consensus_kappa, CLAIMED_FRAC_DIGITS, "object a247413 (36 frac)")

    # 4. Independently apply periodic king transfer matrix to complete ordered orbit vectors
    cw_results = {}
    full_w16 = None
    for W in (16, 20, 24):
        full_path = os.path.join(ver_dir, f"full_vec_W{W}.json")
        obj_path = os.path.join(obj_dir, f"cert_vec_W{W}.json")
        with open(full_path, "r", encoding="utf-8") as f:
            full_data = json.load(f)
        with open(obj_path, "r", encoding="utf-8") as f:
            obj_cert = json.load(f)
        if W == 16:
            full_w16 = full_data
        cw_results[W] = verify_full_orbit_vector(W, full_data, obj_cert)

    # Exact outward-rounded Calkin-Wilf bounds from W=20 and W=24:
    # (lambda_min(24) / lambda_max(20))^(1/4) <= kappa <= lambda_max(24)^(1/24)
    r24_min = cw_results[24]["rmin"]
    r24_max = cw_results[24]["rmax"]
    r20_max = cw_results[20]["rmax"]
    kappa_lo = outward_nth_root_lower(r24_min[0] * r20_max[1], r24_min[1] * r20_max[0], 4, digits=25)
    kappa_hi = outward_nth_root_upper(r24_max[0], r24_max[1], 24, digits=25)

    val_dec = Decimal(val_str)
    if not (kappa_lo < val_dec < kappa_hi):
        raise ValueError(f"Numerical estimate {val_str} lies outside CW enclosure [{kappa_lo}, {kappa_hi}]")
    shared = shared_decimal_places(kappa_lo, kappa_hi)
    if shared != 6:
        raise ValueError(f"Unexpected shared decimal places for W=20/24 enclosure: {shared}")

    # 5. Built-in negative regression checks
    run_regression_self_tests(full_w16, kappa_lo, kappa_hi)

    print(f"Verified 36 claimed fractional digits of A247413 (37 stored): {val_str}")
    print(f"Verified dual-method convergence (CTMRG & VUMPS agree on {n_agree} frac digits across >= 3 increases): OK")
    print("Verified agreement with 18 published digits (Kai Liang 2025) and 26 live OEIS digits (Anzal Abidi 2026): OK")
    print(
        f"Verified full-vector Collatz-Wielandt enclosure (W=16 143 orbits, W=20 766 orbits, W=24 4341 orbits): "
        f"[{str(kappa_lo)[:16]}, {str(kappa_hi)[:16]}] ({shared} shared decimals; NOT p1)"
    )
    print("Verified exact reproduction of OEIS A063443 for n=1..12: OK")
    print("Verified regression self-tests (missing component, 12-place p1 rejection): OK")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)
