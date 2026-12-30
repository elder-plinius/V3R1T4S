#!/usr/bin/env python3
"""
verify_certificate.py — Standalone Pure-Stdlib Verifier for Continuous Guts with Weenie Rule (n=4, n=5).

Independently reconstructs all chamber polynomials over Q[a]/(3*a^{n-1}-1) directly from the
integral payoff definition, verifies C^1 boundary continuity across all inter-chamber faces,
verifies both one-sided second derivatives at (a,...,a), proves exact LDL^T positive definiteness
for EVERY chamber Hessian, verifies the exact 7-term C3 SOS identity, runs 0-unresolved rational
interval branch-and-bound + Taylor ball cover across all chambers of n=4 and n=5, and executes
negative regression tests (one-sided derivative distinction and missing-chamber rejection).
"""

import ast
import hashlib
import json
import math
import os
import sys
from fractions import Fraction


# ---------- Exact Multivariate Polynomial Algebra over Q[a]/(3*a^(n-1) - 1) ----------

def poly_reduce_a(poly_dict, n):
    """Reduce a sparse poly dict {(deg_a, e2, ..., en): Fraction} modulo 3*a^(n-1) = 1."""
    deg = n - 1
    out = {}
    for mon, coeff in poly_dict.items():
        if coeff == 0:
            continue
        da = mon[0]
        c = coeff
        while da >= deg:
            da -= deg
            c *= Fraction(1, 3)
        k = (da,) + mon[1:]
        nv = out.get(k, Fraction(0)) + c
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def poly_add(p, q, n):
    res = dict(p)
    for k, v in q.items():
        nv = res.get(k, Fraction(0)) + v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return poly_reduce_a(res, n)


def poly_sub(p, q, n):
    return poly_add(p, {k: -v for k, v in q.items()}, n)


def poly_mul(p, q, n):
    res = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            res[k] = res.get(k, Fraction(0)) + v1 * v2
    return poly_reduce_a(res, n)


def poly_pow(p, e, n):
    nv = len(next(iter(p))) if p else n
    zero_k = (0,) * nv
    res = {zero_k: Fraction(1)}
    for _ in range(e):
        res = poly_mul(res, p, n)
    return res


def poly_const(val, n):
    if val == 0:
        return {}
    return {(0,) * n: Fraction(val)}


def poly_var(idx, n):
    """idx=0 is a; idx=1..n-1 are t_2..t_n."""
    k = [0] * n
    k[idx] = 1
    return {tuple(k): Fraction(1)}


def poly_diff(p, var_idx, n):
    res = {}
    for k, v in p.items():
        e = k[var_idx]
        if e > 0:
            nk = list(k)
            nk[var_idx] -= 1
            res[tuple(nk)] = res.get(tuple(nk), Fraction(0)) + v * e
    return poly_reduce_a(res, n)


def poly_subs_var(p, var_idx, sub_poly, n):
    """Substitute var_idx = sub_poly."""
    res = {}
    for k, v in p.items():
        e = k[var_idx]
        nk = list(k)
        nk[var_idx] = 0
        term = {tuple(nk): v}
        if e > 0:
            term = poly_mul(term, poly_pow(sub_poly, e, n), n)
        res = poly_add(res, term, n)
    return res


def integrate_monomial_x(deg_x, lower_poly, upper_poly, n):
    """Exact definite integral of x^deg_x from lower_poly to upper_poly."""
    p1 = deg_x + 1
    diff_u = poly_pow(upper_poly, p1, n)
    diff_l = poly_pow(lower_poly, p1, n)
    diff = poly_sub(diff_u, diff_l, n)
    return {k: v * Fraction(1, p1) for k, v in diff.items()}


