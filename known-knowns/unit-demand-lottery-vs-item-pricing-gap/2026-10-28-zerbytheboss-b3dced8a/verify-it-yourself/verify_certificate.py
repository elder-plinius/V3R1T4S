#!/usr/bin/env python3
"""Standalone closed-form verifier for unit-demand-lottery-vs-item-pricing-gap.

Uses 100% Python standard library (decimal.Decimal at 60-digit precision and
fractions.Fraction) to evaluate the exact closed-form piecewise antiderivatives
of the 3-entry menu under conservative lowest-price tie-breaking:
  1. Reproduces the Chawla-Malec-Sivan (arXiv:1002.3893) calibration at n=64.
  2. Verifies the menu and exact closed-form revenue R = 2.2781399836552,
     upper bound D = 2.0, ratio R/D = 1.1390699918276, and surplus
     4.40555716e-4 above 1 + ln(2)/5 at n = 50000, S = 23/5, alpha = 3/8.
"""

from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
import json
import os
import sys

getcontext().prec = 60


def exact_menu_revenue(n: int, p1: Decimal, p2: Decimal) -> tuple[Decimal, Decimal, Decimal]:
    """Compute exact closed-form revenue for 2 i.i.d. capped equal-revenue items on [1, n].

    Menu:
      Entry 1: (1/2, 1/2) at price p1 = S / 2
      Entry 2: (1, 0)     at price p2
      Entry 3: (0, 1)     at price p2
      Outside: (0, 0)     at price 0
    Under conservative lowest-price tie-breaking (0 < p1 < p2):
      - Outside beats Entry 1 iff v1 + v2 < S (since 0 < p1).
      - Entry 1 beats Entries 2, 3 iff |v1 - v2| <= 2 * (p2 - p1) (since p1 < p2).
    """
    n_dec = Decimal(n)
    S = Decimal(2) * p1
    D_diff = Decimal(2) * (p2 - p1)

    if not (Decimal(1) < S - Decimal(1) < n_dec - D_diff < D_diff + Decimal(1) < n_dec):
        raise ValueError("Parameters outside expected piecewise breakpoint ordering")

    def F_A(v: Decimal) -> Decimal:
        return -Decimal(1) / (S * v) + (Decimal(1) / (S * S)) * (v / (S - v)).ln()

    def F_B(v: Decimal) -> Decimal:
        return -Decimal(1) / (D_diff * v) + (Decimal(1) / (D_diff * D_diff)) * ((v + D_diff) / v).ln()

    def F_C(v: Decimal) -> Decimal:
        return Decimal(1) / (D_diff * v) + (Decimal(1) / (D_diff * D_diff)) * ((v - D_diff) / v).ln()

    s_m1 = S - Decimal(1)
    n_md = n_dec - D_diff
    d_p1 = D_diff + Decimal(1)

    # Region 1 (lottery): continuous density on [1, n)^2
    i1 = (F_A(s_m1) - F_A(Decimal(1))) - (F_B(s_m1) - F_B(Decimal(1)))
    i2a = (Decimal(1) / s_m1 - Decimal(1) / n_md) - (F_B(n_md) - F_B(s_m1))
    i2b = (Decimal(1) - Decimal(1) / n_dec) * (Decimal(1) / n_md - Decimal(1) / d_p1)
    i3 = (F_C(n_dec) - F_C(d_p1)) - (Decimal(1) / n_dec) * (Decimal(1) / d_p1 - Decimal(1) / n_dec)
    mass_r1_cont = i1 + i2a + i2b + i3
    mass_r1_atoms = (
        Decimal(2) * (Decimal(1) / n_dec) * (Decimal(1) / n_md - Decimal(1) / n_dec)
        + Decimal(1) / (n_dec * n_dec)
    )
    mass_r1 = mass_r1_cont + mass_r1_atoms

    # Regions 2 & 3 (single item): symmetric
    i_r2 = (Decimal(1) / d_p1 - Decimal(1) / n_dec) - (F_C(n_dec) - F_C(d_p1))
    mass_r2_atom = (Decimal(1) / n_dec) * (Decimal(1) - Decimal(1) / n_md)
    mass_r23 = Decimal(2) * (i_r2 + mass_r2_atom)

    rev = p1 * mass_r1 + p2 * mass_r23
    return rev, mass_r1, mass_r23


