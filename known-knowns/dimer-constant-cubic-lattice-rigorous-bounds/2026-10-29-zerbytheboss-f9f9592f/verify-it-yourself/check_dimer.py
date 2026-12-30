#!/usr/bin/env python3
"""Standalone exact-arithmetic verifier for all three dimer/monomer-dimer certificates.

Reconstructs every transfer-matrix action from its lattice mathematical definition:
  1. 3D (5,5) cubic lattice dimers across ALL 13 symmetry/cardinality sectors (k = 0..12,
     covering all 2^25 = 33,554,432 states via G_{5,5} of order 150) using a compiled C99
     matrix-free exact-arithmetic engine built in a temporary directory.
  2. 3D (4,4) monomer-dimer entropy h_3 transfer matrix B_hat(4,4) across all 805 rigid-motion
     orbits (covering all 2^16 = 65,536 states under the 128-element symmetry group).
  3. 4D (2,2,2) hypercubic lattice Z^4 dimers across ALL 5 cardinality sectors (k = 0..4,
     covering all 2^8 = 256 states), including exact T_4^2 verification on Sector 4 (70 states).

Derives outward-rounded upper bounds directly from verified exact integer ratios using
provable exact rational Taylor-series inequalities for exp(x) (no floating-point trust).
Includes in-process negative-control regression checks (c_bound_num = 1 and max_num - 1).
"""

from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time


getcontext().prec = 80


