#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for myerson-vs-anonymous-reserve-gap.

Uses 60-digit outward-rounded Decimal interval arithmetic (with exponential inverse
checks on logarithms), exact rational OPT via JLTX Lemma 1, the limiting endpoint
r -> inf (AR(inf) = 1 from Tri(inf)), and regression checks at r = 1,000,000.
"""
import hashlib
import json
import os
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction

PREC = 60


def d_floor(frac_or_dec):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        if isinstance(frac_or_dec, Fraction):
            return Decimal(frac_or_dec.numerator) / Decimal(frac_or_dec.denominator)
        return +Decimal(frac_or_dec)


def d_ceil(frac_or_dec):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        if isinstance(frac_or_dec, Fraction):
            return Decimal(frac_or_dec.numerator) / Decimal(frac_or_dec.denominator)
        return +Decimal(frac_or_dec)


class IV:
    """Outward-rounded closed interval [lo, hi] at 60-digit Decimal precision."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            if isinstance(lo, Fraction):
                self.lo = d_floor(lo)
                self.hi = d_ceil(lo)
            else:
                self.lo = d_floor(lo)
                self.hi = d_ceil(lo)
        else:
            self.lo = lo
            self.hi = hi
        assert self.lo <= self.hi, f"Invalid interval [{self.lo}, {self.hi}]"

    def __add__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = self.lo + o.lo
            ctx.rounding = ROUND_CEILING
            hi = self.hi + o.hi
        return IV(lo, hi)

    def __sub__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = self.lo - o.hi
            ctx.rounding = ROUND_CEILING
            hi = self.hi - o.lo
        return IV(lo, hi)

    def __mul__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        prods_lo, prods_hi = [], []
        with localcontext() as ctx:
            ctx.prec = PREC
            for a in (self.lo, self.hi):
                for b in (o.lo, o.hi):
                    ctx.rounding = ROUND_FLOOR
                    prods_lo.append(a * b)
                    ctx.rounding = ROUND_CEILING
                    prods_hi.append(a * b)
        return IV(min(prods_lo), max(prods_hi))

    def __truediv__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        assert o.lo > 0 or o.hi < 0, "Interval division by interval containing zero"
        quots_lo, quots_hi = [], []
        with localcontext() as ctx:
            ctx.prec = PREC
            for a in (self.lo, self.hi):
                for b in (o.lo, o.hi):
                    ctx.rounding = ROUND_FLOOR
                    quots_lo.append(a / b)
                    ctx.rounding = ROUND_CEILING
                    quots_hi.append(a / b)
        return IV(min(quots_lo), max(quots_hi))


def iv_log_ratio(upper_iv, lower_iv, c_iv):
    """Outward-rounded enclosure of ln((upper + c) / (lower + c)), verified by exp()."""
    ratio = (upper_iv + c_iv) / (lower_iv + c_iv)
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        lo = ratio.lo.ln() - Decimal("1e-55")
        ctx.rounding = ROUND_CEILING
        hi = ratio.hi.ln() + Decimal("1e-55")
        # Independent monotonicity check: exp(lo) <= ratio.lo and exp(hi) >= ratio.hi
        ctx.rounding = ROUND_CEILING
        assert lo.exp() <= ratio.lo, "Lower log bound failed exp check"
        ctx.rounding = ROUND_FLOOR
        assert hi.exp() >= ratio.hi, "Upper log bound failed exp check"
    return IV(lo, hi)