def reconstruct_alpha_exact(n, k):
    """Exact symbolic Weenie-rule payoff alpha(a, t_2..t_n) in chamber k over Q[a]/(3*a^(n-1)-1)."""
    a_p = poly_var(0, n)
    t_ps = [poly_var(i + 1, n) for i in range(n - 1)]
    one_p = poly_const(1, n)
    zero_p = {}

    def prod_max_coeff(m):
        res = poly_const(1, n)
        for j in range(m, n - 1):
            res = poly_mul(res, t_ps[j], n)
        return res

    def prod_min_coeff(m):
        res = poly_const(1, n)
        for j in range(m):
            res = poly_mul(res, t_ps[j], n)
        return res

    int_max = {}
    if k < n - 1:
        int_max = poly_add(int_max, poly_mul(prod_max_coeff(k), integrate_monomial_x(k, a_p, t_ps[k], n), n), n)
        for m in range(k, n - 2):
            int_max = poly_add(int_max, poly_mul(prod_max_coeff(m + 1), integrate_monomial_x(m + 1, t_ps[m], t_ps[m + 1], n), n), n)
        int_max = poly_add(int_max, poly_mul(prod_max_coeff(n - 1), integrate_monomial_x(n - 1, t_ps[n - 2], one_p, n), n), n)
    else:
        int_max = poly_add(int_max, poly_mul(prod_max_coeff(n - 1), integrate_monomial_x(n - 1, a_p, one_p, n), n), n)

    int_min = {}
    if k == 0:
        int_min = poly_add(int_min, poly_mul(prod_min_coeff(0), integrate_monomial_x(n - 1, zero_p, a_p, n), n), n)
    else:
        int_min = poly_add(int_min, poly_mul(prod_min_coeff(0), integrate_monomial_x(n - 1, zero_p, t_ps[0], n), n), n)
        for m in range(0, k - 1):
            int_min = poly_add(int_min, poly_mul(prod_min_coeff(m + 1), integrate_monomial_x(n - 2 - m, t_ps[m], t_ps[m + 1], n), n), n)
        int_min = poly_add(int_min, poly_mul(prod_min_coeff(k), integrate_monomial_x(n - 1 - k, t_ps[k - 1], a_p, n), n), n)

    base = poly_mul(poly_const(n - 1, n), a_p, n)
    base = poly_sub(base, poly_const(2, n), n)
    for tp in t_ps:
        base = poly_sub(base, tp, n)
    prod_all_t = poly_const(1, n)
    for tp in t_ps:
        prod_all_t = poly_mul(prod_all_t, tp, n)
    base = poly_add(base, poly_mul(poly_const(3, n), poly_mul(a_p, prod_all_t, n), n), n)

    term1 = poly_mul(poly_const(2 * n, n), int_max, n)
    term2 = poly_mul(poly_const(n, n), int_min, n)
    return poly_sub(poly_add(base, term1, n), term2, n)


def sparse_json_to_poly(sparse_dict, n):
    out = {}
    for tkey, a_map in sparse_dict.items():
        texps = tuple(int(x) for x in tkey.split(","))
        for da_s, (num, den) in a_map.items():
            mon = (int(da_s),) + texps
            out[mon] = out.get(mon, Fraction(0)) + Fraction(int(num), int(den))
    return poly_reduce_a(out, n)


# ---------- Exact Rational Interval Arithmetic & B&B ----------

class RationalInterval:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = Fraction(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, o):
        o = o if isinstance(o, RationalInterval) else RationalInterval(o)
        return RationalInterval(self.lo + o.lo, self.hi + o.hi)

    def __mul__(self, o):
        o = o if isinstance(o, RationalInterval) else RationalInterval(o)
        p = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return RationalInterval(min(p), max(p))

    def pwr(self, e):
        if e == 0:
            return RationalInterval(1)
        if e == 1:
            return RationalInterval(self.lo, self.hi)
        if e % 2 == 0:
            if self.lo >= 0:
                return RationalInterval(self.lo ** e, self.hi ** e)
            if self.hi <= 0:
                return RationalInterval(self.hi ** e, self.lo ** e)
            return RationalInterval(0, max(self.lo ** e, self.hi ** e))
        return RationalInterval(self.lo ** e, self.hi ** e)


def poly_to_eval_list(p_dict, n):
    by_t = {}
    for mon, c in p_dict.items():
        da, t_exp = mon[0], mon[1:]
        by_t.setdefault(t_exp, [Fraction(0)] * (n - 1))[da] += c
    return [(ac, texps) for texps, ac in by_t.items()]


def eval_p_interval(eval_list, t_ivs, a_int):
    lo_sum = Fraction(0)
    hi_sum = Fraction(0)
    for a_coeffs, texps in eval_list:
        ta_lo = Fraction(0)
        ta_hi = Fraction(0)
        for pwr, c in enumerate(a_coeffs):
            if c != 0:
                ap = a_int.pwr(pwr)
                p1, p2 = c * ap.lo, c * ap.hi
                ta_lo += p1 if p1 < p2 else p2
                ta_hi += p2 if p1 < p2 else p1
        term = RationalInterval(ta_lo, ta_hi)
        for ti, e in zip(t_ivs, texps):
            if e > 0:
                term = term * ti.pwr(e)
        lo_sum += term.lo
        hi_sum += term.hi
    return RationalInterval(lo_sum, hi_sum)


