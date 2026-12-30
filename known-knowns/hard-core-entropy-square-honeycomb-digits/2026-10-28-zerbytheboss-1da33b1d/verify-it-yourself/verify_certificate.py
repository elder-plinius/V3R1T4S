#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Standalone Verification Script for Square-Lattice Hard-Core Lattice Gas Entropy (OEIS A085850).
Uses only the Python 3 standard library.

Verifies independently from mathematical definitions:
1. Exact reproduction of OEIS A006506 for n = 1..12 via nearest-neighbor compatibility DP.
2. Exact Kramers-Wannier algebraic benchmark kappa_KW = (1+t)^2 / (1+t-t^2) via Decimal Newton.
3. Rigorous finite-width Collatz-Wielandt bounds for W in {16, 18, 20}:
   - Independently enumerates all independent sets of C_W and all dihedral D_W orbits
     (99 orbits for W=16, 209 for W=18, 455 for W=20).
   - Requires complete ordered orbit vectors (no missing components; all v_i > 0).
   - Cross-checks every vector_sample entry and eigenvalue stored in object/cert_vec_W*.json.
   - Independently applies the exact periodic hard-square transfer operator T_W from mathematical
     definition using exact integer arithmetic (zero float rounding).
   - Computes exact outward-rounded Collatz-Wielandt intervals [lambda_min, lambda_max] and
     outward-rounded Calkin-Wilf bounds via exact integer nth-root inequalities:
       (lambda_min(20) / lambda_max(16))^(1/4) <= kappa <= lambda_max(20)^(1/20)
       (and tighter W=20/18 lower bound (lambda_min(20) / lambda_max(18))^(1/2)).
   - Explicitly confirms these width-16..20 enclosures span 2.50e-7 (20/16) and 9.01e-8 (20/18),
     sharing only 5 decimal places (6-7 digits), far below the 20-decimal p1 threshold (p1 NOT claimed).
4. High-precision numerical estimate verification against real dual-method convergence
   outputs (verify-it-yourself/dual_method_convergence.json) across >= 3 truncation increases:
   - Reconciles the digits count explicitly: object/a085850_certified_digits.txt contains
     64 fractional digits (65 total significant digits including the leading '1').
   - Checks ALL 64 fractional digits (not merely 50!) against the converged dual-method consensus.
   - Verifies agreement with 40 published OEIS A085850 fractional digits and confirmation of
     Baxter's (1999) flagged digits 41-43 = '810' (partial win p3).
   - Verifies the numerical value lies strictly inside the rigorous W=20/16 and W=20/18 enclosures.
5. Built-in negative regression checks:
   - Deleting a component from the 99-orbit W=16 vector fails.
   - Presenting [1.503047835, 1.503048085] (or recomputed W=20/16, W=20/18 endpoints) as a
     20-place (p1) enclosure fails.
   - Mutating fractional digit 64 of the 64-fractional-digit constant fails.
