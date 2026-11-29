#!/usr/bin/env python3
"""Independent Exact Support Enumerator from Raw Payoff Table (payoff_table_64.json).

Reads ONLY object/payoff_table_64.json (never reading offsets_a or using the
product / derangement structure). Constructs the multilinear extension V^i(x)
and difference polynomials Delta^i(x_{-i}) directly from the 16 pure-profile
payoffs in exact rational arithmetic (fractions.Fraction), then solves every
support pattern in {0, 1, M}^4 (all 3^4 = 81 supports) by general exact
multivariate polynomial elimination (Sylvester resultants, square-free
reduction, Rational Root Theorem, and Sturm root-counting verification),
checks strict pure best-response inequalities and Jacobian regularity, and
cross-checks the resulting set against object/certified_37_equilibria.json.
"""

from __future__ import annotations

import itertools
import json
import math
import os
import sys
from fractions import Fraction


def build_multilinear_deltas(payoffs: list[dict]) -> dict[int, dict[tuple[int, ...], Fraction]]:
    """Construct Delta^i(x_{-i}) = V^i(1, x_{-i}) - V^i(0, x_{-i}) from raw payoff rows.

    Represented as {player_idx_0_to_3: {monomial_exponent_tuple_len_4: Fraction}}.
    """
    table: dict[tuple[int, ...], list[Fraction]] = {}
    for row in payoffs:
        prof = tuple(int(v) for v in row["profile"])
        table[prof] = [Fraction(row[f"U{p}"]) for p in range(1, 5)]

    deltas: dict[int, dict[tuple[int, ...], Fraction]] = {}
    for p in range(4):
        poly: dict[tuple[int, ...], Fraction] = {}
        other_players = [j for j in range(4) if j != p]
        for s_other in itertools.product((0, 1), repeat=3):
            p1 = [0, 0, 0, 0]
            p0 = [0, 0, 0, 0]
            p1[p] = 1
            p0[p] = 0
            for idx_j, val in zip(other_players, s_other):
                p1[idx_j] = val
                p0[idx_j] = val
            coeff_s = table[tuple(p1)][p] - table[tuple(p0)][p]
            if coeff_s == 0:
                continue
            # Contribution: coeff_s * prod_{j in other} (x_j if s_j==1 else (1 - x_j))
            term_poly: dict[tuple[int, ...], Fraction] = {(0, 0, 0, 0): coeff_s}
            for idx_j, val in zip(other_players, s_other):
                next_poly: dict[tuple[int, ...], Fraction] = {}
                for mon, c in term_poly.items():
                    if val == 1:
                        m1 = list(mon)
                        m1[idx_j] += 1
                        tm1 = tuple(m1)
                        next_poly[tm1] = next_poly.get(tm1, Fraction(0)) + c
                    else:
                        next_poly[mon] = next_poly.get(mon, Fraction(0)) + c
                        m1 = list(mon)
                        m1[idx_j] += 1
                        tm1 = tuple(m1)
                        next_poly[tm1] = next_poly.get(tm1, Fraction(0)) - c
                term_poly = {m: v for m, v in next_poly.items() if v != 0}
            for mon, c in term_poly.items():
                val_new = poly.get(mon, Fraction(0)) + c
                if val_new == 0:
                    poly.pop(mon, None)
                else:
                    poly[mon] = val_new
        deltas[p] = poly
    return deltas


def mpoly_eval(poly: dict[tuple[int, ...], Fraction], vals: dict[int, Fraction]) -> Fraction:
    total = Fraction(0)
    for mon, coeff in poly.items():
        term = coeff
        for i, exp in enumerate(mon):
            if exp:
                term *= vals[i] ** exp
        total += term
    return total


def mpoly_partial(poly: dict[tuple[int, ...], Fraction], var: int) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = {}
    for mon, coeff in poly.items():
        if mon[var] > 0:
            new_mon = list(mon)
            new_mon[var] -= 1
            tmon = tuple(new_mon)
            out[tmon] = out.get(tmon, Fraction(0)) + coeff * mon[var]
    return {m: c for m, c in out.items() if c != 0}


def mpoly_subst(poly: dict[tuple[int, ...], Fraction], fixed: dict[int, Fraction]) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = {}
    for mon, coeff in poly.items():
        c = coeff
        rem = list(mon)
        for v, val in fixed.items():
            if rem[v]:
                c *= val ** rem[v]
                rem[v] = 0
        if c != 0:
            trem = tuple(rem)
            nc = out.get(trem, Fraction(0)) + c
            if nc == 0:
                out.pop(trem, None)
            else:
                out[trem] = nc
    return out