def centered_eval(p_list, grad_lists, box, a_int):
    mids = [(lo + hi) / 2 for lo, hi in box]
    mid_ivs = [RationalInterval(m, m) for m in mids]
    total = eval_p_interval(p_list, mid_ivs, a_int)
    box_ivs = [RationalInterval(lo, hi) for lo, hi in box]
    for i, gc in enumerate(grad_lists):
        g_iv = eval_p_interval(gc, box_ivs, a_int)
        dx = RationalInterval(box[i][0] - mids[i], box[i][1] - mids[i])
        total = total + g_iv * dx
    return total


def inside_ball(box, a_lo, a_hi, r0):
    return all(max(abs(lo - a_lo), abs(lo - a_hi), abs(hi - a_lo), abs(hi - a_hi)) <= r0 for lo, hi in box)


def eval_a_poly_interval(a_coeff_dict, a_int):
    """Exact RationalInterval enclosure of sum_d c_d * a^d over a in a_int."""
    tot = RationalInterval(0)
    for da, c in a_coeff_dict.items():
        if c != 0:
            tot = tot + RationalInterval(c) * a_int.pwr(da)
    return tot


def certify_local_ball(pk, n, k, a_lo, a_hi, r0):
    """Certify p_k(a + h) >= 0 on the entire cube ||h||_inf <= r0.

    Expands p_k(a + h) around t = a + h over Q[a]/(3a^(n-1)-1), splits off
    the nonnegative rank-one term (3/2)*a^(n-2)*(sum h_i)^2, and charges every
    monomial c(a)*h^e of degree m > 2 at most |c| r0^(m-2) sum_i (e_i / m) h_i^2.
    """
    a_p = poly_var(0, n)
    ph = pk
    for i in range(1, n):
        hi = poly_var(i, n)
        ph = poly_subs_var(ph, i, poly_add(a_p, hi, n), n)

    by_h = {}
    for mon, c in ph.items():
        da, hexp = mon[0], mon[1:]
        by_h.setdefault(hexp, {})[da] = by_h.get(hexp, {}).get(da, Fraction(0)) + c

    for hexp, adict in by_h.items():
        if sum(hexp) <= 1:
            assert all(v == 0 for v in adict.values()), f"Nonzero deg<=1 term in C{k}: {hexp}"

    for i in range(n - 1):
        for j in range(i, n - 1):
            hexp = [0] * (n - 1)
            hexp[i] += 1
            hexp[j] += 1
            adict = by_h.get(tuple(hexp), {})
            if i == j:
                expected = Fraction(n, 2) if i < k else Fraction(n)
                assert adict == {n - 2: expected}, f"Quadratic diag {i} mismatch in C{k}"
            else:
                assert adict == {n - 2: Fraction(3)}, f"Quadratic off-diag ({i},{j}) mismatch in C{k}"

    a_int = RationalInterval(a_lo, a_hi)
    diag_rem_lo = []
    for i in range(n - 1):
        rem_coeff = Fraction(n - 3, 2) if i < k else Fraction(2 * n - 3, 2)
        diag_rem_lo.append((RationalInterval(rem_coeff) * a_int.pwr(n - 2)).lo)

    costs = [Fraction(0)] * (n - 1)
    for hexp, adict in by_h.items():
        m = sum(hexp)
        if m > 2:
            c_iv = eval_a_poly_interval(adict, a_int)
            c_abs = max(abs(c_iv.lo), abs(c_iv.hi))
            rm = r0 ** (m - 2)
            for i, ei in enumerate(hexp):
                if ei > 0:
                    costs[i] += c_abs * rm * Fraction(ei, m)

    margins = [d - c for d, c in zip(diag_rem_lo, costs)]
    for i, mg in enumerate(margins):
        assert mg > 0, f"Local ball radius r0={r0} insufficient in n={n} C{k} var {i}: margin={float(mg):.6f}"
    return min(margins)


