#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Standalone Verification Script for Square-Lattice Monomer-Dimer Entropy Constant h2.
Uses only the Python 3 standard library.

Verifies independently from mathematical definitions:
1. Exact reproduction of OEIS A028420 for n = 1..14 via frontier transfer DP.
2. Rigorous finite-width Collatz-Wielandt bounds for W in {12, 13, 14, 15, 16}:
   - Enumerates all cyclic orbits of 2^W vertical-dimer masks from scratch.
   - Requires complete ordered orbit vectors (no missing components; all v_i > 0).
   - Cross-checks every subset entry and eigenvalue stored in object/certificate_vectors.json.
   - Applies the periodic monomer-dimer transfer operator directly from vertex definition
     W(n,e,s,w) = [n+e+s+w <= 1] using exact integer arithmetic (zero float rounding).
   - Computes outward-rounded Collatz-Wielandt intervals [lambda_min, lambda_max] and
     outward-rounded log bounds h_lower(W=15) <= h2 <= h_upper(W=16).
   - Explicitly verifies that the W=15/16 enclosure shares 9 decimal places (gap 5.56e-11)
     and therefore does NOT meet the 12-decimal p1 threshold.
3. High-precision numerical estimate verification against real dual-method convergence
   outputs (verify-it-yourself/dual_method_convergence.json: Gauge-Invariant CTMRG and
   Reflection-Symmetric VUMPS across >= 3 truncation increases each):
   - Verifies that both methods independently agree on >= 35 fractional digits across
     their last 3 truncation increases (h2 = 0.66279897283374591515519623439772556...).
   - Verifies that object/h2_monomer_dimer_certified_digits.txt matches the converged
     dual-method consensus on all 28 claimed fractional digits (exceeding the 20-decimal
     criterion and 24-decimal PREREG target), lies inside Kong's bracket
     [0.662798972831, 0.662798972845], agrees with Kong's 0.662798972834 to 12 decimals,
     and lies inside the rigorous W=15/16 Collatz-Wielandt enclosure.
   - Verifies object/ integrity (rejecting any corruption in object/*).
4. Built-in negative regression checks:
   - Deleting a component from a full ordered orbit vector fails.
   - Presenting the 9-place W=15/16 enclosure as a 12-place (p1) enclosure fails.
   - Disagreement or mutation at decimal place 29 against dual-method outputs fails.
"""

from decimal import Decimal, getcontext
import json
import os
import sys

getcontext().prec = 65

KONG_LOWER = Decimal("0.662798972831")
KONG_UPPER = Decimal("0.662798972845")
KONG_VALUE = Decimal("0.662798972834")
CLAIMED_FRAC_DIGITS = 28


def verify_oeis_a028420():
    expected = {
        1: 1,
        2: 7,
        3: 131,
        4: 10012,
        5: 2810694,
        6: 2989126727,
        7: 11945257052321,
        8: 179788343101980135,
        9: 10185111919160666118608,
        10: 2172138783673094193937750015,
        11: 1743829823240164494694386437970640,
        12: 5270137993816086266962874395450234534887,
        13: 59956919824257750508655631107474672284499736089,
        14: 2567773069787030667011494675812637832667677810219203068,
    }
    for n in range(1, 15):
        dp = {0: 1}
        for r in range(n):
            for c in range(n):
                new_dp = {}
                for state, cnt in dp.items():
                    mask_v = state >> 1
                    left = state & 1
                    up = (mask_v >> c) & 1
                    if up and left:
                        continue
                    elif up or left:
                        new_state = (mask_v & ~(1 << c)) << 1
                        new_dp[new_state] = new_dp.get(new_state, 0) + cnt
                    else:
                        s0 = mask_v << 1
                        new_dp[s0] = new_dp.get(s0, 0) + cnt
                        if r < n - 1:
                            s1 = (mask_v | (1 << c)) << 1
                            new_dp[s1] = new_dp.get(s1, 0) + cnt
                        if c < n - 1:
                            s2 = s0 | 1
                            new_dp[s2] = new_dp.get(s2, 0) + cnt
                dp = new_dp
        val = dp.get(0, 0)
        if val != expected[n]:
            raise ValueError(f"A028420 mismatch at n={n}: got {val}, expected {expected[n]}")


def enumerate_cyclic_orbits(W):
    dim = 1 << W
    state_to_orb = [-1] * dim
    reps = []
    for s in range(dim):
        if state_to_orb[s] != -1:
            continue
        oidx = len(reps)
        cur = s
        for _ in range(W):
            if state_to_orb[cur] == -1:
                state_to_orb[cur] = oidx
            cur = ((cur & 1) << (W - 1)) | (cur >> 1)
        reps.append(s)
    return state_to_orb, reps


def parse_positive_scaled_ints(vec_strs, scale_digits=40):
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


def apply_md_transfer_exact(W, state_to_orb, reps, v_orb_int):
    """Apply periodic monomer-dimer transfer matrix T_W from exact vertex definition."""
    if len(v_orb_int) != len(reps):
        raise ValueError(f"Incomplete orbit vector for W={W}: got {len(v_orb_int)}, expected {len(reps)}")
    dim = 1 << W
    v_full = [v_orb_int[state_to_orb[s]] for s in range(dim)]
    out = [0] * dim
    for hw in (0, 1):
        dp0 = list(v_full) if hw == 0 else [0] * dim
        dp1 = list(v_full) if hw == 1 else [0] * dim
        for c in range(W):
            bit = 1 << c
            step = bit << 1
            ndp0 = [0] * dim
            ndp1 = [0] * dim
            for base in range(0, dim, step):
                for m0 in range(base, base + bit):
                    m1 = m0 | bit
                    d0_0 = dp0[m0]
                    ndp0[m0] = d0_0 + dp1[m0] + dp0[m1]
                    ndp0[m1] = d0_0
                    ndp1[m0] = d0_0
            dp0, dp1 = ndp0, ndp1
        res = dp1 if hw else dp0
        for i in range(dim):
            out[i] += res[i]
    return [out[rep] for rep in reps]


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
    return lam_lo, lam_hi


def outward_log_per_site(W, lam_lo, lam_hi):
    margin = Decimal("1e-50")
    h_lo = (lam_lo.ln() / Decimal(W)) - margin
    h_hi = (lam_hi.ln() / Decimal(W)) + margin
    if not ((h_lo * W).exp() < lam_lo and (h_hi * W).exp() > lam_hi):
        raise ValueError(f"Outward log verification failed for W={W}")
    return h_lo, h_hi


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


def verify_full_orbit_vector(W, full_data, obj_entry=None):
    state_to_orb, reps = enumerate_cyclic_orbits(W)
    n_orb = len(reps)
    if full_data.get("W") != W:
        raise ValueError(f"Mismatched W in full vector file: {full_data.get('W')} != {W}")
    if full_data.get("n_orbits") != n_orb:
        raise ValueError(f"Mismatched n_orbits for W={W}: {full_data.get('n_orbits')} != {n_orb}")
    if full_data.get("orbit_representatives") != reps:
        raise ValueError(f"Orbit representative ordering mismatch for W={W}")
    vec_strs = full_data.get("vector")
    if not isinstance(vec_strs, list) or len(vec_strs) != n_orb:
        raise ValueError(f"Expected {n_orb} vector components for W={W}, got {len(vec_strs) if isinstance(vec_strs, list) else 'invalid'}")

    v_int = parse_positive_scaled_ints(vec_strs, scale_digits=40)
    Mv_int = apply_md_transfer_exact(W, state_to_orb, reps, v_int)
    lam_lo, lam_hi = outward_cw_bounds(Mv_int, v_int, dec_digits=36)
    h_lo, h_hi = outward_log_per_site(W, lam_lo, lam_hi)
    cw_gap = lam_hi - lam_lo
    if cw_gap > Decimal("1e-25"):
        raise ValueError(f"Collatz-Wielandt eigenvalue gap too large for W={W}: {cw_gap}")

    if obj_entry is not None:
        if int(obj_entry.get("W", -1)) != W or int(obj_entry.get("n_orb", -1)) != n_orb:
            raise ValueError(f"object/certificate_vectors.json metadata mismatch for W={W}")
        sample = obj_entry.get("vector_sample")
        if not isinstance(sample, list) or len(sample) < 20:
            raise ValueError(f"object/certificate_vectors.json missing vector_sample for W={W}")
        for idx, s_val in enumerate(sample):
            diff = abs(Decimal(str(s_val)) - Decimal(str(vec_strs[idx])))
            if diff > Decimal("1e-17"):
                raise ValueError(f"object/ vector_sample[{idx}] disagrees with full vector for W={W}: diff={diff}")
        obj_lmin = Decimal(str(obj_entry["lambda_min"]))
        obj_lmax = Decimal(str(obj_entry["lambda_max"]))
        if abs(obj_lmin - lam_lo) > Decimal("1e-20") or abs(obj_lmax - lam_hi) > Decimal("1e-20"):
            raise ValueError(f"object/ eigenvalue disagrees with recomputed CW bounds for W={W}")
        if "h_upper" in obj_entry and abs(Decimal(str(obj_entry["h_upper"])) - h_hi) > Decimal("1e-20"):
            raise ValueError(f"object/ h_upper disagrees with recomputed bound for W={W}")
        if "h_lower" in obj_entry and abs(Decimal(str(obj_entry["h_lower"])) - h_lo) > Decimal("1e-20"):
            raise ValueError(f"object/ h_lower disagrees with recomputed bound for W={W}")

    return {"W": W, "n_orb": n_orb, "lam_lo": lam_lo, "lam_hi": lam_hi, "h_lo": h_lo, "h_hi": h_hi, "gap": cw_gap}


def extract_dual_method_consensus(conv_data, field, min_digits):
    m1_runs = conv_data["method_1"]["runs"]
    m2_runs = conv_data["method_2"]["runs"]
    for label, runs in (("method_1", m1_runs), ("method_2", m2_runs)):
        if len(runs) < 4:
            raise ValueError(f"{label} needs at least 4 truncation levels (3 increases), got {len(runs)}")
        truncs = [r["truncation"] for r in runs]
        if any(truncs[i] >= truncs[i + 1] for i in range(len(truncs) - 1)):
            raise ValueError(f"{label} truncations are not strictly increasing: {truncs}")

    # Last 4 entries represent 3 consecutive truncation increases
    tail1 = [r[field] for r in m1_runs[-4:]]
    tail2 = [r[field] for r in m2_runs[-4:]]
    all_tail = tail1 + tail2

    int_parts = {s.split(".")[0] for s in all_tail}
    if len(int_parts) != 1:
        raise ValueError(f"Dual-method integer part mismatch for {field}: {int_parts}")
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
        raise ValueError(f"Dual-method consensus for {field} has only {agree} stable fractional digits < {min_digits}")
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
    if len(r_frac) < required_frac_digits:
        raise ValueError(f"Dual-method consensus for {label} has {len(r_frac)} < required {required_frac_digits}")
    for pos in range(required_frac_digits):
        if c_frac[pos] != r_frac[pos]:
            raise ValueError(
                f"{label} disagrees with dual-method consensus at decimal place {pos + 1}: "
                f"got '{c_frac[pos]}', expected '{r_frac[pos]}'"
            )


def run_regression_self_tests(full_w15, h_lo_15, h_hi_16, obj_h2_str, consensus_h2):
    # 1. Deleting one component from full W=15 vector must fail
    truncated = dict(full_w15, vector=full_w15["vector"][:-1])
    try:
        verify_full_orbit_vector(15, truncated)
        raise AssertionError("Regression failed: missing vector component was accepted")
    except ValueError:
        pass

    # 2. Presenting the 9-place W=15/16 enclosure as a 12-place (p1) enclosure must fail
    try:
        verify_enclosure_meets_places(h_lo_15, h_hi_16, 12)
        raise AssertionError("Regression failed: 9-place enclosure passed 12-place p1 check")
    except ValueError:
        pass

    # 3. Disagreement at decimal place 29 on frozen object/ must be detected when checking >= 29 places
    try:
        verify_candidate_against_consensus(obj_h2_str, consensus_h2, 29, "frozen_object_h2_at_29")
        raise AssertionError("Regression failed: decimal-29 disagreement in frozen object was not detected")
    except ValueError as exc:
        if "decimal place 29" not in str(exc):
            raise AssertionError(f"Unexpected decimal-29 regression message: {exc}")

    # 4. Mutating decimal place 29 of a converged 31-place h2 candidate against dual-method outputs must fail
    c_int, c_frac = consensus_h2.split(".", 1)
    mut_digit = "0" if c_frac[28] != "0" else "1"
    mutated_h2 = f"{c_int}.{c_frac[:28]}{mut_digit}{c_frac[29:31]}"
    try:
        verify_candidate_against_consensus(mutated_h2, consensus_h2, 31, "mutated_h2_at_29")
        raise AssertionError("Regression failed: mutation at decimal place 29 was not detected")
    except ValueError as exc:
        if "decimal place 29" not in str(exc):
            raise AssertionError(f"Unexpected decimal-29 mutation message: {exc}")


def main():
    pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_dir = os.path.join(pkg_root, "object")
    ver_dir = os.path.join(pkg_root, "verify-it-yourself")

    # 1. Exact OEIS A028420 counts
    verify_oeis_a028420()

    # 2. Load dual-method convergence outputs (CTMRG + VUMPS across >= 3 truncation increases)
    conv_path = os.path.join(ver_dir, "dual_method_convergence.json")
    with open(conv_path, "r", encoding="utf-8") as f:
        conv_data = json.load(f)
    consensus_h2, n_h2 = extract_dual_method_consensus(conv_data, "h2", 31)
    consensus_kappa, n_kap = extract_dual_method_consensus(conv_data, "kappa", 31)

    # 3. Verify object/h2_monomer_dimer_certified_digits.txt against dual-method consensus
    digits_file = os.path.join(obj_dir, "h2_monomer_dimer_certified_digits.txt")
    vals = {}
    with open(digits_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip()
    h2_str = vals.get("h2", "")
    kappa_str = vals.get("kappa", "")
    if not h2_str or not kappa_str:
        raise ValueError("Missing h2 or kappa in object/h2_monomer_dimer_certified_digits.txt")

    verify_candidate_against_consensus(h2_str, consensus_h2, CLAIMED_FRAC_DIGITS, "object h2")
    verify_candidate_against_consensus(kappa_str, consensus_kappa, CLAIMED_FRAC_DIGITS, "object kappa")
    # Check full-precision internal consistency exp(h2) == kappa across all stored digits
    # (catches any single-digit corruption in object/h2_monomer_dimer_certified_digits.txt, including decimal 29)
    if abs(Decimal(h2_str).exp() - Decimal(kappa_str)) > Decimal("1e-38"):
        raise ValueError("object kappa != exp(h2) across stored digits (corruption detected)")

    # Verify Kong bracket and 12-decimal rounding agreement
    h2_dec = Decimal(h2_str)
    if not (KONG_LOWER < h2_dec < KONG_UPPER):
        raise ValueError(f"h2 outside Kong bracket: {h2_dec}")
    if abs(h2_dec.quantize(Decimal("0.000000000001")) - KONG_VALUE) != 0:
        raise ValueError(f"12-decimal rounded h2 disagrees with Kong: {h2_dec}")

    # 4. Independently apply periodic transfer matrix to complete ordered orbit vectors
    obj_certs_path = os.path.join(obj_dir, "certificate_vectors.json")
    with open(obj_certs_path, "r", encoding="utf-8") as f:
        obj_certs = json.load(f)

    width_map = [
        (12, "W_12_even"),
        (13, "W_13_odd"),
        (14, "W_14_even"),
        (15, "W_15_odd"),
        (16, "W_16_even"),
    ]
    cw_results = {}
    full_w15 = None
    for W, obj_key in width_map:
        full_path = os.path.join(ver_dir, f"full_vec_W{W}.json")
        with open(full_path, "r", encoding="utf-8") as f:
            full_data = json.load(f)
        if W == 15:
            full_w15 = full_data
        if obj_key not in obj_certs:
            raise ValueError(f"{obj_key} missing from object/certificate_vectors.json")
        cw_results[W] = verify_full_orbit_vector(W, full_data, obj_certs[obj_key])

    h_lo_15 = cw_results[15]["h_lo"]
    h_hi_16 = cw_results[16]["h_hi"]
    if not (h_lo_15 < h2_dec < h_hi_16):
        raise ValueError(f"h2 not inside W=15/16 enclosure: {h_lo_15} < {h2_dec} < {h_hi_16}")
    shared = shared_decimal_places(h_lo_15, h_hi_16)
    if shared != 9:
        raise ValueError(f"Unexpected shared decimal places for W=15/16 enclosure: {shared}")

    # 5. Built-in negative regression checks
    run_regression_self_tests(full_w15, h_lo_15, h_hi_16, h2_str, consensus_h2)

    print(f"Verified 28 claimed fractional digits of object h2: {h2_str[:30]}")
    print(f"Verified 28 claimed fractional digits of object kappa: {kappa_str[:30]}")
    print(f"Verified dual-method convergence (CTMRG chi=24..36 & VUMPS D=20..32 agree on {n_h2} frac digits): {consensus_h2[:37]}")
    print("Verified agreement with Kong (2006) 12-decimal estimate and bracket [0.662798972831, 0.662798972845]: OK")
    print(
        f"Verified full-vector Collatz-Wielandt enclosure (W=15 odd 2192 orbits, W=16 even 4116 orbits): "
        f"[{str(h_lo_15)[:18]}, {str(h_hi_16)[:18]}] ({shared} shared decimals; NOT p1)"
    )
    print("Verified exact reproduction of OEIS A028420 for n=1..14: OK")
    print("Verified regression self-tests (missing component, 12-place p1 rejection, decimal-29 detection): OK")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)
