#!/usr/bin/env python3
"""Standalone high-precision complex line packing checker for (d=5, n=47).
Evaluates pairwise Hermitian inner products in 40-digit mpmath after normalization,
verifies claimed precision digits, and verifies negative tests (removed/duplicated vector).
"""

import sys
import os
import hashlib
import mpmath

EXPECTED_SHA = "e4a9955cacd99a53c63ab4c8df9b4c20fe63a0876ea1766437eadf49476e9346"
CLAIMED_PREFIX = "0.5365483510672764"


def evaluate_vectors(vecs, d, table_best, lower_bound, min_margin):
    if len(vecs) != 47:
        return False, f"Expected 47 vectors, got {len(vecs)}", None
    normed = []
    for j, v in enumerate(vecs):
        if len(v) != d:
            return False, f"Vector {j} has dimension {len(v)} != {d}", None
        norm = mpmath.sqrt(sum(c.real**2 + c.imag**2 for c in v))
        if norm <= mpmath.mpf("1e-20"):
            return False, f"Vector {j} has degenerate norm {norm}", None
        normed.append([c / norm for c in v])

    max_c = mpmath.mpf(0)
    for j in range(len(normed)):
        for k in range(j + 1, len(normed)):
            ip = sum(normed[j][m].conjugate() * normed[k][m] for m in range(d))
            overlap = mpmath.sqrt(ip.real**2 + ip.imag**2)
            if overlap > max_c:
                max_c = overlap

    drop = table_best - max_c
    if max_c < lower_bound:
        return False, f"Coherence {max_c} below lower bound {lower_bound}", max_c
    if drop < min_margin:
        return False, f"Lowering margin {drop} < {min_margin}", max_c
    return True, "OK", max_c


def check():
    mpmath.mp.dps = 40
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    obj_path = os.path.join(pkg_dir, "object", "5x47_v3r1t4s.txt")

    d, n = 5, 47
    table_best = mpmath.mpf("0.53660699")
    lower_bound = mpmath.mpf("0.50395263")
    min_margin = mpmath.mpf("1e-8")

    if not os.path.isfile(obj_path):
        print(f"FAIL: Object file not found: {obj_path}")
        return False

    with open(obj_path, "rb") as f:
        data_bytes = f.read()

    actual_sha = hashlib.sha256(data_bytes).hexdigest()
    if actual_sha != EXPECTED_SHA:
        print(f"FAIL: SHA256 mismatch: expected {EXPECTED_SHA}, got {actual_sha}")
        return False

    try:
        text = data_bytes.decode("utf-8")
        vals = [mpmath.mpf(line.strip()) for line in text.splitlines() if line.strip()]
    except Exception as e:
        print(f"FAIL: Could not parse floating point values: {e}")
        return False

    if len(vals) != 2 * d * n:
        print(f"FAIL: Expected {2*d*n} values, got {len(vals)}")
        return False

    reals = vals[:d * n]
    imags = vals[d * n:]
    vecs = [[mpmath.mpc(reals[j * d + m], imags[j * d + m]) for m in range(d)] for j in range(n)]

    ok, msg, max_c = evaluate_vectors(vecs, d, table_best, lower_bound, min_margin)
    if not ok:
        print(f"FAIL: {msg}")
        return False

    max_c_str = mpmath.nstr(max_c, 40)
    if not max_c_str.startswith(CLAIMED_PREFIX):
        print(f"FAIL: Recomputed digits {max_c_str} do not match claimed prefix {CLAIMED_PREFIX}")
        return False

    # Negative regression tests:
    ok_removed, msg_removed, _ = evaluate_vectors(vecs[:-1], d, table_best, lower_bound, min_margin)
    if ok_removed:
        print("FAIL: Removing a vector unexpectedly passed")
        return False

    vecs_dup = [list(v) for v in vecs]
    vecs_dup[-1] = list(vecs_dup[0])
    ok_dup, msg_dup, dup_mu = evaluate_vectors(vecs_dup, d, table_best, lower_bound, min_margin)
    if ok_dup:
        print("FAIL: Duplicating a vector unexpectedly passed")
        return False

    drop = table_best - max_c
    print("Object: object/5x47_v3r1t4s.txt")
    print(f"Dimension d={d}, Lines n={n}")
    print(f"Computed Coherence mu (40 digits): {max_c_str}")
    print(f"Claimed 16-digit Prefix Match   : {CLAIMED_PREFIX} (OK)")
    print(f"Leaderboard Record Coherence    : {table_best}")
    print(f"Theoretical Lower Bound         : {lower_bound}")
    print(f"Strict Lowering Margin          : {drop}")
    print(f"Regression (removed vector)     : rejected ({msg_removed})")
    print(f"Regression (duplicated vector)  : rejected (mu={mpmath.nstr(dup_mu, 6)}, {msg_dup})")
    print(f"VERIFIED: mu = {max_c_str} strictly beats {table_best} by {drop} >= 1e-8")
    print("PASS")
    return True


if __name__ == "__main__":
    sys.exit(0 if check() else 1)