def verify_c0_bernstein_simplex(cert, n, a_lo, a_hi):
    """Independently compute all C(2n-1, n) Bernstein coefficients on C0 simplex."""
    p0 = reconstruct_alpha_exact(n, 0)
    a_p = poly_var(0, n)
    one_minus_a = poly_sub(poly_const(1, n), a_p, n)
    subs = [a_p]
    acc = {}
    for i in range(1, n):
        acc = poly_add(acc, poly_var(i, n), n)
        subs.append(poly_add(a_p, poly_mul(one_minus_a, acc, n), n))
    p_x = {}
    for mon, coeff in p0.items():
        term = {(mon[0],) + (0,) * (n - 1): coeff}
        for var_idx in range(1, n):
            e = mon[var_idx]
            if e > 0:
                term = poly_mul(term, poly_pow(subs[var_idx], e, n), n)
        p_x = poly_add(p_x, term, n)

    nn = n + 1
    d = n
    sum_all = {}
    for idx in range(1, nn):
        kv = [0] * nn
        kv[idx] = 1
        sum_all[tuple(kv)] = Fraction(1)
    hom = {}
    for mon, coeff in p_x.items():
        deg = sum(mon[1:])
        lifted = {(mon[0],) + mon[1:] + (0,): coeff}
        if d - deg > 0:
            lifted = poly_mul(lifted, poly_pow(sum_all, d - deg, nn), nn)
        for k_mon, v_c in lifted.items():
            hom[k_mon] = hom.get(k_mon, Fraction(0)) + v_c
    hom_red = {}
    for mon, coeff in hom.items():
        if coeff == 0:
            continue
        da, c_val = mon[0], coeff
        while da >= n - 1:
            da -= (n - 1)
            c_val *= Fraction(1, 3)
        k_mon = (da,) + mon[1:]
        hom_red[k_mon] = hom_red.get(k_mon, Fraction(0)) + c_val

    by_bary = {}
    for mon, v_c in hom_red.items():
        if v_c != 0:
            by_bary.setdefault(mon[1:], {})[mon[0]] = by_bary.get(mon[1:], {}).get(mon[0], Fraction(0)) + v_c

    def gen_multi(length, total):
        if length == 1:
            yield (total,)
            return
        for v in range(total + 1):
            for rest in gen_multi(length - 1, total - v):
                yield (v,) + rest

    a_int = RationalInterval(a_lo, a_hi)
    pos = zero = neg = 0
    min_pos_iv = None
    sym_vertex = (0,) * (n - 1) + (d,)
    sym_is_zero = False
    for bary in gen_multi(n, d):
        adict = by_bary.get(bary, {})
        mult = math.factorial(d)
        for e in bary:
            mult //= math.factorial(e)
        iv = RationalInterval(0)
        for da, c_val in adict.items():
            if c_val != 0:
                iv = iv + RationalInterval(Fraction(c_val, mult)) * a_int.pwr(da)
        if iv.lo == 0 and iv.hi == 0:
            zero += 1
            if bary == sym_vertex:
                sym_is_zero = True
        elif iv.lo > 0:
            pos += 1
            if min_pos_iv is None or iv.lo < min_pos_iv.lo:
                min_pos_iv = iv
        else:
            neg += 1

    assert neg == 0 and sym_is_zero, f"Unexpected C0 Bernstein signs for n={n}"
    total = pos + zero
    b_meta = cert["chamber_0_bernstein"]
    assert b_meta["degree"] == d
    assert b_meta["num_total_coefficients"] == total
    assert b_meta["num_positive_coefficients"] == pos
    assert b_meta["num_zero_coefficients"] == zero
    assert b_meta["min_overall_coefficient"] == 0.0
    assert b_meta["all_nonnegative"] is True
    mp_val = Fraction(str(b_meta["min_positive_coefficient"]))
    assert min_pos_iv.lo <= mp_val <= min_pos_iv.hi, f"min_positive_coefficient out of interval for n={n}"
    return pos, zero, total, min_pos_iv