def mpoly_add(a: dict[tuple[int, ...], Fraction], b: dict[tuple[int, ...], Fraction], sign: int = 1) -> dict[tuple[int, ...], Fraction]:
    out = dict(a)
    for m, c in b.items():
        nc = out.get(m, Fraction(0)) + sign * c
        if nc == 0:
            out.pop(m, None)
        else:
            out[m] = nc
    return out


def mpoly_mul(a: dict[tuple[int, ...], Fraction], b: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2], m1[3] + m2[3])
            nc = out.get(m, Fraction(0)) + c1 * c2
            if nc == 0:
                out.pop(m, None)
            else:
                out[m] = nc
    return out


def split_by_var(poly: dict[tuple[int, ...], Fraction], var: int) -> list[dict[tuple[int, ...], Fraction]]:
    """Express multivariate poly as sum_d coeffs[d] * x_var^d."""
    if not poly:
        return []
    max_d = max(m[var] for m in poly)
    coeffs = [{} for _ in range(max_d + 1)]
    for m, c in poly.items():
        d = m[var]
        m0 = list(m)
        m0[var] = 0
        coeffs[d][tuple(m0)] = coeffs[d].get(tuple(m0), Fraction(0)) + c
    return [{m: c for m, c in dmap.items() if c != 0} for dmap in coeffs]