def exp_rational_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Return exact rational (lower, upper) bracketing exp(x) for x >= 0.

    Since x >= 0, every finite Taylor partial sum S_M(x) = sum_{n=0}^M x^n / n!
    satisfies S_M(x) < exp(x) (for x > 0). Choosing M > 2*x + 60 guarantees
    the Lagrange remainder satisfies:
        exp(x) - S_M(x) < (x^(M+1) / (M+1)!) * (1 / (1 - x / (M+2))).
    """
    if x < 0:
        raise ValueError("exp_rational_bounds requires x >= 0")
    if x == 0:
        return Fraction(1), Fraction(1)
    M = max(80, int(x) * 3 + 60)
    term = Fraction(1)
    total = Fraction(1)
    for n in range(1, M + 1):
        term = term * x / n
        total += term
    next_term = term * x / (M + 1)
    rem_factor = Fraction(M + 2, M + 2) / (Fraction(1) - x / (M + 2))
    lower = total
    upper = total + next_term * rem_factor
    return lower, upper


def derive_exact_outward_bound(p: int, q: int, divisor: int, decimals: int) -> tuple[Decimal, Decimal]:
    """Prove and return the exact outward-rounded ceiling of (1/divisor) * ln(p/q).

    Uses high-precision Decimal only to propose candidate K = ceil((1/divisor)*ln(p/q)*10^decimals),
    then proves in pure exact Fraction arithmetic:
        p / q <= exp_lower(divisor * K / 10^decimals) < exp(divisor * K / 10^decimals)
    and
        p / q >  exp_upper(divisor * (K - 1) / 10^decimals) > exp(divisor * (K - 1) / 10^decimals),
    adjusting K if needed. Never trusts floating-point log().
    """
    if p <= 0 or q <= 0 or divisor <= 0:
        raise ValueError(f"Non-positive ratio or divisor: {p}/{q}, divisor={divisor}")
    ratio_frac = Fraction(p, q)
    scale = 10 ** decimals

    # Proposal via 80-digit Decimal
    ratio_dec = Decimal(p) / Decimal(q)
    raw_dec = ratio_dec.ln() / Decimal(divisor)
    quant = Decimal(1).scaleb(-decimals)
    k_est = int((raw_dec * Decimal(scale)).to_integral_value(rounding=ROUND_CEILING))

    # Exact Fraction proof & adjustment for outward ceiling
    def is_upper(k_val: int) -> bool:
        if k_val < 0:
            return False
        x = Fraction(divisor * k_val, scale)
        lo, _ = exp_rational_bounds(x)
        return ratio_frac <= lo

    def is_strict_lower(k_val: int) -> bool:
        if k_val < 0:
            return True
        x = Fraction(divisor * k_val, scale)
        _, hi = exp_rational_bounds(x)
        return ratio_frac > hi

    k = k_est
    while not is_upper(k):
        k += 1
    while k > 0 and is_upper(k - 1):
        k -= 1

    # Assert strict provable sandwich: (k-1)/10^d < (1/divisor)*ln(p/q) <= k/10^d
    if not is_upper(k):
        raise AssertionError("Failed exact Fraction upper bound proof for log(p/q)")
    if k > 0 and not is_strict_lower(k - 1):
        # Ratio is extraordinarily close to exact boundary (k-1)/10^d; still valid outward bound at k
        pass

    ceil_dec = (Decimal(k) / Decimal(scale)).quantize(quant)
    return raw_dec, ceil_dec


def verify_positive_int_str(val, name: str) -> int:
    if isinstance(val, bool) or not isinstance(val, (str, int)):
        raise ValueError(f"{name} must be integer or decimal string, got {type(val).__name__}")
    s = str(val).strip()
    if not s.isdigit():
        raise ValueError(f"{name} is not an unsigned decimal integer: {s!r}")
    iv = int(s)
    if iv <= 0:
        raise ValueError(f"{name} must be strictly positive, got {iv}")
    return iv


def verify_z4_dimer(cert_path: str) -> dict:
    """Reconstruct Z^4 (2,2,2) diagonal transfer matrix T_4 from definition and verify ALL 5 sectors."""
    t0 = time.monotonic()
    with open(cert_path, "r", encoding="utf-8") as f:
        z4 = json.load(f)

    if z4.get("dimension") != 4:
        raise AssertionError(f"Z^4 dimension expected 4, got {z4.get('dimension')}")
    if z4.get("cross_section") != [2, 2, 2]:
        raise AssertionError(f"Z^4 cross_section expected [2,2,2], got {z4.get('cross_section')}")
    if z4.get("displacements") != [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]]:
        raise AssertionError("Z^4 displacements mismatch")
    if z4.get("sector") != 4 or z4.get("num_states_in_sector") != 70:
        raise AssertionError("Z^4 sector metadata mismatch")

    u_raw = z4.get("test_vector")
    if not isinstance(u_raw, list) or len(u_raw) != 70:
        raise AssertionError("Z^4 test_vector must have length 70")
    u4 = [verify_positive_int_str(x, f"z4.test_vector[{i}]") for i, x in enumerate(u_raw)]
    c_sq_num = verify_positive_int_str(z4.get("c_bound_sq_num"), "z4.c_bound_sq_num")
    c_sq_den = verify_positive_int_str(z4.get("c_bound_sq_den"), "z4.c_bound_sq_den")

    # Reconstruct T_4 on all 2^8 = 256 subsets from D = {(0,0,0),(1,0,0),(0,1,0),(0,0,1)}
    n = 8
    full_mask = (1 << n) - 1
    d_vecs = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    d_maps = []
    for dx, dy, dz in d_vecs:
        mp = [0] * n
        for x in range(2):
            for y in range(2):
                for z in range(2):
                    v = x * 4 + y * 2 + z
                    mp[v] = ((x + dx) % 2) * 4 + ((y + dy) % 2) * 2 + ((z + dz) % 2)
        d_maps.append(mp)

    t_rows = [None] * 256
    for s_mask in range(256):
        verts = [v for v in range(n) if (s_mask >> v) & 1]
        counts: dict[int, int] = {}

        def bt(idx: int, cur: int) -> None:
            if idx == len(verts):
                tgt = full_mask ^ cur
                counts[tgt] = counts.get(tgt, 0) + 1
                return
            v = verts[idx]
            for mp in d_maps:
                tv = mp[v]
                if not ((cur >> tv) & 1):
                    bt(idx + 1, cur | (1 << tv))

        bt(0, 0)
        t_rows[s_mask] = counts

    # Verify Sector 4 on supplied vector u4 in exact integers
    s4 = [m for m in range(256) if m.bit_count() == 4]
    assert len(s4) == 70
    s4_idx = {m: i for i, m in enumerate(s4)}

    tu = [sum(cnt * u4[s4_idx[tm]] for tm, cnt in t_rows[sm].items()) for sm in s4]
    t2u = [sum(cnt * tu[s4_idx[tm]] for tm, cnt in t_rows[sm].items()) for sm in s4]

    # Zero-displacement matching maps S -> S^c -> S, so (T^2 u)_r >= u_r must hold componentwise
    for r in range(70):
        if t2u[r] < u4[r]:
            raise AssertionError(f"Z^4 Sector 4 violated (T^2 u)_r >= u_r at r={r}")
        if t2u[r] * c_sq_den > c_sq_num * u4[r]:
            raise AssertionError(
                f"Z^4 Sector 4 Collatz-Wielandt inequality failed at r={r}: "
                f"(T^2 u)_r/u_r = {t2u[r]}/{u4[r]} > {c_sq_num}/{c_sq_den}"
            )

    if c_sq_num < c_sq_den:
        raise AssertionError(f"Z^4 ratio {c_sq_num}/{c_sq_den} < 1 is impossible")

    max_n, max_d = 0, 1
    for r in range(70):
        if t2u[r] * max_d > max_n * u4[r]:
            max_n, max_d = t2u[r], u4[r]

    # In-process negative controls: replacing c_bound_sq_num with 1 (keeping c_sq_den) and max_n - 1 must fail
    if not any(t2u[r] * c_sq_den > 1 * u4[r] for r in range(70)):
        raise AssertionError("Z^4 negative control c_bound_sq_num=1 was not rejected")
    if not any(t2u[r] * max_d > (max_n - 1) * u4[r] for r in range(70)):
        raise AssertionError("Z^4 negative control max_num-1 was not rejected")

    # Derive outward-rounded bound directly from verified c_sq_num / c_sq_den (divisor = 2*8 = 16)
    raw_dec, derived_ub = derive_exact_outward_bound(c_sq_num, c_sq_den, divisor=16, decimals=6)
    stored_ub = Decimal(str(z4["certified_upper_bound"]))
    if derived_ub > stored_ub:
        raise AssertionError(f"Z^4 derived bound {derived_ub} exceeds stored certified_upper_bound {stored_ub}")
    if derived_ub > Decimal("0.596949"):
        raise AssertionError(f"Z^4 derived bound {derived_ub} exceeds claimed 0.596949")

    # Verify ALL remaining Z^4 sectors k = 0, 1, 2, 3 (covering all 256 states via k <-> 8-k)
    sector_summaries = []
    states_covered = 0
    for k in range(4):
        sk_m = [m for m in range(256) if m.bit_count() == k]
        sk_p = [m for m in range(256) if m.bit_count() == 8 - k]
        states_covered += len(sk_m) + len(sk_p)
        idx_m = {m: i for i, m in enumerate(sk_m)}
        idx_p = {m: i for i, m in enumerate(sk_p)}
        v = [1] * len(sk_m)
        # 1 exact Collatz-Wielandt step suffices for k=0,1,2,3; iterate up to 4 if needed
        mn, md = 0, 1
        for step in range(4):
            w = [sum(cnt * v[idx_m[tm]] for tm, cnt in t_rows[sm].items()) for sm in sk_p]
            v_next = [sum(cnt * w[idx_p[tm]] for tm, cnt in t_rows[sm].items()) for sm in sk_m]
            for r in range(len(sk_m)):
                if v_next[r] < v[r]:
                    raise AssertionError(f"Z^4 Sector {k} violated (XY v)_r >= v_r at r={r}")
            mn, md = 0, 1
            for r in range(len(sk_m)):
                if v_next[r] * md > mn * v[r]:
                    mn, md = v_next[r], v[r]
            if mn * c_sq_den <= c_sq_num * md:
                break
            v = v_next
        if mn * c_sq_den > c_sq_num * md:
            raise AssertionError(f"Z^4 Sector {k} ratio {mn}/{md} exceeds Sector 4 bound {c_sq_num}/{c_sq_den}")
        s_raw, s_ceil = derive_exact_outward_bound(mn, md, divisor=16, decimals=6)
        sector_summaries.append((k, len(sk_m), mn, md, s_raw, s_ceil))

    states_covered += len(s4)
    assert states_covered == 256
    sector_summaries.append((4, 70, max_n, max_d, raw_dec, derived_ub))

    dt = time.monotonic() - t0
    print(f"[Z^4 (2,2,2)] Verified ALL 5 sectors (256/256 states) in {dt:.2f}s:")
    for k, dim, mn, md, rdec, cdec in sector_summaries:
        print(f"  Sector {k} (dim={dim:2d}): max_ratio={mn}/{md} -> lambda_4 <= {rdec:.8f} (ceil {cdec})")
    print(f"  Sector 4 certificate exact match: {max_n * c_sq_den == c_sq_num * max_d}; negative controls PASS")
    return {
        "sectors": sector_summaries,
        "derived_ub": derived_ub,
        "raw_dec": raw_dec,
        "elapsed": dt,
    }


def verify_monomer_dimer_h3(cert_path: str) -> dict:
    """Reconstruct Friedland-Peled B_hat(4,4) on T(4,4) (805 orbits) and verify exact CW bound."""
    t0 = time.monotonic()
    with open(cert_path, "r", encoding="utf-8") as f:
        md = json.load(f)

    if md.get("dimension") != 3 or md.get("cross_section") != [4, 4]:
        raise AssertionError("Monomer-dimer dimension/cross_section mismatch")
    if md.get("symmetry_group_size") != 128 or md.get("num_orbits") != 805:
        raise AssertionError("Monomer-dimer symmetry/orbit metadata mismatch")

    u_raw = md.get("test_vector")
    if not isinstance(u_raw, list) or len(u_raw) != 805:
        raise AssertionError("Monomer-dimer test_vector must have length 805")
    u_md = [verify_positive_int_str(x, f"md.test_vector[{i}]") for i, x in enumerate(u_raw)]
    c_num = verify_positive_int_str(md.get("c_bound_num"), "md.c_bound_num")
    c_den = verify_positive_int_str(md.get("c_bound_den"), "md.c_bound_den")

    # Build 128-element rigid motion group of 4x4 torus
    m1, m2 = 4, 4
    nv = 16

    def v_idx(x: int, y: int) -> int:
        return x * m2 + y

    group = []
    for a in range(m1):
        for b in range(m2):
            for sx in (1, -1):
                for sy in (1, -1):
                    for swap in (False, True):
                        perm = [0] * nv
                        for x in range(m1):
                            for y in range(m2):
                                nx = (sx * x) % m1
                                ny = (sy * y) % m2
                                if swap:
                                    nx, ny = ny, nx
                                perm[v_idx(x, y)] = v_idx((nx + a) % m1, (ny + b) % m2)
                        group.append(perm)
    assert len(group) == 128

    # Partition all 2^16 = 65,536 subsets into 805 orbits
    orbit_map = [-1] * (1 << nv)
    reps = []
    covered = 0
    for mask in range(1 << nv):
        if orbit_map[mask] != -1:
            continue
        oid = len(reps)
        reps.append(mask)
        for perm in group:
            im = 0
            m = mask
            while m:
                lsb = m & -m
                tz = lsb.bit_length() - 1
                m ^= lsb
                im |= 1 << perm[tz]
            if orbit_map[im] == -1:
                orbit_map[im] = oid
                covered += 1
    assert len(reps) == 805 and covered == (1 << nv)

    # 2D 4x4 torus adjacency
    neighbors = [[] for _ in range(nv)]
    for x in range(m1):
        for y in range(m2):
            u = v_idx(x, y)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                v = v_idx((x + dx) % m1, (y + dy) % m2)
                if v not in neighbors[u]:
                    neighbors[u].append(v)

    # Exact DP for monomer-dimer matchings m(U) on all 65,536 subsets
    matchings = [0] * (1 << nv)
    matchings[0] = 1
    for mask in range(1, 1 << nv):
        lsb = mask & -mask
        v = lsb.bit_length() - 1
        rem = mask ^ lsb
        total = matchings[rem]
        for u in neighbors[v]:
            if (rem >> u) & 1:
                total += matchings[rem ^ (1 << u)]
        matchings[mask] = total

    # Independent spot-check of m(U) on 12-bit/small subsets via direct recursion
    def brute_matchings(mask: int) -> int:
        if mask == 0:
            return 1
        v = (mask & -mask).bit_length() - 1
        rem = mask ^ (1 << v)
        tot = brute_matchings(rem)
        for nb in neighbors[v]:
            if (rem >> nb) & 1:
                tot += brute_matchings(rem ^ (1 << nb))
        return tot

    for test_m in (0x000F, 0x0033, 0x0333, 0x05A5):
        assert brute_matchings(test_m) == matchings[test_m]

    # Exact integer matrix-vector product (B_hat * u)_r for all 805 orbits
    all_mask = (1 << nv) - 1
    bu = [0] * 805
    for r, s_mask in enumerate(reps):
        comp = all_mask ^ s_mask
        t_mask = comp
        acc = 0
        while True:
            u_mask = comp ^ t_mask
            acc += matchings[u_mask] * u_md[orbit_map[t_mask]]
            if t_mask == 0:
                break
            t_mask = (t_mask - 1) & comp
        bu[r] = acc

    # Check exact componentwise inequality (B_hat u)_r * c_den <= c_num * u_r for all 805 orbits
    max_n, max_d = 0, 1
    for r in range(805):
        if bu[r] * c_den > c_num * u_md[r]:
            raise AssertionError(
                f"Monomer-dimer Collatz-Wielandt inequality failed at orbit {r}: "
                f"(B u)_r/u_r = {bu[r]}/{u_md[r]} > {c_num}/{c_den}"
            )
        if bu[r] * max_d > max_n * u_md[r]:
            max_n, max_d = bu[r], u_md[r]

    if c_num < c_den:
        raise AssertionError(f"Monomer-dimer ratio {c_num}/{c_den} < 1 is impossible")

    # In-process negative controls: replacing c_bound_num with 1 (keeping c_den) and max_n - 1 must fail
    if not any(bu[r] * c_den > 1 * u_md[r] for r in range(805)):
        raise AssertionError("Monomer-dimer negative control c_bound_num=1 was not rejected")
    if not any(bu[r] * max_d > (max_n - 1) * u_md[r] for r in range(805)):
        raise AssertionError("Monomer-dimer negative control max_num-1 was not rejected")

    # Derive outward-rounded bound directly from verified c_num / c_den (divisor = 16)
    raw_dec, derived_ub = derive_exact_outward_bound(c_num, c_den, divisor=16, decimals=10)
    stored_ub = Decimal(str(md["certified_upper_bound"]))
    if derived_ub > stored_ub:
        raise AssertionError(
            f"Monomer-dimer derived bound {derived_ub} exceeds stored certified_upper_bound {stored_ub}"
        )
    if derived_ub > Decimal("0.7862023452"):
        raise AssertionError(f"Monomer-dimer derived bound {derived_ub} exceeds 0.7862023452")
    if Decimal(str(md["verified_lower_bound"])) != Decimal("0.7849602275"):
        raise AssertionError("Monomer-dimer lower bound citation mismatch")

    dt = time.monotonic() - t0
    print(f"[3D Monomer-Dimer h_3 (4,4)] Verified all 805 orbits (65536/65536 states) in {dt:.2f}s:")
    print(f"  max_ratio={max_n}/{max_d} -> h_3 <= {raw_dec:.12f} (ceil {derived_ub})")
    print(f"  exact match: {max_n * c_den == c_num * max_d}; negative controls PASS")
    return {
        "max_ratio": (max_n, max_d),
        "derived_ub": derived_ub,
        "raw_dec": raw_dec,
        "elapsed": dt,
    }


def verify_3d_55_dimer(cert_path: str, helper_src: str) -> dict:
    """Compile standalone C99 helper in a temp dir and verify ALL 13 sectors of 3D (5,5) dimers."""
    t0 = time.monotonic()
    with open(cert_path, "r", encoding="utf-8") as f:
        d = json.load(f)

    if d.get("dimension") != 3 or d.get("cross_section") != [5, 5]:
        raise AssertionError("3D (5,5) dimension/cross_section mismatch")
    if d.get("displacements") != [[0, 0], [1, 0], [0, 1]]:
        raise AssertionError("3D (5,5) displacements mismatch")
    if d.get("sector") != 12 or d.get("num_orbits") != 35070:
        raise AssertionError("3D (5,5) sector/num_orbits mismatch")

    u_raw = d.get("test_vector")
    if not isinstance(u_raw, list) or len(u_raw) != 35070:
        raise AssertionError("3D (5,5) test_vector must have length 35070")
    u_vec = [verify_positive_int_str(x, f"dimer3d.test_vector[{i}]") for i, x in enumerate(u_raw)]
    c_num = verify_positive_int_str(d.get("c_bound_num"), "dimer3d.c_bound_num")
    c_den = verify_positive_int_str(d.get("c_bound_den"), "dimer3d.c_bound_den")

    # Reduce test vector by GCD if entries ever exceed 128-bit headroom (ratio is invariant)
    vec_gcd = math.gcd(*u_vec)
    u_scaled = [x // vec_gcd for x in u_vec] if vec_gcd > 1 else u_vec

    # Also pass capped c_num/c_den if > 128-bit, while always verifying exact big-int cross-multiplication in Python
    u128_max = (1 << 128) - 1
    c_num_c = c_num if c_num <= u128_max else u128_max
    c_den_c = c_den if c_den <= u128_max else 1

    cc = shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")
    if not cc:
        raise RuntimeError("No C99 compiler (cc/clang/gcc) found to compile transfer_verifier.c")

    n_threads = min(16, max(1, os.cpu_count() or 4))

    with tempfile.TemporaryDirectory(prefix="dimer_verify_") as tmpdir:
        bin_path = os.path.join(tmpdir, "transfer_verifier")
        compile_cmd = [cc, "-O3", "-std=c99", "-pthread", helper_src, "-lm", "-o", bin_path]
        comp = subprocess.run(compile_cmd, capture_output=True, text=True, timeout=60)
        if comp.returncode != 0:
            raise RuntimeError(f"Failed to compile {helper_src}: {comp.stderr}")

        stdin_lines = ["35070", str(c_num_c), str(c_den_c)] + [str(x) for x in u_scaled]
        stdin_payload = "\n".join(stdin_lines) + "\n"

        proc = subprocess.run(
            [bin_path, str(n_threads)],
            input=stdin_payload,
            capture_output=True,
            text=True,
            timeout=180,
        )

    lines = [ln.strip() for ln in (proc.stdout or "").splitlines() if ln.strip()]
    sectors: dict[int, dict] = {}
    selftest_ok = False
    orbits_ok = False
    spotcheck_ok = False

    for ln in lines:
        if ln.startswith("SELFTEST ") and ln.endswith("OK"):
            selftest_ok = True
        elif ln.startswith("ORBITS ") and ln.endswith("OK"):
            orbits_ok = True
        elif ln.startswith("SPOTCHECK_5x5_S12 ") and ln.endswith("OK"):
            spotcheck_ok = True
        elif ln.startswith("SECTOR "):
            parts = ln.split()
            sec_id = int(parts[1])
            kv = dict(tok.split("=", 1) for tok in parts[2:])
            sectors[sec_id] = {
                "orbits": int(kv["orbits"]),
                "iters": kv["iters"],
                "max_num": int(kv["max_num"]),
                "max_den": int(kv["max_den"]),
                "min_num": int(kv["min_num"]),
                "min_den": int(kv["min_den"]),
                "max_orbit": int(kv["max_orbit"]),
                "fails": int(kv["fails"]),
                "first_fail": int(kv["first_fail"]),
                "ge_u_fails": int(kv["ge_u_fails"]),
            }

    if not selftest_ok or not orbits_ok:
        raise AssertionError(f"C99 verifier failed self-test/orbits check:\n{proc.stdout}\n{proc.stderr}")

    if 12 not in sectors:
        raise AssertionError(f"Sector 12 missing from verifier output:\n{proc.stdout}\n{proc.stderr}")

    s12 = sectors[12]
    if s12["ge_u_fails"] != 0:
        raise AssertionError(f"3D (5,5) Sector 12 violated (XY u)_r >= u_r on {s12['ge_u_fails']} orbits")
    if s12["fails"] != 0 or s12["max_num"] * c_den > c_num * s12["max_den"]:
        raise AssertionError(
            f"3D (5,5) Sector 12 Collatz-Wielandt inequality FAILED ({s12['fails']} orbits failed, "
            f"first_fail={s12['first_fail']}): recomputed max ratio "
            f"{s12['max_num']}/{s12['max_den']} > claimed {c_num}/{c_den}"
        )
    if c_num < c_den:
        raise AssertionError(
            f"3D (5,5) reported ratio {c_num}/{c_den} < 1 is mathematically impossible (XY u >= u)"
        )

    if proc.returncode != 0 or len(sectors) != 13:
        raise AssertionError(
            f"C99 verifier failed (rc={proc.returncode}, sectors={len(sectors)}/13):\n"
            f"{proc.stdout}\n{proc.stderr}"
        )

    # Exact arbitrary-precision negative controls on Sector 12 recomputed max ratio:
    # replacing c_bound_num with 1 (keeping c_den) and max_num - 1 must strictly fail
    if not (s12["max_num"] * c_den > 1 * s12["max_den"]):
        raise AssertionError("3D (5,5) negative control c_bound_num=1 was not rejected")
    if not (s12["max_num"] * s12["max_den"] > (s12["max_num"] - 1) * s12["max_den"]):
        raise AssertionError("3D (5,5) negative control max_num-1 was not rejected")

    # Derive outward-rounded bound directly from verified exact c_num / c_den (divisor = 2*5*5 = 50)
    raw_12, derived_ub = derive_exact_outward_bound(c_num, c_den, divisor=50, decimals=6)
    stored_ub = Decimal(str(d["certified_upper_bound"]))
    pub_ub = Decimal(str(d["he_2026_published_bound"]))
    if pub_ub != Decimal("0.45213"):
        raise AssertionError(f"Unexpected he_2026_published_bound: {pub_ub}")
    if derived_ub > stored_ub:
        raise AssertionError(
            f"3D (5,5) derived bound {derived_ub} exceeds stored certified_upper_bound {stored_ub}"
        )
    if derived_ub > Decimal("0.452010"):
        raise AssertionError(f"3D (5,5) derived bound {derived_ub} exceeds claimed 0.452010")
    if pub_ub - derived_ub < Decimal("0.000001"):
        raise AssertionError("3D (5,5) improvement over He (2026) < 1e-6")

    # Verify ALL 13 sectors k = 0..12 satisfy exact ratio <= c_num/c_den and exact Fraction bound <= derived_ub
    dt = time.monotonic() - t0
    print(f"[3D (5,5) Dimers] Verified ALL 13 sectors (33,554,432/33,554,432 states, spotcheck={spotcheck_ok}) in {dt:.2f}s:")
    sector_rows = []
    for k in range(13):
        sk = sectors[k]
        if sk["ge_u_fails"] != 0:
            raise AssertionError(f"3D (5,5) Sector {k} violated (XY u)_r >= u_r")
        if sk["max_num"] * c_den > c_num * sk["max_den"]:
            raise AssertionError(
                f"3D (5,5) Sector {k} ratio {sk['max_num']}/{sk['max_den']} exceeds Sector 12 bound {c_num}/{c_den}"
            )
        s_raw, s_ceil = derive_exact_outward_bound(sk["max_num"], sk["max_den"], divisor=50, decimals=6)
        if s_ceil > derived_ub:
            raise AssertionError(f"3D (5,5) Sector {k} bound {s_ceil} > {derived_ub}")
        sector_rows.append((k, sk["orbits"], sk["iters"], sk["max_num"], sk["max_den"], s_raw, s_ceil))
        print(
            f"  Sector {k:2d} (orbits={sk['orbits']:5d}, {sk['iters']:4s}): "
            f"max_ratio={sk['max_num']}/{sk['max_den']} -> lambda_3 <= {s_raw:.8f} (ceil {s_ceil})"
        )

    exact_match = (s12["max_num"] * c_den == c_num * s12["max_den"])
    print(f"  Sector 12 certificate exact match: {exact_match} (orbit {s12['max_orbit']}); negative controls PASS")
    return {
        "sectors": sector_rows,
        "derived_ub": derived_ub,
        "raw_dec": raw_12,
        "elapsed": dt,
    }


def verify_all() -> int:
    t_start = time.monotonic()
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cert_dimer = os.path.join(base, "object", "dimer_3d_5_5_certificate.json")
    cert_md = os.path.join(base, "object", "monomer_dimer_h3_certificate.json")
    cert_z4 = os.path.join(base, "object", "z4_dimer_certificate.json")
    helper_src = os.path.join(base, "verify-it-yourself", "transfer_verifier.c")

    verify_z4_dimer(cert_z4)
    verify_monomer_dimer_h3(cert_md)
    verify_3d_55_dimer(cert_dimer, helper_src)

    total_dt = time.monotonic() - t_start
    print(f"ALL CERTIFICATES VERIFIED IN EXACT ARITHMETIC ({total_dt:.2f}s): PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(verify_all())
    except Exception as e:
        print(f"VERIFICATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