def eval_poly_str_safe(expr, env):
    """Evaluate a polynomial string over Q using ast with strict operator allowlist."""
    node = ast.parse(expr, mode="eval").body

    def _ev(nd):
        if isinstance(nd, ast.Constant) and isinstance(nd.value, int):
            return Fraction(nd.value)
        if isinstance(nd, ast.Name):
            if nd.id not in env:
                raise AssertionError(f"Unknown symbol {nd.id} in poly_str")
            return env[nd.id]
        if isinstance(nd, ast.UnaryOp) and isinstance(nd.op, ast.USub):
            return -_ev(nd.operand)
        if isinstance(nd, ast.UnaryOp) and isinstance(nd.op, ast.UAdd):
            return _ev(nd.operand)
        if isinstance(nd, ast.BinOp):
            l, r = _ev(nd.left), _ev(nd.right)
            if isinstance(nd.op, ast.Add):
                return l + r
            if isinstance(nd.op, ast.Sub):
                return l - r
            if isinstance(nd.op, ast.Mult):
                return l * r
            if isinstance(nd.op, ast.Div):
                return l / r
            if isinstance(nd.op, ast.Pow):
                return l ** int(r)
        raise AssertionError(f"Disallowed AST node in poly_str: {type(nd).__name__}")

    return _ev(node)


def eval_poly_dict_at(poly_dict, vals):
    tot = Fraction(0)
    for mon, coeff in poly_dict.items():
        term = coeff
        for v, e in zip(vals, mon):
            if e:
                term *= v ** e
        tot += term
    return tot


def verify_ldlt_pd(M):
    """Exact rational LDL^T decomposition verifying M is strictly positive definite."""
    m = len(M)
    L = [[Fraction(0)] * m for _ in range(m)]
    D = [Fraction(0)] * m
    for j in range(m):
        s = M[j][j] - sum((L[j][k] ** 2) * D[k] for k in range(j))
        if s <= 0:
            return False, None
        D[j] = s
        L[j][j] = Fraction(1)
        for i in range(j + 1, m):
            L[i][j] = (M[i][j] - sum(L[i][k] * D[k] * L[j][k] for k in range(j))) / D[j]
    return True, D


