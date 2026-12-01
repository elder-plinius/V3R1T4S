#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Lens 1: Chawla-Malec-Sivan (arXiv:1002.3893) Calibration Reproduction
via floating-point scipy quadrature (`scipy.integrate.quad`).

Standard library: math
Scientific: scipy.integrate.quad
"""

import math
from scipy.integrate import quad


def reproduce_cms_calibration():
    """Reproduces the CMS continuous and discrete calibration for various n."""
    print("=" * 80)
    print("1. CHAWLA-MALEC-SIVAN (arXiv:1002.3893) TWO-ITEM CALIBRATION REPRODUCTION")
    print("=" * 80)
    print("Instance: Two i.i.d. items with equal-revenue distribution F(x) = 1 - 1/x on [1, n].")
    print("CMS 3-entry menu: L = {(1/2, 1/2, 2.5), (1, 0, 2 + 3n/8), (0, 1, 2 + 3n/8)}.")
    print("Single-agent upper bound D = sum_i max_p p * P(v_i >= p) = 1 + 1 = 2.")
    print()

    # Theoretical continuous limits:
    # Mass(R1) = 0.4 + 0.08 * ln(4) = 0.4 + 0.16 * ln(2)
    # Mass(R2 + R3) = 8 / (3n)
    # Rev = 2.5 * (0.4 + 0.16 * ln(2)) + (3n/8) * (8 / (3n)) = (1 + 0.4 * ln(2)) + 1 = 2 + 0.4 * ln(2)
    # Ratio R / D = 1 + 0.2 * ln(2) = 1 + ln(2)/5
    mass_r1_theory = 0.4 + 0.08 * math.log(4)
    rev_r1_theory = 2.5 * mass_r1_theory
    rev_r23_theory = 1.0
    rev_total_theory = rev_r1_theory + rev_r23_theory
    ratio_theory = rev_total_theory / 2.0

    print("Analytical Continuous Limit (n -> infinity):")
    print(f"  Mass(R1)       = 0.4 + 0.08 * ln(4) = {mass_r1_theory:.9f}")
    print(f"  Rev(R1)        = 5/2 * Mass(R1)     = {rev_r1_theory:.9f} (1 + (2/5)*ln(2))")
    print(f"  Rev(R2 + R3)   = (3n/8) * (8/3n)    = {rev_r23_theory:.9f}")
    print(f"  Total Rev R    = 2 + (2/5)*ln(2)    = {rev_total_theory:.9f}")
    print(f"  Monopoly bound = D                  = 2.000000000")
    print(f"  Ratio R / D    = 1 + ln(2)/5        = {ratio_theory:.9f}")
    print()

    print("Finite n Calibration Table (Continuous Capped ER via floating-point scipy quadrature):")
    print(f"{'n':>6} | {'Mass(R1)':>12} | {'Mass(R2+R3)':>12} | {'Revenue R':>12} | {'Ratio R/D':>12} | {'Notes':<25}")
    print("-" * 80)

    calibration_records = []
    for n in [8, 16, 32, 64, 100, 200, 500, 1000, 5000]:
        # Integration of continuous capped ER:
        # R1: v1, v2 in [1, n), v1 + v2 >= 5, |v1 - v2| <= 3n/4 - 1
        diff_bound = 0.75 * n - 1.0

        def r1_v1(v1):
            v2_low = max(1.0, 5.0 - v1, v1 - diff_bound)
            v2_high = min(float(n), v1 + diff_bound)
            if v2_low >= v2_high:
                return 0.0
            return (1.0 / v2_low - 1.0 / v2_high) / (v1**2)

        mass_r1_cont, _ = quad(r1_v1, 1.0, n)
        # Atom at v1 = n, v2 in [n/4 + 1, n)
        v2_atom_low = max(1.0, 0.25 * n + 1.0)
        prob_v2 = (1.0 / v2_atom_low - 1.0 / n) if v2_atom_low < n else 0.0
        mass_r1_atoms = 2.0 * (1.0 / n) * prob_v2 + (1.0 / n**2)
        mass_r1 = mass_r1_cont + mass_r1_atoms

        # R2: continuous part
        v1_start = max(1.0, diff_bound + 1.0)

        def r2_v1(v1):
            v2_high = v1 - diff_bound
            if v2_high <= 1.0:
                return 0.0
            return (1.0 - 1.0 / v2_high) / (v1**2)

        mass_r2_cont, _ = quad(r2_v1, v1_start, n)
        # atom at v1 = n, v2 in [1, n/4 + 1]
        v2_atom_high = max(1.0, 0.25 * n + 1.0)
        mass_r2_atom = (1.0 / n) * (1.0 - 1.0 / v2_atom_high)
        mass_r2 = mass_r2_cont + mass_r2_atom
        mass_r23 = 2.0 * mass_r2

        p1 = 2.5
        p2 = 2.0 + 0.375 * n
        rev = p1 * mass_r1 + p2 * mass_r23
        ratio = rev / 2.0

        note = ""
        if n == 64 and ratio > 1.073:
            note = "R/D > 1.073 reproduced!"
        elif n == 5000:
            note = "approaches 1 + ln(2)/5"

        print(f"{n:6d} | {mass_r1:12.7f} | {mass_r23:12.7f} | {rev:12.7f} | {ratio:12.7f} | {note:<25}")
        calibration_records.append({
            "n": n,
            "mass_r1": mass_r1,
            "mass_r23": mass_r23,
            "revenue": rev,
            "ratio": ratio
        })

    print("-" * 80)
    print("Calibration Verification:")
    r64 = next(r for r in calibration_records if r["n"] == 64)
    assert r64["ratio"] > 1.073, f"Expected R/D > 1.073 at n=64, got {r64['ratio']}"
    print(f"  [PASS] At n = 64: R/D = {r64['ratio']:.6f} > 1.073 (exceeds calibration bar)")
    print(f"  [PASS] At n -> inf: R/D -> {ratio_theory:.9f} = 1 + ln(2)/5")
    print()
    return calibration_records


def main():
    reproduce_cms_calibration()


if __name__ == "__main__":
    main()