def mpoly_det(mat: list[list[dict[tuple[int, ...], Fraction]]]) -> dict[tuple[int, ...], Fraction]:
    """Exact Bareiss-free cofactor determinant of small polynomial matrix."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mpoly_add(mpoly_mul(mat[0][0], mat[1][1]), mpoly_mul(mat[0][1], mat[1][0]), sign=-1)
    total: dict[tuple[int, ...], Fraction] = {}
    for col in range(n):
        if not mat[0][col]:
            continue
        sub = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        term = mpoly_mul(mat[0][col], mpoly_det(sub))
        total = mpoly_add(total, term, sign=(1 if col % 2 == 0 else -1))
    return total


def sylvester_resultant(p: dict[tuple[int, ...], Fraction], q: dict[tuple[int, ...], Fraction], var: int) -> dict[tuple[int, ...], Fraction]:
    """Compute exact Sylvester resultant Res_var(p, q) in the remaining variables."""
    cp = split_by_var(p, var)
    cq = split_by_var(q, var)
    if not cp or not cq:
        return {}
    deg_p = len(cp) - 1
    deg_q = len(cq) - 1
    if deg_p == 0 and deg_q == 0:
        return {(0, 0, 0, 0): Fraction(1)}
    if deg_p == 0:
        out = {(0, 0, 0, 0): Fraction(1)}
        for _ in range(deg_q):
            out = mpoly_mul(out, cp[0])
        return out
    if deg_q == 0:
        out = {(0, 0, 0, 0): Fraction(1)}
        for _ in range(deg_p):
            out = mpoly_mul(out, cq[0])
        return out
    size = deg_p + deg_q
    mat: list[list[dict[tuple[int, ...], Fraction]]] = [[{} for _ in range(size)] for _ in range(size)]
    for r in range(deg_q):
        for j in range(deg_p + 1):
            mat[r][r + j] = cp[deg_p - j]
    for r in range(deg_p):
        for j in range(deg_q + 1):
            mat[deg_q + r][r + j] = cq[deg_q - j]
    return mpoly_det(mat)


def to_univar(poly: dict[tuple[int, ...], Fraction], var: int) -> list[Fraction]:
    """Return [c0, c1, ..., cd] for univariate polynomial in `var`."""
    if not poly:
        return []
    deg = max(m[var] for m in poly)
    out = [Fraction(0)] * (deg + 1)
    for m, c in poly.items():
        for j, exp in enumerate(m):
            if j != var and exp != 0:
                raise ValueError("Polynomial is not univariate")
        out[m[var]] += c
    while out and out[-1] == 0:
        out.pop()
    return out


def upoly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def upoly_deriv(p: list[Fraction]) -> list[Fraction]:
    return [c * i for i, c in enumerate(p) if i >= 1]


def upoly_rem(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = list(a)
    while len(a) >= len(b) and a:
        factor = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i in range(len(b)):
            a[shift + i] -= factor * b[i]
        while a and a[-1] == 0:
            a.pop()
    return a


def upoly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    while b:
        a, b = b, upoly_rem(a, b)
    if not a:
        return []
    lead = a[-1]
    return [c / lead for c in a]


def sturm_count_open_01(p: list[Fraction]) -> int:
    """Count distinct real roots of square-free polynomial p in (0, 1)."""
    if len(p) <= 1:
        return 0
    g = upoly_gcd(p, upoly_deriv(p))
    # Divide out gcd if degree > 0
    if len(g) > 1:
        # Exact polynomial division
        q = [Fraction(0)] * (len(p) - len(g) + 1)
        rem = list(p)
        while len(rem) >= len(g) and rem:
            fac = rem[-1] / g[-1]
            sh = len(rem) - len(g)
            q[sh] = fac
            for i in range(len(g)):
                rem[sh + i] -= fac * g[i]
            while rem and rem[-1] == 0:
                rem.pop()
        p = q
    seq = [p, upoly_deriv(p)]
    while len(seq[-1]) > 1:
        r = upoly_rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])

    def sign_changes(val: Fraction) -> int:
        signs = []
        for s in seq:
            v = upoly_eval(s, val)
            if v != 0:
                signs.append(1 if v > 0 else -1)
        return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])

    # Endpoints 0 and 1 must not be roots for open (0, 1), adjust if needed
    # Here any root at 0 or 1 is outside (0, 1) and can be factored out first:
    while p and p[0] == 0:
        p = p[1:]
    while p and upoly_eval(p, Fraction(1)) == 0:
        # Divide by (x - 1)
        q = [Fraction(0)] * (len(p) - 1)
        carry = Fraction(0)
        for i in range(len(p) - 1, 0, -1):
            carry = p[i] + carry
            q[i - 1] = carry
        p = q
    if len(p) <= 1:
        return 0
    seq = [p, upoly_deriv(p)]
    while len(seq[-1]) > 1:
        r = upoly_rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])
    return sign_changes(Fraction(0)) - sign_changes(Fraction(1))


def rational_roots_open_01(p: list[Fraction]) -> list[Fraction]:
    """Find all rational roots of p in (0, 1) and verify via Sturm count no irrational roots exist."""
    if not p:
        return []
    # Clear denominators
    lcm_den = 1
    for c in p:
        lcm_den = math.lcm(lcm_den, c.denominator)
    ints = [int(c * lcm_den) for c in p]
    g = 0
    for c in ints:
        g = math.gcd(g, abs(c))
    ints = [c // g for c in ints]
    while ints and ints[0] == 0:
        ints = ints[1:]
    if len(ints) <= 1:
        return []
    a0 = abs(ints[0])
    an = abs(ints[-1])
    divs_a0 = [d for d in range(1, a0 + 1) if a0 % d == 0]
    divs_an = [d for d in range(1, an + 1) if an % d == 0]
    cands = {Fraction(num, den) for num in divs_a0 for den in divs_an if 0 < Fraction(num, den) < 1}
    roots = sorted(r for r in cands if upoly_eval(p, r) == 0)
    total_real = sturm_count_open_01(p)
    if total_real != len(roots):
        raise RuntimeError(f"Non-rational real root detected in (0, 1): sturm={total_real}, rational={roots}")
    return roots


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    n = len(mat)
    if n == 0:
        return Fraction(1)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        return (
            mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
            - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
            + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
        )
    total = Fraction(0)
    for col in range(n):
        sub = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        term = mat[0][col] * det_frac(sub)
        total += term if col % 2 == 0 else -term
    return total


def _poly_vars(poly: dict[tuple[int, ...], Fraction]) -> list[int]:
    return [v for v in range(4) if any(m[v] > 0 for m in poly)]


def _lm(poly: dict[tuple[int, ...], Fraction]) -> tuple[int, ...]:
    """Leading monomial under pure lexicographic order x0 > x1 > x2 > x3."""
    return max(poly.keys())


def _monic(poly: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
    if not poly:
        return {}
    l = _lm(poly)
    lc = poly[l]
    return {m: c / lc for m, c in poly.items()}


def _div_mon(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...] | None:
    if any(a[i] < b[i] for i in range(4)):
        return None
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def _mul_term(poly: dict[tuple[int, ...], Fraction], mon: tuple[int, ...], coeff: Fraction) -> dict[tuple[int, ...], Fraction]:
    return {(k[0] + mon[0], k[1] + mon[1], k[2] + mon[2], k[3] + mon[3]): v * coeff for k, v in poly.items()}


def _reduce_poly(f: dict[tuple[int, ...], Fraction], basis: list[dict[tuple[int, ...], Fraction]]) -> dict[tuple[int, ...], Fraction]:
    rem: dict[tuple[int, ...], Fraction] = {}
    p = dict(f)
    while p:
        l = _lm(p)
        reduced = False
        for g in basis:
            lg = _lm(g)
            q = _div_mon(l, lg)
            if q is not None:
                p = mpoly_add(p, _mul_term(g, q, p[l] / g[lg]), sign=-1)
                reduced = True
                break
        if not reduced:
            rem[l] = p.pop(l)
    return {m: c for m, c in rem.items() if c != 0}


def _spoly(f: dict[tuple[int, ...], Fraction], g: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
    lf, lg = _lm(f), _lm(g)
    lcm = (max(lf[0], lg[0]), max(lf[1], lg[1]), max(lf[2], lg[2]), max(lf[3], lg[3]))
    mf = (lcm[0] - lf[0], lcm[1] - lf[1], lcm[2] - lf[2], lcm[3] - lf[3])
    mg = (lcm[0] - lg[0], lcm[1] - lg[1], lcm[2] - lg[2], lcm[3] - lg[3])
    return mpoly_add(_mul_term(f, mf, Fraction(1) / f[lf]), _mul_term(g, mg, Fraction(1) / g[lg]), sign=-1)


def _lex_groebner(polys: list[dict[tuple[int, ...], Fraction]]) -> list[dict[tuple[int, ...], Fraction]]:
    """Compute reduced lexicographic Groebner basis over Q[x0, x1, x2, x3]."""
    basis = [_monic(p) for p in polys if p]
    if not basis:
        return []
    pairs = [(i, j) for i in range(len(basis)) for j in range(i + 1, len(basis))]
    while pairs:
        i, j = pairs.pop(0)
        lf, lg = _lm(basis[i]), _lm(basis[j])
        if all(min(lf[k], lg[k]) == 0 for k in range(4)):
            continue  # Buchberger's first criterion (coprime leading monomials)
        s = _reduce_poly(_spoly(basis[i], basis[j]), basis)
        if s:
            s = _monic(s)
            if _lm(s) == (0, 0, 0, 0):
                return [s]
            idx = len(basis)
            basis.append(s)
            for k in range(idx):
                pairs.append((k, idx))
    # Auto-reduce to minimal reduced Groebner basis
    minimal: list[dict[tuple[int, ...], Fraction]] = []
    for i, g in enumerate(basis):
        lg = _lm(g)
        if any(
            j != i
            and _div_mon(lg, _lm(basis[j])) is not None
            and (_lm(basis[j]) != lg or j < i)
            for j in range(len(basis))
        ):
            continue
        minimal.append(g)
    reduced_gb: list[dict[tuple[int, ...], Fraction]] = []
    for i, g in enumerate(minimal):
        others = [minimal[j] for j in range(len(minimal)) if j != i] + reduced_gb[:0]
        r = _reduce_poly(g, [minimal[j] for j in range(len(minimal)) if j != i])
        if r:
            reduced_gb.append(_monic(r))
    return sorted(reduced_gb, key=_lm)


def _solve_poly_system(
    polys: list[dict[tuple[int, ...], Fraction]],
    vars_left: list[int],
) -> list[dict[int, Fraction]]:
    """Solve 0-dimensional polynomial system in (0, 1)^k via reduced lex Groebner basis."""
    gb = _lex_groebner(polys)
    if not gb:
        return [{}] if not vars_left else []
    if any(_lm(g) == (0, 0, 0, 0) for g in gb):
        return []
    if not vars_left:
        return [{}]

    # Pick lowest-index remaining variable present as a pure univariate polynomial in the lex GB
    # In a lex GB with x0 > x1 > x2 > x3, the last variable v_last in vars_left has a univariate generator.
    target_v = None
    univar_p = None
    for v in reversed(vars_left):
        for g in gb:
            pvars = _poly_vars(g)
            if pvars == [v]:
                target_v = v
                univar_p = g
                break
        if target_v is not None:
            break

    if target_v is None or univar_p is None:
        raise RuntimeError(f"Lex GB has no univariate generator for remaining vars {vars_left}: {[ _lm(g) for g in gb ]}")

    roots = rational_roots_open_01(to_univar(univar_p, target_v))
    rem_vars = [u for u in vars_left if u != target_v]
    out: list[dict[int, Fraction]] = []
    seen = set()
    for r in roots:
        sub_polys = [mpoly_subst(g, {target_v: r}) for g in gb]
        for sol in _solve_poly_system(sub_polys, rem_vars):
            full = {**sol, target_v: r}
            key = tuple(full[u] for u in sorted(full))
            if key not in seen:
                seen.add(key)
                out.append(full)
    return out


def solve_support_general(
    support: tuple[str, ...],
    deltas: dict[int, dict[tuple[int, ...], Fraction]],
) -> list[dict]:
    """Solve any support in {0, 1, M}^4 using general multilinear polynomial elimination."""
    fixed = {i: (Fraction(0) if ch == "0" else Fraction(1)) for i, ch in enumerate(support) if ch in ("0", "1")}
    mix = [i for i, ch in enumerate(support) if ch == "M"]
    k = len(mix)

    eqs = [mpoly_subst(deltas[i], fixed) for i in mix]
    candidates: list[dict[int, Fraction]] = []

    if k == 0:
        candidates = [dict(fixed)]
    elif k == 1:
        if not eqs[0]:
            raise RuntimeError("Degenerate k=1 zero polynomial")
        candidates = []
    else:
        for sol in _solve_poly_system(eqs, mix):
            candidates.append({**fixed, **sol})

    # Filter candidates by strict best-response inequalities and regularity
    verified = []
    seen_coords = set()
    for sol in candidates:
        key = tuple(sol[i] for i in range(4))
        if key in seen_coords:
            continue
        seen_coords.add(key)
        # Check mixing indifference == 0 and bounds in (0, 1)
        if any(not (0 < sol[i] < 1) or mpoly_eval(deltas[i], sol) != 0 for i in mix):
            continue
        # Check pure best responses strictly
        pure_ok = True
        for i, ch in enumerate(support):
            if ch == "0" and mpoly_eval(deltas[i], sol) >= 0:
                pure_ok = False
                break
            if ch == "1" and mpoly_eval(deltas[i], sol) <= 0:
                pure_ok = False
                break
        if not pure_ok:
            continue
        # Check non-singular Jacobian (scaled by 64^k relative to unscaled game)
        jmat = [[mpoly_eval(mpoly_partial(deltas[i], j), sol) for j in mix] for i in mix]
        jdet_scaled = det_frac(jmat)
        if jdet_scaled == 0:
            raise RuntimeError(f"Singular Jacobian on support {support} at {sol}")
        jdet_unscaled = jdet_scaled / (Fraction(64) ** k)
        verified.append({
            "support": "".join(support),
            "k": k,
            "coordinates": {str(i + 1): str(sol[i]) for i in range(4)},
            "jacobian_det": str(jdet_unscaled),
            "jacobian_det_scaled": str(jdet_scaled),
        })
    return verified


def main() -> int:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    payoff_path = os.path.join(base_dir, "object", "payoff_table_64.json")
    cert_path = os.path.join(base_dir, "object", "certified_37_equilibria.json")

    with open(payoff_path, "r", encoding="utf-8") as fh:
        payoffs = json.load(fh)
    with open(cert_path, "r", encoding="utf-8") as fh:
        cert = json.load(fh)

    deltas = build_multilinear_deltas(payoffs)

    all_eqs: list[dict] = []
    nonempty_supports = 0
    empty_supports = 0
    mmmm_count = 0
    by_k: dict[int, int] = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}

    for sup in itertools.product(("0", "1", "M"), repeat=4):
        sols = solve_support_general(sup, deltas)
        if sols:
            nonempty_supports += 1
            if "".join(sup) == "MMMM":
                mmmm_count = len(sols)
            for s in sols:
                by_k[s["k"]] += 1
            all_eqs.extend(sols)
        else:
            empty_supports += 1

    # Cross-check exact set against certified_37_equilibria.json
    found_set = {
        (eq["support"], tuple(Fraction(eq["coordinates"][str(i)]) for i in range(1, 5)), Fraction(eq["jacobian_det"]))
        for eq in all_eqs
    }
    cert_set = {
        (eq["support"], tuple(Fraction(eq["coordinates"][str(i)]) for i in range(1, 5)), Fraction(eq["jacobian_det"]))
        for eq in cert["equilibria"]
    }
    if found_set != cert_set:
        print(f"FAIL: Enumerated equilibria mismatch: found={len(found_set)} cert={len(cert_set)}")
        return 1

    print("Independent general multilinear lex-Groebner enumeration from payoff_table_64.json:")
    print(f"  Supports checked: 81 (non-empty: {nonempty_supports}, empty: {empty_supports}, MMMM: {mmmm_count})")
    print(f"  Equilibria by mixing count: k=0:{by_k[0]} k=1:{by_k[1]} k=2:{by_k[2]} k=3:{by_k[3]} k=4:{by_k[4]}")
    print(f"  Total regular Nash equilibria found: {len(all_eqs)} (odd={len(all_eqs) % 2 == 1})")
    print("  Exact match with object/certified_37_equilibria.json: VERIFIED")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
