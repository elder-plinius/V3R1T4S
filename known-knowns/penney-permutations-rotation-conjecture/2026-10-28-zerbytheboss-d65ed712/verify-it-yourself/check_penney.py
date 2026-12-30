#!/usr/bin/env python3
"""Standalone verifier for penney-permutations-rotation-conjecture.

Recomputes every single (A(H), B(H), R(H)) triple directly from (sigma, tau, H)
via exact consecutive-pattern integer DP for:
1. All 24 permutations in S_4 (object/s4_certificates.json, Partial Win p1).
2. All 120 permutations in S_5 at H=16 (object/s5_rational_intervals.json,
   exact rational intervals only; p2 remains open because every H=16 interval
   contains 1/2).

Also includes a regression self-test confirming that incrementing A by 1 and
decrementing R by 1 for 1234 at H=23 is rejected.
"""

from collections import defaultdict
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile


def _to_pattern(seq):
    order = sorted(range(len(seq)), key=lambda i: seq[i])
    rank = [0] * len(seq)
    for r, idx in enumerate(order):
        rank[idx] = r + 1
    return tuple(rank)


def _dp_solve_py(sigma, tau, H):
    k = len(sigma)
    counts = {(1,): 1}
    for m in range(2, k):
        nc = defaultdict(int)
        for st, cnt in counts.items():
            for v in range(1, m + 1):
                nst = tuple(x if x < v else x + 1 for x in st) + (v,)
                nc[nst] += cnt
        counts = nc
    av_s, av_t = {}, {}
    for m in range(k, H + 1):
        nc = defaultdict(int)
        am = bm = 0
        for st, cnt in counts.items():
            for v in range(1, m + 1):
                sh = tuple(x if x < v else x + 1 for x in st)
                pat = _to_pattern(sh + (v,))
                if pat == sigma:
                    am += cnt
                elif pat == tau:
                    bm += cnt
                else:
                    nc[sh[1:] + (v,)] += cnt
        counts = nc
        av_s[m] = am
        av_t[m] = bm
    fact_H = math.factorial(H)
    A = sum(av_s[j] * (fact_H // math.factorial(j)) for j in range(k, H + 1))
    B = sum(av_t[j] * (fact_H // math.factorial(j)) for j in range(k, H + 1))
    R = sum(counts.values())
    assert A + B + R == fact_H
    return A, B, R, fact_H


def recompute_all_triples(queries, base_dir):
    """Recompute every (sigma, tau, H) triple directly from the pattern and horizon."""
    c_src = os.path.join(base_dir, "verify-it-yourself", "dp_recount.c")
    cc = shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")
    if cc and os.path.isfile(c_src):
        with tempfile.TemporaryDirectory(prefix="penney_dp_") as tmpd:
            exe = os.path.join(tmpd, "dp_recount")
            comp = subprocess.run([cc, "-O2", "-std=c99", c_src, "-o", exe], capture_output=True, text=True)
            if comp.returncode == 0:
                lines = [
                    f"{len(s)} {H} {' '.join(map(str, s))} {' '.join(map(str, t))}"
                    for (s, t, H) in queries
                ]
                run = subprocess.run(
                    [exe],
                    input="\n".join(lines) + "\n",
                    capture_output=True,
                    text=True,
                    check=True,
                )
                out_lines = [ln.strip() for ln in run.stdout.splitlines() if ln.strip()]
                assert len(out_lines) == len(queries), f"Recount output count mismatch: {len(out_lines)} != {len(queries)}"
                results = {}
                for (s, t, H), ln in zip(queries, out_lines):
                    A_s, B_s, R_s, F_s = ln.split()
                    results[(s, t, H)] = (int(A_s), int(B_s), int(R_s), int(F_s))
                return results
    return {(s, t, H): _dp_solve_py(s, t, H) for (s, t, H) in queries}


def check_s4_entry(c, recomputed_map):
    sigma = tuple(c["sigma"])
    tau = tuple(c["tau"])
    assert len(sigma) == 4 and sorted(sigma) == [1, 2, 3, 4], f"Invalid sigma: {sigma}"
    expected_tau = (sigma[3], sigma[0], sigma[1], sigma[2])
    assert tau == expected_tau, f"Tau mismatch for {sigma}: expected {expected_tau}, got {tau}"

    H = int(c["horizon"])
    assert 4 <= H <= 36, f"Horizon {H} out of bounds"

    A = int(c["A"])
    B = int(c["B"])
    R = int(c["R"])
    H_fact = int(c["H_fact"])

    expected_fact = math.factorial(H)
    assert H_fact == expected_fact, f"H_fact mismatch for H={H}"
    assert A + B + R == H_fact, f"Partition count mismatch: A+B+R={A+B+R} != {H_fact}"

    dp_A, dp_B, dp_R, dp_F = recomputed_map[(sigma, tau, H)]
    assert (A, B, R, H_fact) == (dp_A, dp_B, dp_R, dp_F), (
        f"Exact DP recount mismatch for {sigma} -> {tau} at H={H}: "
        f"stored=({A},{B},{R}) != recomputed=({dp_A},{dp_B},{dp_R})"
    )

    assert 2 * (A + R) < H_fact, f"Tail bound violated for {sigma}: 2*(A+R)={2*(A+R)} >= {H_fact}"
    assert 2 * B > H_fact, f"Bob win bound violated for {sigma}: 2*B={2*B} <= {H_fact}"

    a_f = A / H_fact
    b_f = B / H_fact
    ar_f = (A + R) / H_fact
    assert f"{a_f:.7f}" == f"{float(c['A_over_fact']):.7f}", f"A float mismatch: {a_f:.7f} vs {c['A_over_fact']}"
    assert f"{b_f:.7f}" == f"{float(c['B_over_fact']):.7f}", f"B float mismatch: {b_f:.7f} vs {c['B_over_fact']}"
    assert f"{ar_f:.7f}" == f"{float(c['A_plus_R_over_fact']):.7f}", f"AR float mismatch: {ar_f:.7f} vs {c['A_plus_R_over_fact']}"


def verify_s4(base_dir):
    obj_path = os.path.join(base_dir, "object", "s4_certificates.json")
    if not os.path.isfile(obj_path):
        obj_path = "object/s4_certificates.json"
    with open(obj_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data.get("target_id") == "penney-permutations-rotation-conjecture", "Incorrect target_id in s4"
    assert data.get("claim") == "p1", "Incorrect claim in s4"
    assert data.get("symmetric_group") == "S_4", "Incorrect group in s4"

    certs = data.get("certificates", [])
    assert len(certs) == 24, f"Expected 24 certificates for S_4, got {len(certs)}"

    queries = []
    seen_sigmas = set()
    entry_1234 = None
    for c in certs:
        sigma = tuple(c["sigma"])
        tau = tuple(c["tau"])
        H = int(c["horizon"])
        assert sigma not in seen_sigmas, f"Duplicate sigma: {sigma}"
        seen_sigmas.add(sigma)
        queries.append((sigma, tau, H))
        if sigma == (1, 2, 3, 4):
            entry_1234 = dict(c)

    recomputed = recompute_all_triples(queries, base_dir)
    for c in certs:
        check_s4_entry(c, recomputed)

    assert len(seen_sigmas) == 24, "Did not verify all 24 permutations of S_4"

    # Negative regression test: (A+1, B, R-1) on 1234 at H=23 must fail exact DP recount
    assert entry_1234 is not None and int(entry_1234["horizon"]) == 23
    mutated = dict(entry_1234)
    mutated["A"] = str(int(entry_1234["A"]) + 1)
    mutated["R"] = str(int(entry_1234["R"]) - 1)
    rejected = False
    try:
        check_s4_entry(mutated, recomputed)
    except AssertionError:
        rejected = True
    assert rejected, "Regression failure: verifier accepted +1/-1 perturbation on 1234 at H=23"

    print("  [PASS] All 24 S_4 Penney rotation certificates (p1) independently recomputed and verified!")
    print("  [PASS] Negative regression test: (A+1, B, R-1) mutation on 1234 at H=23 rejected.")


def verify_s5(base_dir):
    obj_path = os.path.join(base_dir, "object", "s5_rational_intervals.json")
    if not os.path.isfile(obj_path):
        obj_path = "object/s5_rational_intervals.json"
    with open(obj_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data.get("target_id") == "penney-permutations-rotation-conjecture", "Incorrect target_id in s5"
    assert data.get("symmetric_group") == "S_5", "Incorrect group in s5"
    assert data.get("horizon") == 16, "Expected horizon 16"
    assert data.get("total_permutations") == 120, "Expected 120 permutations"
    assert data.get("symmetry_classes") == 60, "Expected 60 classes"

    intervals = data.get("intervals", [])
    assert len(intervals) == 120, f"Expected 120 intervals, got {len(intervals)}"

    queries = []
    seen_sigmas = {}
    H16_fact = math.factorial(16)
    assert H16_fact == 20922789888000

    for item in intervals:
        sigma = tuple(item["sigma"])
        tau = tuple(item["tau"])
        assert len(sigma) == 5 and sorted(sigma) == [1, 2, 3, 4, 5], f"Invalid sigma: {sigma}"
        assert sigma not in seen_sigmas, f"Duplicate sigma: {sigma}"
        expected_tau = (sigma[4], sigma[0], sigma[1], sigma[2], sigma[3])
        assert tau == expected_tau, f"Tau mismatch for {sigma}: expected {expected_tau}, got {tau}"
        queries.append((sigma, tau, 16))
        seen_sigmas[sigma] = (int(item["A"]), int(item["B"]), int(item["R"]))

    recomputed = recompute_all_triples(queries, base_dir)
    straddle_count = 0
    for item in intervals:
        sigma = tuple(item["sigma"])
        tau = tuple(item["tau"])
        expected_comp = tuple(6 - x for x in sigma)
        assert tuple(item["complement_symmetric_to"]) == expected_comp, f"Complement mismatch for {sigma}"

        A = int(item["A"])
        B = int(item["B"])
        R = int(item["R"])
        H_fact = int(item["H_fact"])
        assert H_fact == H16_fact, f"H_fact mismatch: {H_fact} != {H16_fact}"
        assert A + B + R == H16_fact, f"Count partition mismatch: A+B+R={A+B+R} != {H16_fact}"

        dp_A, dp_B, dp_R, dp_F = recomputed[(sigma, tau, 16)]
        assert (A, B, R, H_fact) == (dp_A, dp_B, dp_R, dp_F), (
            f"Exact DP recount mismatch for S_5 {sigma} -> {tau} at H=16: "
            f"stored=({A},{B},{R}) != recomputed=({dp_A},{dp_B},{dp_R})"
        )

        assert B > A, f"Conditional direction failed in S_5 at {sigma}: B={B} <= A={A}"
        assert item["rational_interval_alice"] == [f"{A}/{H16_fact}", f"{A+R}/{H16_fact}"]
        assert item["rational_interval_bob"] == [f"{B}/{H16_fact}", f"{B+R}/{H16_fact}"]
        if 2 * A < H16_fact < 2 * (A + R):
            straddle_count += 1

    for sigma, (A, B, R) in seen_sigmas.items():
        comp_sigma = tuple(6 - x for x in sigma)
        assert seen_sigmas[comp_sigma] == (A, B, R), f"Complement symmetry violation: {sigma} vs {comp_sigma}"

    assert straddle_count == 120, f"Expected all 120 H=16 intervals to contain 1/2, got {straddle_count}"
    print(
        f"  [PASS] All 120 S_5 exact rational intervals independently recomputed at H=16 "
        f"(intervals only; p2 remains open because all 120/120 intervals contain 1/2; "
        f"min conditional B/(A+B) = {data['min_bob_win_ratio']:.4f})."
    )


def main():
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        print("=== Verifying penney-permutations-rotation-conjecture package ===")
        verify_s4(base_dir)
        verify_s5(base_dir)
        print("All 144 exact DP triples verified! (S_4 p1 certified; S_5 H=16 intervals only, p2 open)")
        print("PASS")
        sys.exit(0)
    except Exception as e:
        print(f"VERIFICATION FAILURE: {e}")
        print("FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