def verify_chamber_suite(cert, n, a_lo, a_hi, r0_list, max_depths, require_all_chambers=True):
    chambers = cert.get("chambers") or {}
    if require_all_chambers:
        for k in range(n):
            if f"C{k}" not in chambers:
                raise AssertionError(f"Missing chamber C{k} for n={n}")

    a_p = poly_var(0, n)
    reconstructed = []
    for k in range(n):
        pk = reconstruct_alpha_exact(n, k)
        reconstructed.append(pk)
        stored = sparse_json_to_poly(chambers[f"C{k}"]["poly_sparse"], n)
        assert pk == stored, f"Chamber C{k} (n={n}) polynomial mismatch vs integral definition"
        pstr = chambers[f"C{k}"]["poly_str"]
        for pt_idx in range(1, 5):
            a_val = Fraction(pt_idx + 1, 3)
            t_vals = [Fraction(pt_idx + j + 2, 5) for j in range(n - 1)]
            env = {"a": a_val}
            for j, tv in enumerate(t_vals, 2):
                env[f"t{j}"] = tv
            assert eval_poly_str_safe(pstr, env) == eval_poly_dict_at(pk, [a_val] + t_vals), (
                f"Chamber C{k} (n={n}) poly_str mismatch vs poly_sparse"
            )

    # C^1 boundary matching across all inter-chamber faces t_{k+2} = a
    for k in range(n - 1):
        face_var = k + 1  # t_{k+2}
        diff_val = poly_sub(
            poly_subs_var(reconstructed[k], face_var, a_p, n),
            poly_subs_var(reconstructed[k + 1], face_var, a_p, n),
            n,
        )
        assert diff_val == {}, f"C^0 boundary discontinuity at C{k}/C{k+1} for n={n}"
        for d_idx in range(1, n):
            dk_l = poly_subs_var(poly_diff(reconstructed[k], d_idx, n), face_var, a_p, n)
            dk_r = poly_subs_var(poly_diff(reconstructed[k + 1], d_idx, n), face_var, a_p, n)
            assert dk_l == dk_r, f"C^1 gradient discontinuity at C{k}/C{k+1} var {d_idx} for n={n}"

    # Verify one-sided second derivatives at (a,...,a) along t_2 = a + h
    # Right side (h > 0): Chamber 0; Left side (h < 0): Chamber 1
    d2_right = poly_diff(poly_diff(reconstructed[0], 1, n), 1, n)
    d2_left = poly_diff(poly_diff(reconstructed[1], 1, n), 1, n)
    for v_idx in range(1, n):
        d2_right = poly_subs_var(d2_right, v_idx, a_p, n)
        d2_left = poly_subs_var(d2_left, v_idx, a_p, n)
    exp_right = {(n - 2,) + (0,) * (n - 1): Fraction(2 * n)}
    exp_left = {(n - 2,) + (0,) * (n - 1): Fraction(n)}
    assert d2_right == exp_right, f"Right 2nd deriv mismatch for n={n}: {d2_right}"
    assert d2_left == exp_left, f"Left 2nd deriv mismatch for n={n}: {d2_left}"

    # Verify exact LDL^T PD for EVERY chamber Hessian H_k at (a,...,a)
    for k in range(n):
        pk = reconstructed[k]
        H_num = [[None] * (n - 1) for _ in range(n - 1)]
        for i in range(n - 1):
            for j in range(n - 1):
                hij = poly_diff(poly_diff(pk, i + 1, n), j + 1, n)
                for v_idx in range(1, n):
                    hij = poly_subs_var(hij, v_idx, a_p, n)
                # Factor of a^(n-2): coefficient is hij[(n-2, 0...)]
                coeff_key = (n - 2,) + (0,) * (n - 1)
                c_ij = hij.get(coeff_key, Fraction(0))
                assert len(hij) <= 1, f"Unexpected degree in H_{k} ({i},{j}): {hij}"
                expected_diag = n if i < k else 2 * n
                if i == j:
                    assert c_ij == expected_diag, f"H_{k}[{i},{i}] = {c_ij}*a^{n-2}, expected {expected_diag}"
                else:
                    assert c_ij == 3, f"H_{k}[{i},{j}] = {c_ij}*a^{n-2}, expected 3"
                H_num[i][j] = c_ij
        ok_pd, _ = verify_ldlt_pd(H_num)
        assert ok_pd, f"Hessian H_{k} (n={n}) failed LDL^T positive definiteness!"

    # Verify exact local ball remainder bounds BEFORE branch-and-bound skips inside_ball boxes
    min_ball_margin = None
    for k in range(n):
        mg = certify_local_ball(reconstructed[k], n, k, a_lo, a_hi, r0_list[k])
        if min_ball_margin is None or mg < min_ball_margin:
            min_ball_margin = mg
        if "local_ball_remainder_bounds" in cert:
            lb_entry = cert["local_ball_remainder_bounds"][f"C{k}"]
            assert Fraction(lb_entry["radius"]) == r0_list[k], f"Ball radius mismatch in n={n} C{k}"
            assert Fraction(lb_entry["min_diagonal_margin_lower_bound"]) <= mg, f"Ball margin mismatch in n={n} C{k}"

    # Verify exact 0-unresolved rational centered-form B&B across ALL chambers
    a_int = RationalInterval(a_lo, a_hi)
    total_checked = total_pos = total_taylor = 0
    for k in range(n):
        pk = reconstructed[k]
        p_list = poly_to_eval_list(pk, n)
        g_lists = [poly_to_eval_list(poly_diff(pk, i + 1, n), n) for i in range(n - 1)]
        init_bounds = [(Fraction(0), a_hi)] * k + [(a_lo, Fraction(1))] * (n - 1 - k)
        queue = [(init_bounds, 0)]
        r0 = r0_list[k]
        max_d = max_depths[k]
        while queue:
            box, depth = queue.pop()
            if any(box[i][0] > box[i + 1][1] for i in range(n - 2)):
                continue
            total_checked += 1
            if inside_ball(box, a_lo, a_hi, r0):
                total_taylor += 1
                continue
            val = centered_eval(p_list, g_lists, box, a_int)
            if val.lo >= 0:
                total_pos += 1
                continue
            assert val.hi >= 0, f"NEGATIVE BOX in n={n} C{k}: {box}"
            if depth >= max_d:
                raise AssertionError(f"Unresolved box at depth {depth} in n={n} C{k}: {box}")
            widths = [hi - lo for lo, hi in box]
            idx = widths.index(max(widths))
            mid = (box[idx][0] + box[idx][1]) / 2
            b1 = list(box); b1[idx] = (box[idx][0], mid)
            b2 = list(box); b2[idx] = (mid, box[idx][1])
            queue.append((b1, depth + 1))
            queue.append((b2, depth + 1))

    return d2_left, d2_right, total_checked, total_pos, total_taylor, min_ball_margin