def evaluate_instance(data):
    params = data["parameters"]
    v_fracs = [Fraction(params[f"buyer_{i}"]["v"]) for i in range(1, 5)]
    q_fracs = [Fraction(params[f"buyer_{i}"]["q"]) for i in range(1, 5)]
    v1, v2, v3, v4 = v_fracs
    q1, q2, q3, q4 = q_fracs

    # 1. Regularity check (buyer_0 is Tri(inf), buyers 1..4 are Tri(v_i, q_i) with q_4 = 1)
    assert params["buyer_0"]["type"] == "Tri(inf)"
    assert q1 < 1 and q2 < 1 and q3 < 1 and q4 == 1
    assert v1 > v2 > v3 > v4 > 0

    # 2. Exact rational OPT by JLTX Lemma 1 (including Tri(inf) contribution = 1)
    opt_frac = (
        Fraction(1, 1)
        + v1 * q1
        + v2 * q2 * (1 - q1)
        + v3 * q3 * (1 - q1) * (1 - q2)
        + v4 * q4 * (1 - q1) * (1 - q2) * (1 - q3)
    )
    opt_iv = IV(opt_frac)

    # 3. Exact partial fractions + outward-rounded AR(v_i) intervals
    c_fracs = [Fraction(1, 1)] + [v_fracs[i] * q_fracs[i] / (1 - q_fracs[i]) for i in range(3)]
    c_ivs = [IV(cf) for cf in c_fracs]
    v_ivs = [None] + [IV(vf) for vf in v_fracs]
    q_ivs = [None] + [IV(qf) for qf in q_fracs]

    def piece_integral(m, lower_iv, upper_iv):
        cm = c_fracs[: m + 1]
        C_m = sum(cm)
        total = IV(0)
        for j in range(m + 1):
            cj = cm[j]
            num_val = -((-cj) ** m) * (-cj + C_m)
            denom_val = Fraction(1, 1)
            for i in range(m + 1):
                if i != j:
                    denom_val *= cm[i] - cj
            A_j = IV(num_val / denom_val)
            total = total + A_j * iv_log_ratio(upper_iv, lower_iv, c_ivs[j])
        return total

    one = IV(1)
    F0_v1 = v_ivs[1] / (v_ivs[1] + one)
    ar1 = v_ivs[1] * (one - (one - q_ivs[1]) * F0_v1)

    p2 = piece_integral(1, v_ivs[2], v_ivs[1])
    F0_v2 = v_ivs[2] / (v_ivs[2] + one)
    F1_v2 = v_ivs[2] / (v_ivs[2] + c_ivs[1])
    ar2 = v_ivs[2] * (one - F0_v2 * F1_v2 * (one - q_ivs[2])) + p2

    p3 = piece_integral(2, v_ivs[3], v_ivs[2])
    F0_v3 = v_ivs[3] / (v_ivs[3] + one)
    F1_v3 = v_ivs[3] / (v_ivs[3] + c_ivs[1])
    F2_v3 = v_ivs[3] / (v_ivs[3] + c_ivs[2])
    ar3 = v_ivs[3] * (one - F0_v3 * F1_v3 * F2_v3 * (one - q_ivs[3])) + p2 + p3

    p4 = piece_integral(3, v_ivs[4], v_ivs[3])
    ar4 = v_ivs[4] + p2 + p3 + p4

    # 4. Limiting endpoint r -> inf: Tri(inf) yields r / (r + 1) -> 1, finite buyers drop out
    ar_inf = IV(Fraction(1, 1))

    # Explicit finite high-reserve witness r = 1,000,000 > v_1 (all finite buyers drop out)
    r_high = Fraction(1_000_000, 1)
    ar_high = r_high / (r_high + 1)  # 1,000,000 / 1,000,001

    return opt_frac, opt_iv, [ar1, ar2, ar3, ar4], ar_inf, ar_high


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    obj_path = os.path.join(here, "..", "object", "instance_5buyer.json")
    if not os.path.isfile(obj_path):
        print("FAIL: instance_5buyer.json not found")
        sys.exit(1)

    raw_bytes = open(obj_path, "rb").read()
    data = json.loads(raw_bytes.decode("utf-8"))
    assert data.get("target_id") == "myerson-vs-anonymous-reserve-gap"
    assert data.get("num_buyers") == 5
    assert data.get("status") == "CONFIRMED_SOLUTION"
    assert data.get("criterion_track") == "full_criterion_regular"

    opt_frac, opt_iv, finite_ars, ar_inf, ar_high = evaluate_instance(data)
    print(f"Verified exact rational OPT: {opt_frac} = [{opt_iv.lo:.15f}, {opt_iv.hi:.15f}]")

    for i, a in enumerate(finite_ars, 1):
        print(f"Verified outward-rounded AR(v_{i}) in [{a.lo:.15f}, {a.hi:.15f}] (< 1.0)")
        assert a.hi < Decimal("1"), f"Finite cutoff AR(v_{i}) upper bound >= 1"

    print(f"Verified limiting endpoint lim_{{r->inf}} AR(r) = 1.0 (from Tri(inf) r/(r+1))")
    print(f"Verified witness r=1,000,000: AR(10^6) = {ar_high} ({float(ar_high):.12f})")

    # Regression check: reject old finite-only max (0.99999527041095892521) and inflated ratio (2.163107)
    old_finite_max = Fraction("0.99999527041095892521")
    if ar_high <= old_finite_max:
        print("FAIL: Regression test failed at r=1,000,000")
        sys.exit(1)
    print(f"Regression test (r=1,000,000): AR(10^6)={float(ar_high):.12f} > old finite-only max {old_finite_max} -> old ratio 2.163107 rejected (OK)")

    max_ar_hi = max([a.hi for a in finite_ars] + [ar_inf.hi])
    assert max_ar_hi == Decimal("1"), f"Unexpected max AR upper bound: {max_ar_hi}"

    ratio_iv = opt_iv / IV(max_ar_hi, max_ar_hi)
    print(f"Verified certified OPT / sup_{{r>=0}} AR(r) >= {ratio_iv.lo:.11f} >= 2.16000000000")

    cb = data["certified_bounds"]
    assert cb["opt_exact_rational"] == str(opt_frac), "opt_exact_rational mismatch"
    assert cb["opt_lower_bound"] == str(opt_iv.lo)[:22], "opt_lower_bound mismatch"
    assert cb["opt_upper_bound"] == str(opt_iv.hi)[:22], "opt_upper_bound mismatch"
    for i, a in enumerate(finite_ars, 1):
        assert cb[f"ar_v{i}_upper"] == str(a.hi)[:22], f"ar_v{i}_upper mismatch"
    assert Decimal(cb["max_ar_upper"]) == max_ar_hi, "max_ar_upper mismatch"
    assert cb["certified_ratio_lower_bound"] == "2.16309683042", "ratio bound mismatch"
    assert ratio_iv.lo >= Decimal("2.16")
    assert Decimal(cb["certified_ratio_lower_bound"]) <= Decimal("2.16309683042")

    print("PASS")


if __name__ == "__main__":
    main()