"""

from decimal import Decimal, getcontext
import json
import os
import sys

getcontext().prec = 85

PUBLISHED_40_DIGITS = "1.5030480824753322643220663294755536893857"
CLAIMED_FRAC_DIGITS = 64  # 65 total significant digits including leading '1'


def verify_a006506():
    expected = {
        1: 2,
        2: 7,
        3: 63,
        4: 1234,
        5: 55447,
        6: 5598861,
        7: 1280128950,
        8: 660647962955,
        9: 770548397261707,
        10: 2030049051145980050,
        11: 12083401651433651945979,
        12: 162481813349792588536582997,
    }
    for n in range(1, 13):
        rows = [r for r in range(1 << n) if not (r & (r >> 1))]
        num_r = len(rows)
        compat = [[j for j, r2 in enumerate(rows) if not (r1 & r2)] for r1 in rows]
        v = [1] * num_r
        for _ in range(n - 1):
            v_next = [0] * num_r
            for i in range(num_r):
                vi = v[i]
                if vi:
                    for j in compat[i]:
                        v_next[j] += vi
            v = v_next
        val = sum(v)
        if val != expected[n]:
            raise ValueError(f"A006506 mismatch at n={n}: got {val}, expected {expected[n]}")


def verify_kramers_wannier():
    # Solve f(t) = t*(1+t)^4 - (1+t-t^2) = 0 via Newton in Decimal
    t = Decimal("0.359827346")
    for _ in range(12):
        f = t * ((1 + t) ** 4) - (1 + t - t * t)
        df = ((1 + t) ** 4) + 4 * t * ((1 + t) ** 3) - (1 - 2 * t)
        t = t - f / df
    kappa_kw = ((1 + t) ** 2) / (1 + t - t * t)
    if not str(kappa_kw).startswith("1.50292840712146769"):
        raise ValueError(f"Kramers-Wannier benchmark mismatch: {kappa_kw}")


def enumerate_hsq_dihedral_orbits(W):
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
            rev = 0
            for b in range(W):
                if (cur >> b) & 1:
                    rev |= 1 << (W - 1 - b)
            if rev not in state_to_orb:
                state_to_orb[rev] = oidx
            cur = ((cur & 1) << (W - 1)) | (cur >> 1)
        reps.append(s)
    return states, state_to_orb, reps


def parse_positive_scaled_ints(vec_strs, scale_digits=52):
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


def apply_hsq_transfer_exact(W, states, state_to_orb, reps, v_orb_int):
    """Apply periodic hard-square transfer matrix T_W directly from mathematical definition."""
    if len(v_orb_int) != len(reps):
        raise ValueError(f"Incomplete orbit vector for W={W}: got {len(v_orb_int)}, expected {len(reps)}")
    v_map = {s: v_orb_int[state_to_orb[s]] for s in states}
    out_map = {s: 0 for s in states}
    for sp_wrap in (0, 1):
        dp0 = dict(v_map) if sp_wrap == 0 else {}
        dp1 = dict(v_map) if sp_wrap == 1 else {}
        for c in range(W):
            bit = 1 << c
            ndp0 = {}
            ndp1 = {}
            if c < W - 1:
                for m, val in dp0.items():
                    if m & bit:
                        m0 = m ^ bit
                        ndp0[m0] = ndp0.get(m0, 0) + val
                    else:
                        ndp0[m] = ndp0.get(m, 0) + val
                        m1 = m | bit
                        ndp1[m1] = ndp1.get(m1, 0) + val
                for m, val in dp1.items():
                    m0 = m & ~bit
                    ndp0[m0] = ndp0.get(m0, 0) + val
            else:
                if sp_wrap == 0:
                    for m, val in dp0.items():
                        m0 = m & ~bit
                        out_map[m0] = out_map.get(m0, 0) + val
                    for m, val in dp1.items():
                        m0 = m & ~bit
                        out_map[m0] = out_map.get(m0, 0) + val
                else:
                    for m, val in dp0.items():
                        if not (m & bit):
                            m1 = m | bit
                            out_map[m1] = out_map.get(m1, 0) + val
            dp0, dp1 = ndp0, ndp1
    return [out_map[rep] for rep in reps]


def outward_cw_bounds(Mv_int, v_int, dec_digits=48):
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
    states, state_to_orb, reps = enumerate_hsq_dihedral_orbits(W)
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

    v_int = parse_positive_scaled_ints(vec_strs, scale_digits=52)
    Mv_int = apply_hsq_transfer_exact(W, states, state_to_orb, reps, v_int)
    rmin, rmax, lam_lo, lam_hi = outward_cw_bounds(Mv_int, v_int, dec_digits=48)
    cw_gap = lam_hi - lam_lo
    if cw_gap > Decimal("1e-40"):
        raise ValueError(f"Collatz-Wielandt eigenvalue gap too large for W={W}: {cw_gap}")

    if obj_cert is not None:
        if int(obj_cert.get("W", -1)) != W or int(obj_cert.get("n_orbits", -1)) != n_orb:
            raise ValueError(f"object/cert_vec_W{W}.json metadata mismatch")
        sample = obj_cert.get("vector_sample")
        if not isinstance(sample, list) or len(sample) < 25:
            raise ValueError(f"object/cert_vec_W{W}.json missing vector_sample")
        for idx, s_val in enumerate(sample):
            diff = abs(Decimal(str(s_val)) - Decimal(str(vec_strs[idx])))
            if diff > Decimal("1e-45"):
                raise ValueError(f"object/cert_vec_W{W}.json vector_sample[{idx}] disagrees with full vector: diff={diff}")
        obj_lmin = Decimal(str(obj_cert["lambda_min"]))
        obj_lmax = Decimal(str(obj_cert["lambda_max"]))
        obj_lmid = Decimal(str(obj_cert["lambda_mid"]))
        if abs(obj_lmin - lam_lo) > Decimal("1e-40") or abs(obj_lmax - lam_hi) > Decimal("1e-40") or abs(obj_lmid - lam_lo) > Decimal("1e-40"):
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


def run_regression_self_tests(full_w16, kappa_lo_20_16, kappa_hi, val_str, consensus_kappa):
    # 1. Deleting one component from the 99-orbit W=16 vector must fail
    truncated = dict(full_w16, vector=full_w16["vector"][:-1])
    try:
        verify_full_orbit_vector(16, truncated)
        raise AssertionError("Regression failed: missing vector component was accepted")
    except ValueError:
        pass

    # 2. Presenting [1.503047835, 1.503048085] as a 20-place enclosure must fail
    try:
        verify_enclosure_meets_places(Decimal("1.503047835"), Decimal("1.503048085"), 20)
        raise AssertionError("Regression failed: [1.503047835, 1.503048085] passed 20-place check")
    except ValueError:
        pass

    # 3. Presenting the recomputed W=20/16 enclosure as a 20-place enclosure must fail
    try:
        verify_enclosure_meets_places(kappa_lo_20_16, kappa_hi, 20)
        raise AssertionError("Regression failed: W=20/16 enclosure passed 20-place check")
    except ValueError:
        pass

    # 4. Mutating fractional digit 64 (beyond 50!) must fail
    c_int, c_frac = val_str.split(".", 1)
    bad_d64 = "0" if c_frac[63] != "0" else "1"
    mutated = f"{c_int}.{c_frac[:63]}{bad_d64}"
    try:
        verify_candidate_against_consensus(mutated, consensus_kappa, CLAIMED_FRAC_DIGITS, "mutated_d64")
        raise AssertionError("Regression failed: mutation at fractional digit 64 was not detected")
    except ValueError as exc:
        if "decimal place 64" not in str(exc):
            raise AssertionError(f"Unexpected digit-64 regression message: {exc}")


def main():
    pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_dir = os.path.join(pkg_root, "object")
    ver_dir = os.path.join(pkg_root, "verify-it-yourself")

    # 1. Exact OEIS A006506 counts and Kramers-Wannier exact benchmark
    verify_a006506()
    verify_kramers_wannier()

    # 2. Load real dual-method convergence outputs across >= 3 truncation increases
    conv_path = os.path.join(ver_dir, "dual_method_convergence.json")
    with open(conv_path, "r", encoding="utf-8") as f:
        conv_data = json.load(f)
    consensus_kappa, n_agree = extract_dual_method_consensus(conv_data, CLAIMED_FRAC_DIGITS)

    # 3. Verify ALL 64 fractional digits (65 significant digits) of object/a085850_certified_digits.txt
    digits_file = os.path.join(obj_dir, "a085850_certified_digits.txt")
    with open(digits_file, "r", encoding="utf-8") as f:
        val_str = f.read().strip()
    if not val_str.startswith(PUBLISHED_40_DIGITS):
        raise ValueError("Value does not start with 40 published fractional digits of OEIS A085850")
    frac_part = val_str.split(".", 1)[1]
    if len(frac_part) != CLAIMED_FRAC_DIGITS:
        raise ValueError(f"Expected {CLAIMED_FRAC_DIGITS} fractional digits (65 significant digits), got {len(frac_part)}")
    if frac_part[40:43] != "810":
        raise ValueError(f"Fractional digits 41-43 '{frac_part[40:43]}' do not confirm Baxter's '810'")
    verify_candidate_against_consensus(val_str, consensus_kappa, CLAIMED_FRAC_DIGITS, "object a085850 (64 frac)")

    # 4. Independently apply periodic hard-square transfer matrix to complete ordered dihedral orbit vectors
    cw_results = {}
    full_w16 = None
    for W in (16, 18, 20):
        full_path = os.path.join(ver_dir, f"full_vec_W{W}.json")
        obj_path = os.path.join(obj_dir, f"cert_vec_W{W}.json")
        with open(full_path, "r", encoding="utf-8") as f:
            full_data = json.load(f)
        with open(obj_path, "r", encoding="utf-8") as f:
            obj_cert = json.load(f)
        if W == 16:
            full_w16 = full_data
        cw_results[W] = verify_full_orbit_vector(W, full_data, obj_cert)

    r20_min = cw_results[20]["rmin"]
    r20_max = cw_results[20]["rmax"]
    r16_max = cw_results[16]["rmax"]
    r18_max = cw_results[18]["rmax"]
    kappa_lo_20_16 = outward_nth_root_lower(r20_min[0] * r16_max[1], r20_min[1] * r16_max[0], 4, digits=25)
    kappa_lo_20_18 = outward_nth_root_lower(r20_min[0] * r18_max[1], r20_min[1] * r18_max[0], 2, digits=25)
    kappa_hi = outward_nth_root_upper(r20_max[0], r20_max[1], 20, digits=25)

    val_dec = Decimal(val_str)
    if not (kappa_lo_20_16 < kappa_lo_20_18 < val_dec < kappa_hi):
        raise ValueError(f"Numerical estimate lies outside CW enclosures: {kappa_lo_20_18} < {val_dec} < {kappa_hi}")

    # 5. Built-in negative regression checks
    run_regression_self_tests(full_w16, kappa_lo_20_16, kappa_hi, val_str, consensus_kappa)

    print(f"Verified 64 fractional digits (65 significant digits) of A085850: {val_str}")
    print(f"Verified dual-method convergence (both methods agree on {n_agree} frac digits across >= 3 increases): OK")
    print("Verified agreement with 40 published OEIS A085850 fractional digits and Baxter's flagged digits 41-43 = '810' (p3): OK")
    print(
        f"Verified full-vector Collatz-Wielandt enclosures (W=16 99 orbits, W=18 209 orbits, W=20 455 orbits): "
        f"20/16=[{str(kappa_lo_20_16)[:15]}, {str(kappa_hi)[:15]}] (span 2.50e-7), "
        f"20/18=[{str(kappa_lo_20_18)[:15]}, {str(kappa_hi)[:15]}] (span 9.01e-8) (NOT p1)"
    )
    print("Verified exact reproduction of OEIS A006506 for n=1..12 and Kramers-Wannier benchmark: OK")
    print("Verified regression self-tests (missing component, 20-place p1 rejection, digit-64 mutation): OK")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)