def verify_c3_sos_n4():
    """Verify 7-term C3 SOS identity T1..T7 == p3(a-d2, a-d3, a-d4) over Q[a]/(3a^3-1)."""
    n = 4
    a_p = poly_var(0, n)
    d2, d3, d4 = poly_var(1, n), poly_var(2, n), poly_var(3, n)
    two = poly_const(2, n)
    three = poly_const(3, n)

    T1 = poly_mul(poly_const(Fraction(1, 3), n), poly_mul(poly_pow(d2, 2, n), poly_add(poly_pow(poly_sub(d2, poly_mul(two, a_p, n), n), 2, n), poly_mul(two, poly_pow(a_p, 2, n), n), n), n), n)
    T2 = poly_mul(poly_mul(d2, d3, n), poly_add(poly_mul(poly_const(Fraction(2, 3), n), poly_pow(poly_sub(d3, poly_mul(poly_const(Fraction(3, 2), n), a_p, n), n), 2, n), n), poly_mul(poly_const(Fraction(3, 2), n), poly_pow(a_p, 2, n), n), n), n)
    T3 = poly_mul(poly_mul(poly_mul(a_p, d2, n), d4, n), poly_sub(poly_mul(three, a_p, n), poly_mul(two, d4, n), n), n)
    T4 = poly_mul(poly_mul(poly_mul(three, a_p, n), d3, n), poly_mul(d4, poly_sub(a_p, d2, n), n), n)
    T5 = poly_mul(poly_mul(two, poly_mul(d2, d3, n), n), poly_pow(d4, 2, n), n)
    T6 = poly_mul(poly_mul(poly_const(Fraction(2, 3), n), a_p, n), poly_mul(poly_pow(d3, 2, n), poly_sub(poly_mul(three, a_p, n), d3, n), n), n)
    T7 = poly_mul(poly_mul(two, a_p, n), poly_mul(poly_pow(d4, 2, n), poly_sub(a_p, d3, n), n), n)

    sos_sum = T1
    for t in (T2, T3, T4, T5, T6, T7):
        sos_sum = poly_add(sos_sum, t, n)

    p3 = reconstruct_alpha_exact(4, 3)
    p3_delta = p3
    # Substitute t2=a-d2, t3=a-d3, t4=a-d4 safely via temporary shift or sequential reverse substitution
    # Note: poly_subs_var substitutes one variable at a time; since d_i uses variable slot i-1, substituting in order works!
    for idx, dvar in ((1, d2), (2, d3), (3, d4)):
        p3_delta = poly_subs_var(p3_delta, idx, poly_sub(a_p, dvar, n), n)
    assert sos_sum == p3_delta, "C3 7-term SOS identity mismatch!"