def run_cms_calibration() -> None:
    rev, _, _ = exact_menu_revenue(64, Decimal("2.5"), Decimal("26"))
    ratio = rev / Decimal(2)
    assert ratio > Decimal("1.073"), f"CMS calibration failed: {ratio} <= 1.073"
    print(f"Calibration (CMS n=64): R = {float(rev):.6f}, R/D = {float(ratio):.6f} > 1.073 -> PASS")


def verify_solution(inst_path: str) -> None:
    with open(inst_path, "r", encoding="utf-8") as f:
        inst = json.load(f)

    menu = inst["menu"]
    assert len(menu) == 3, f"Expected 3 menu entries, got {len(menu)}"
    for entry in menu:
        alloc = [Fraction(x) for x in entry["allocation"]]
        assert all(x >= 0 for x in alloc), "Negative allocation"
        assert sum(alloc) <= 1, "Allocation sum > 1"
        assert Fraction(entry["price"]) > 0, "Price <= 0"

    assert inst["distribution"]["support_min"] == 1, "support_min != 1"
    n = inst["distribution"]["support_max"]
    assert n == 50000, f"Expected n=50000, got {n}"
    assert inst["distribution"]["monopoly_revenue_per_item"] == 1.0, "monopoly revenue != 1.0"
    assert inst["distribution"]["upper_bound_D"] == 2.0, "D != 2.0"

    p1_frac = Fraction(menu[0]["price"])
    p2_frac = Fraction(menu[1]["price"])
    p3_frac = Fraction(menu[2]["price"])
    assert p1_frac == Fraction(23, 10), f"Expected p1=23/10, got {p1_frac}"
    assert p2_frac == Fraction(18750, 1) and p3_frac == Fraction(18750, 1), "Expected p2=p3=18750"

    p1 = Decimal(p1_frac.numerator) / Decimal(p1_frac.denominator)
    p2 = Decimal(p2_frac.numerator) / Decimal(p2_frac.denominator)
    rev, _, _ = exact_menu_revenue(n, p1, p2)
    D = Decimal("2.0")
    ratio = rev / D
    cms_bar = Decimal(1) + Decimal(2).ln() / Decimal(5)
    surplus = ratio - cms_bar

    fin = inst["finite_instance_certified"]
    assert fin["n"] == 50000, "finite_instance_certified.n != 50000"
    assert fin["item_bound_D"] == 2.0, "item_bound_D != 2.0"
    assert abs(Decimal(str(fin["lottery_revenue_R"])) - rev) < Decimal("1e-12"), (
        f"lottery_revenue_R mismatch: {fin['lottery_revenue_R']} vs {rev}"
    )
    assert abs(Decimal(str(fin["ratio_R_over_D"])) - ratio) < Decimal("1e-12"), (
        f"ratio_R_over_D mismatch: {fin['ratio_R_over_D']} vs {ratio}"
    )
    assert abs(Decimal(str(fin["surplus"])) - surplus) < Decimal("1e-10"), (
        f"surplus mismatch: {fin['surplus']} vs {surplus}"
    )
    assert abs(Decimal(str(inst["theoretical_limit"]["CMS_value"])) - cms_bar) < Decimal("1e-12"), "CMS_value corrupted"
    assert inst["theoretical_limit"]["limiting_revenue"] == 2.278463879448275, "limiting_revenue corrupted"
    assert inst["theoretical_limit"]["limiting_ratio"] == 1.1392319397241375, "limiting_ratio corrupted"
    assert abs(Decimal(str(fin["CMS_bar"])) - cms_bar) < Decimal("1e-12"), "CMS_bar corrupted"
    assert surplus >= Decimal("0.0001"), f"Surplus {surplus} < 1e-4"

    print(
        f"Solution Instance (n=50000, S=4.6): R = {rev:.13f}, D = {D:.1f}, "
        f"R/D = {ratio:.13f} > 1+ln(2)/5 by +{surplus:.8e} -> PASS"
    )


def main() -> int:
    pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    inst_path = os.path.join(pkg_root, "object", "instance.json")
    print("Running verification for unit-demand-lottery-vs-item-pricing-gap...")
    run_cms_calibration()
    verify_solution(inst_path)
    print("SUCCESS: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