def verify():
    here = os.path.dirname(os.path.abspath(__file__))
    obj_dir = os.path.join(os.path.dirname(here), "object")

    with open(os.path.join(obj_dir, "certificates_n4.json"), "r", encoding="utf-8") as f:
        cert_n4 = json.load(f)
    with open(os.path.join(obj_dir, "certificates_n5.json"), "r", encoding="utf-8") as f:
        cert_n5 = json.load(f)
    with open(os.path.join(obj_dir, "sos_certificates.json"), "r", encoding="utf-8") as f:
        sos_cert = json.load(f)

    assert cert_n4["n"] == 4 and cert_n4["global_nonnegativity_certified"] is True
    assert cert_n5["n"] == 5 and cert_n5["global_nonnegativity_certified"] is True
    assert cert_n4["one_sided_second_derivatives_t2_at_a"]["left_h_lt_0"] == "4*a^2"
    assert cert_n4["one_sided_second_derivatives_t2_at_a"]["right_h_gt_0"] == "8*a^2"
    assert cert_n5["one_sided_second_derivatives_t2_at_a"]["left_h_lt_0"] == "5*a^3"
    assert cert_n5["one_sided_second_derivatives_t2_at_a"]["right_h_gt_0"] == "10*a^3"

    verify_c3_sos_n4()
    print("[PASS] C3 exact 7-term SOS identity verified algebraically over Q[a]/(3a^3-1)")

    a4_lo, a4_hi = Fraction(693361, 1000000), Fraction(693362, 1000000)
    assert 3 * a4_lo ** 3 < 1 < 3 * a4_hi ** 3
    d2l_4, d2r_4, c4_chk, c4_pos, c4_tay, mg4 = verify_chamber_suite(
        cert_n4, 4, a4_lo, a4_hi,
        [Fraction(1, 50)] * 4, [24] * 4,
    )
    pos4, zero4, tot4, _ = verify_c0_bernstein_simplex(cert_n4, 4, a4_lo, a4_hi)
    print(f"[PASS] n=4 (p1): 4 chambers + C^1 faces + all-chamber LDL^T + Taylor ball remainder (min margin={float(mg4):.6f}) + B&B (boxes={c4_chk}, pos={c4_pos}, taylor={c4_tay}, unresolved=0)")
    print(f"[PASS] n=4 C0 simplex Bernstein: {pos4} positive + {zero4} zero = {tot4} total (overall min = 0.0)")
    print(f"[PASS] n=4 one-sided d2/dt2^2 at (a,a,a): left={d2l_4[(2,0,0,0)]}*a^2 (h<0), right={d2r_4[(2,0,0,0)]}*a^2 (h>0)")

    a5_lo, a5_hi = Fraction(759835, 1000000), Fraction(759836, 1000000)
    assert 3 * a5_lo ** 4 < 1 < 3 * a5_hi ** 4
    d2l_5, d2r_5, c5_chk, c5_pos, c5_tay, mg5 = verify_chamber_suite(
        cert_n5, 5, a5_lo, a5_hi,
        [Fraction(1, 45), Fraction(1, 70), Fraction(1, 75), Fraction(1, 75), Fraction(1, 75)],
        [24, 30, 30, 32, 32],
    )
    pos5, zero5, tot5, _ = verify_c0_bernstein_simplex(cert_n5, 5, a5_lo, a5_hi)
    print(f"[PASS] n=5 (p2): 5 chambers + C^1 faces + all-chamber LDL^T + Taylor ball remainder (min margin={float(mg5):.6f}) + B&B (boxes={c5_chk}, pos={c5_pos}, taylor={c5_tay}, unresolved=0)")
    print(f"[PASS] n=5 C0 simplex Bernstein: {pos5} positive + {zero5} zero = {tot5} total (overall min = 0.0)")
    print(f"[PASS] n=5 one-sided d2/dt2^2 at (a,a,a,a): left={d2l_5[(3,0,0,0,0)]}*a^3 (h<0), right={d2r_5[(3,0,0,0,0)]}*a^3 (h>0)")

    assert sos_cert["n4"]["hessian_lambda_min_lower_bound_all_chambers"] == "121/256"
    assert sos_cert["n5"]["hessian_lambda_min_lower_bound_all_chambers"] == "27/32"

    # Regression test 1: distinct one-sided second derivatives (4a^2 != 8a^2)
    assert d2l_4[(2, 0, 0, 0)] == 4 and d2r_4[(2, 0, 0, 0)] == 8 and d2l_4 != d2r_4

    # Regression test 2: missing chamber must fail verification
    bad_n4 = dict(cert_n4)
    bad_n4["chambers"] = {k: v for k, v in cert_n4["chambers"].items() if k != "C2"}
    missing_rejected = False
    try:
        verify_chamber_suite(bad_n4, 4, a4_lo, a4_hi, [Fraction(1, 50)] * 4, [24] * 4)
    except AssertionError:
        missing_rejected = True
    assert missing_rejected, "Missing chamber C2 was not rejected!"

    # Regression test 3: oversized ball radius must fail remainder bound
    oversized_4_rejected = False
    try:
        certify_local_ball(reconstruct_alpha_exact(4, 3), 4, 3, a4_lo, a4_hi, Fraction(1, 5))
    except AssertionError:
        oversized_4_rejected = True
    assert oversized_4_rejected, "Oversized n=4 C3 radius 1/5 was not rejected!"

    oversized_5_rejected = False
    try:
        certify_local_ball(reconstruct_alpha_exact(5, 0), 5, 0, a5_lo, a5_hi, Fraction(1, 5))
    except AssertionError:
        oversized_5_rejected = True
    assert oversized_5_rejected, "Oversized n=5 C0 radius 1/5 was not rejected!"

    print("[PASS] Regression tests: recovered (4a^2, 8a^2), rejected missing C2, rejected oversized radii (1/5)")
    print("PASS")
    return True


if __name__ == "__main__":
    try:
        sys.exit(0 if verify() else 1)
    except Exception as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
