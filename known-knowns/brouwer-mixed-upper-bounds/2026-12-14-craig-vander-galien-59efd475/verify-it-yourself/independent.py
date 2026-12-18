"""Independent integer reconstruction by direct combinatorial counts."""
from __future__ import annotations

import functools
import hashlib
import itertools
import json
import lzma
import math
import re
import time
from collections import defaultdict
from pathlib import Path
from typing import Any





# ---------------------------------------------------------------------------
# Basic exact combinatorics
# ---------------------------------------------------------------------------

def assert_int(x: Any, name: str = "value") -> int:
    if type(x) is not int:
        raise ValueError(f"{name} must be exact int, got {type(x).__name__}: {x!r}")
    return x


def min_sum_sq(s: int, bins: int) -> int:
    """Minimum of sum_{i=1}^{bins} n_i^2 for nonnegative integers n_i summing to s."""
    assert s >= 0 and bins >= 1
    q, r = divmod(s, bins)
    return (bins - r) * q * q + r * (q + 1) * (q + 1)


@functools.lru_cache(maxsize=None)
def krawtchouk(r: int, Q: int, L: int, x: int) -> int:
    """K_r^{Q,L}(x) = [z^r] (1 + (Q-1)z)^(L-x) (1 - z)^x."""
    if r < 0 or r > L or x < 0 or x > L:
        return 0
    total = 0
    for j in range(max(0, r - (L - x)), min(r, x) + 1):
        term = math.comb(x, j) * math.comb(L - x, r - j) * ((Q - 1) ** (r - j))
        if j & 1:
            total -= term
        else:
            total += term
    return total


def parse_cell(cell: str) -> tuple[int, int, int, int]:
    """Return (b, n, q, d) for 'A3(n,d)' or 'N(b,n,d)'."""
    m = re.fullmatch(r"A(\d+)\((\d+),(\d+)\)", cell)
    if m:
        q, n, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return (0, n, q, d)
    m = re.fullmatch(r"N\((\d+),(\d+),(\d+)\)", cell)
    if m:
        b, n, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return (b, n, 3, d)
    raise ValueError(f"Unrecognized cell format: {cell!r}")


def build_D(b: int, n: int, d: int) -> list[tuple[int, int]]:
    D = [(0, 0)]
    for i in range(b + 1):
        for j in range(n + 1):
            if i + j >= d:
                D.append((i, j))
    return D


# ---------------------------------------------------------------------------
# Generating function for center distance pairs in q-ary Hamming space
# ---------------------------------------------------------------------------

@functools.lru_cache(maxsize=None)
def pair_center_counts(Q: int, L: int, delta: int) -> dict[tuple[int, int], int]:
    """
    For fixed u, w in {0..Q-1}^L at distance delta, return exact dict mapping
    (d(a, u), d(a, w)) -> number of centers a in {0..Q-1}^L.
    Computed as exact coefficients of (1 + (Q-1)st)^(L-delta) * (s + t + (Q-2)st)^delta.
    """
    assert 0 <= delta <= L
    # Multiply bivariate polynomials represented as dicts (deg_s, deg_t) -> coeff
    poly: dict[tuple[int, int], int] = {(0, 0): 1}
    # Factor (1 + (Q-1)st)^(L - delta)
    for _ in range(L - delta):
        nxt: dict[tuple[int, int], int] = defaultdict(int)
        for (i, j), c in poly.items():
            nxt[(i, j)] += c
            nxt[(i + 1, j + 1)] += c * (Q - 1)
        poly = nxt
    # Factor (s + t + (Q-2)st)^delta
    for _ in range(delta):
        nxt = defaultdict(int)
        for (i, j), c in poly.items():
            nxt[(i + 1, j)] += c
            nxt[(i, j + 1)] += c
            if Q > 2:
                nxt[(i + 1, j + 1)] += c * (Q - 2)
        poly = nxt
    return dict(poly)


# ---------------------------------------------------------------------------
# Pair inequalities K(a,t) and P(a,t)
# ---------------------------------------------------------------------------

def row_P(b: int, n: int, q: int, M: int, D: list[tuple[int, int]], a: int, t: int) -> tuple[list[int], int]:
    if not (0 <= a <= b and 0 <= t <= n):
        raise ValueError(f"P({a},{t}) out of range for (b={b}, n={n})")
    g = [math.comb(b - i, a) * math.comb(n - j, t) for (i, j) in D]
    h = math.comb(b, a) * math.comb(n, t) * min_sum_sq(M, (2 ** a) * (q ** t))
    return g, h


def row_K(b: int, n: int, q: int, M: int, D: list[tuple[int, int]], a: int, t: int) -> tuple[list[int], int]:
    if not (0 <= a <= b and 0 <= t <= n):
        raise ValueError(f"K({a},{t}) out of range for (b={b}, n={n})")
    g = [krawtchouk(a, 2, b, i) * krawtchouk(t, q, n, j) for (i, j) in D]
    D_at = math.comb(b, a) * math.comb(n, t) * ((q - 1) ** t)
    assert g[0] == D_at
    if t == 0 or q == 4:
        h = D_at * (M % 2)
    elif a == 0 and t > 0 and q in (2, 3, 5, 7):
        # Prime q: group by nonzero multiples of same linear functional
        assert D_at % (q - 1) == 0
        h = (D_at // (q - 1)) * (q * min_sum_sq(M, q) - M * M)
    else:
        h = 0
    return g, h


# ---------------------------------------------------------------------------
# Shell (pair-level split center) certificate verification
# ---------------------------------------------------------------------------

def row_S_shell_direct(
    b: int, n: int, q: int, M: int, D: list[tuple[int, int]],
    x: int, y: int, r: int, V: list[int],
) -> list[int]:
    """
    Directly compute c_k = M*H_k + 1_{k=0}*B*(P*r*(r+1) - (2r+1)*M*J), divided by gcd > 0,
    using exact generating-function center counting per block.
    """
    if not (0 <= x <= b and 0 <= y <= n):
        raise ValueError(f"S split ({x},{y}) out of range for ({b},{n})")
    r = assert_int(r, "S.r")
    nx, ny = b - x, n - y
    expected_len = (x + 1) * (nx + 1) * (y + 1) * (ny + 1)
    if len(V) != expected_len:
        raise ValueError(f"S.V length {len(V)} != expected {expected_len}")
    for val in V:
        assert_int(val, "S.V entry")

    # Reshape V as 4D lookup (d1, d2, d3, d4) -> val, keeping only nonzero entries
    nz: list[tuple[int, int, int, int, int]] = []
    idx = 0
    for d1 in range(x + 1):
        for d2 in range(nx + 1):
            for d3 in range(y + 1):
                for d4 in range(ny + 1):
                    v = V[idx]
                    if v != 0:
                        nz.append((d1, d2, d3, d4, v))
                    idx += 1

    # J = sum_a v_a(u) for one split and fixed word u
    J = 0
    for d1, d2, d3, d4, v in nz:
        ways = (
            math.comb(x, d1)
            * math.comb(nx, d2)
            * math.comb(y, d3) * ((q - 1) ** d3)
            * math.comb(ny, d4) * ((q - 1) ** d4)
        )
        J += ways * v

    # Precompute center pair counts for each block and possible block distance
    # Also compute exact H_{(i,j)} for each (i, j) in D
    # Factor over the 4 blocks for fixed (i1, i2, j1, j2):
    # sum_{d, d'} V[d] V[d'] N1(i1; d1, d1') N2(i2; d2, d2') N3(j1; d3, d3') N4(j2; d4, d4')
    # Do this sequentially by contracting one dimension at a time (exact ints)!
    def block_sum(i1: int, i2: int, j1: int, j2: int) -> int:
        n1 = pair_center_counts(2, x, i1)
        n2 = pair_center_counts(2, nx, i2)
        n3 = pair_center_counts(q, y, j1)
        n4 = pair_center_counts(q, ny, j2)
        # Contract over (d1, d2, d3, d4) -> (d1', d2', d3', d4')
        # Step 1: transform d1 -> d1'
        t1: dict[tuple[int, int, int, int], int] = defaultdict(int)
        for d1, d2, d3, d4, v in nz:
            for d1p in range(x + 1):
                c1 = n1.get((d1, d1p), 0)
                if c1:
                    t1[(d1p, d2, d3, d4)] += v * c1
        # Step 2: transform d2 -> d2'
        t2: dict[tuple[int, int, int, int], int] = defaultdict(int)
        for (d1p, d2, d3, d4), v in t1.items():
            for d2p in range(nx + 1):
                c2 = n2.get((d2, d2p), 0)
                if c2:
                    t2[(d1p, d2p, d3, d4)] += v * c2
        # Step 3: transform d3 -> d3'
        t3: dict[tuple[int, int, int, int], int] = defaultdict(int)
        for (d1p, d2p, d3, d4), v in t2.items():
            for d3p in range(y + 1):
                c3 = n3.get((d3, d3p), 0)
                if c3:
                    t3[(d1p, d2p, d3p, d4)] += v * c3
        # Step 4: contract with V[d1', d2', d3', d4'] via n4(d4, d4')
        total = 0
        for d1p, d2p, d3p, d4p, vp in nz:
            for d4 in range(ny + 1):
                val = t3.get((d1p, d2p, d3p, d4), 0)
                if val:
                    c4 = n4.get((d4, d4p), 0)
                    if c4:
                        total += val * c4 * vp
        return total

    # Cache block_sum across (i1, i2, j1, j2)
    bs_cache: dict[tuple[int, int, int, int], int] = {}

    H: list[int] = []
    for i, j in D:
        hi = 0
        for i1 in range(max(0, i - nx), min(i, x) + 1):
            i2 = i - i1
            w_bin = math.comb(i, i1) * math.comb(b - i, x - i1)
            for j1 in range(max(0, j - ny), min(j, y) + 1):
                j2 = j - j1
                w_ter = math.comb(j, j1) * math.comb(n - j, y - j1)
                key = (i1, i2, j1, j2)
                if key not in bs_cache:
                    bs_cache[key] = block_sum(i1, i2, j1, j2)
                hi += w_bin * w_ter * bs_cache[key]
        H.append(hi)

    P = (2 ** b) * (q ** n)
    B = math.comb(b, x) * math.comb(n, y)
    const_term = B * (P * r * (r + 1) - (2 * r + 1) * M * J)
    c = [M * H[idx] + (const_term if idx == 0 else 0) for idx in range(len(D))]

    g = 0
    for val in c:
        g = math.gcd(g, abs(val))
    if g > 0:
        c = [val // g for val in c]
    return c


def verify_shell_cert(cert: dict[str, Any]) -> tuple[int, int]:
    """Verify a method=='shell' certificate. Returns (computed_margin, saved_margin)."""
    b, n, q, d = parse_cell(cert["cell"])
    proof = cert["proof"]
    M = assert_int(proof["exclude"], "exclude")
    saved_margin = assert_int(proof["margin"], "margin")
    D = build_D(b, n, d)

    combined = [0] * len(D)
    for term_idx, term in enumerate(proof["terms"]):
        if len(term) != 2:
            raise ValueError(f"Malformed term {term_idx}")
        weight, rule = term
        weight = assert_int(weight, f"term[{term_idx}].weight")
        if weight <= 0:
            raise ValueError(f"Non-positive weight {weight} on shell rule {rule[0]}")
        op = rule[0]
        if op == "K":
            _, a, t = rule
            g, h = row_K(b, n, q, M, D, assert_int(a), assert_int(t))
            row = [M * g[k] - (h if k == 0 else 0) for k in range(len(D))]
        elif op == "P":
            _, a, t = rule
            g, h = row_P(b, n, q, M, D, assert_int(a), assert_int(t))
            row = [M * g[k] - (h if k == 0 else 0) for k in range(len(D))]
        elif op == "S":
            _, x, y, r, V = rule
            row = row_S_shell_direct(b, n, q, M, D, assert_int(x), assert_int(y), assert_int(r), V)
        else:
            raise ValueError(f"Unknown shell op: {op!r}")
        for k in range(len(D)):
            combined[k] += weight * row[k]

    if len(D) <= 1:
        raise ValueError("Empty off-diagonal D")
    max_off = max(combined[1:])
    computed_margin = -combined[0] - (M - 1) * max_off
    if computed_margin <= 0:
        raise ValueError(f"Non-positive shell margin: {computed_margin}")
    if computed_margin != saved_margin:
        raise ValueError(f"Shell margin mismatch: computed={computed_margin} != saved={saved_margin}")
    return computed_margin, saved_margin


# ---------------------------------------------------------------------------
# Fiber caps B and R (Plotkin + Ambient + Recursive Shortening)
# ---------------------------------------------------------------------------

def canonical_groups(groups: list[tuple[tuple[int, int], ...]]) -> tuple[tuple[tuple[int, int], ...], ...]:
    """
    Normalize a list of constant-composition groups.
    Each group is a tuple of (freq, cat_size) pairs with freq > 0.
    Drop fixed groups (single category with cat_size == 1), as they contribute
    0 to Hamming distances and cancel from both sides of Plotkin.
    """
    out = []
    for g in groups:
        filtered = tuple(sorted((a, r) for (a, r) in g if a > 0))
        if not filtered:
            continue
        if len(filtered) == 1 and filtered[0][1] == 1:
            # Fixed coordinate block: all words identical here
            continue
        out.append(filtered)
    out.sort()
    return tuple(out)


def ambient_count(groups: tuple[tuple[tuple[int, int], ...], ...]) -> int:
    total = 1
    for g in groups:
        L = sum(a for a, _ in g)
        num = math.factorial(L)
        den = 1
        for a, r in g:
            if r == 0:
                return 0
            num *= (r ** a)
            den *= math.factorial(a)
        assert num % den == 0
        total *= (num // den)
    return total


def plotkin_fails(groups: tuple[tuple[tuple[int, int], ...], ...], d: int, w: int) -> bool:
    """Return True if w distinct words with pairwise distance >= d violate Plotkin double counting."""
    if w <= 1:
        return False
    N_tot = sum(sum(a for a, _ in g) for g in groups)
    if N_tot < d:
        # Impossible to have >= 2 words at distance >= d in length < d
        return True
    rhs = N_tot * w * w - d * w * (w - 1)
    lhs = 0
    for g in groups:
        L = sum(a for a, _ in g)
        for a, r in g:
            if r == 0:
                return True
            lhs += min_sum_sq(w * a, L * r)
    return lhs > rhs


def make_fiber_groups(
    b: int, n: int, q: int,
    p: tuple[int, int], u: tuple[int, int], v: tuple[int, int], fq: int,
) -> tuple[tuple[tuple[int, int], ...], ...]:
    e2 = b - p[0] - u[0] - v[0]
    eq = n - p[1] - u[1] - v[1] - fq
    assert e2 >= 0 and eq >= 0
    raw = [
        ((e2, 1), (p[0], 1)),
        ((u[0], 1), (v[0], 1)),
        ((eq, 1), (p[1], q - 1)),
        ((u[1], 1), (v[1], 1), (fq, q - 2)),
    ]
    return canonical_groups(raw)


def verify_B_cap(groups: tuple[tuple[tuple[int, int], ...], ...], d: int, U: int) -> bool:
    """Verify that U is a valid upper bound using ambient count and Plotkin (including subset)."""
    w = U + 1
    if w <= 1:
        return ambient_count(groups) < w
    if w > ambient_count(groups):
        return True
    if plotkin_fails(groups, d, w):
        return True
    # Check if any smaller w' <= w fails Plotkin (rare integer rounding case)
    for w_sub in range(w - 1, 1, -1):
        if plotkin_fails(groups, d, w_sub):
            return True
    return False


class ShorteningVerifier:
    """Exact memoized verifier for R (ambient + Plotkin + shortening + subset)."""

    def __init__(self, d: int):
        self.d = d
        self._memo: dict[tuple[Any, int], bool] = {}

    def impossible(self, groups: tuple[tuple[tuple[int, int], ...], ...], w: int) -> bool:
        if w <= 0:
            return False
        if w == 1:
            return ambient_count(groups) < 1
        key = (groups, w)
        if key in self._memo:
            return self._memo[key]

        # 1. Ambient bound
        amb = ambient_count(groups)
        if w > amb:
            self._memo[key] = True
            return True

        # 2. Plotkin at w
        if plotkin_fails(groups, self.d, w):
            self._memo[key] = True
            return True

        # 3. Shortening on every distinct group and category
        seen_children = set()
        for gi, g in enumerate(groups):
            L = sum(a for a, _ in g)
            for ci, (a, r) in enumerate(g):
                # Ceiling division: ceil(w * a / (L * r))
                slots = L * r
                w_child = (w * a + slots - 1) // slots
                if w_child <= 1:
                    continue
                new_g = list(g)
                if a == 1:
                    new_g.pop(ci)
                else:
                    new_g[ci] = (a - 1, r)
                new_groups = list(groups)
                new_groups[gi] = tuple(new_g)
                child = canonical_groups(new_groups)
                ckey = (child, w_child)
                if ckey in seen_children:
                    continue
                seen_children.add(ckey)
                if self.impossible(child, w_child):
                    self._memo[key] = True
                    return True

        # 4. Subset monotonicity: if w-1 is impossible, then w is impossible
        if w > 2 and self.impossible(groups, w - 1):
            self._memo[key] = True
            return True

        self._memo[key] = False
        return False


# ---------------------------------------------------------------------------
# Triple square kernel S(l, s, h, V)
# ---------------------------------------------------------------------------

@functools.lru_cache(maxsize=None)
def falling(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    res = 1
    for i in range(k):
        res *= (n - i)
    return res


@functools.lru_cache(maxsize=None)
def H_pair_factor(r: int, t: int, e: int, u: int, v: int) -> int:
    """
    H_r(t, e, u, v) via exact closed form:
    sum_{k=0}^r C(r, k) (-1)^(r-k) (t)_k (e)_k (u)_{r-k} (v)_{r-k}.
    """
    if r == 0:
        return 1
    if r < 0 or t < 0 or e < 0 or u < 0 or v < 0:
        return 0
    total = 0
    for k in range(r + 1):
        m = r - k
        if k > t or k > e or m > u or m > v:
            continue
        term = math.comb(r, k) * falling(t, k) * falling(e, k) * falling(u, m) * falling(v, m)
        if m & 1:
            total -= term
        else:
            total += term
    return total


@functools.lru_cache(maxsize=None)
def contrast_poly_coeff(a: int, Q: int, p: int, f: int) -> int:
    """[z^a] (1 + (Q-2)z)^p (1 - z)^f."""
    if a < 0 or a > p + f:
        return 0
    total = 0
    q2 = Q - 2
    for a1 in range(max(0, a - f), min(a, p) + 1):
        a2 = a - a1
        term = math.comb(p, a1) * (q2 ** a1) * math.comb(f, a2)
        if a2 & 1:
            total -= term
        else:
            total += term
    return total


def group_S_factor(a: int, r: int, Q: int, e: int, p: int, u: int, v: int, f: int) -> int:
    if a > p + f:
        return 0
    c = contrast_poly_coeff(a, Q, p, f)
    if c == 0:
        return 0
    return c * H_pair_factor(r, p + f - a, e, u, v)


# ---------------------------------------------------------------------------
# W family (radius-2 ball & punctured uncovered centers for ternary A3(L, d))
# ---------------------------------------------------------------------------

def build_ball_vectors(L: int, q: int, exact_weight: int | None = None, max_weight: int | None = None) -> list[tuple[tuple[int, int], ...]]:
    """
    Enumerate sparse representations of all vectors a in {0..q-1}^L with given weight.
    Each vector is represented as tuple of (coord_index, nonzero_symbol).
    """
    assert (exact_weight is None) != (max_weight is None)
    weights = [exact_weight] if exact_weight is not None else list(range(max_weight + 1))
    out = []
    nonzero_syms = list(range(1, q))
    for w in weights:
        for coords in itertools.combinations(range(L), w):
            for syms in itertools.product(nonzero_syms, repeat=w):
                out.append(tuple(zip(coords, syms)))
    return out


def ball_distance_hist(
    L: int, q: int, e: int, p: int, u: int, v: int, f: int,
    ball_vecs: list[tuple[tuple[int, int], ...]],
) -> dict[tuple[int, int], int]:
    """
    Literally construct canonical (x=0, y, z) of type (e, p, u, v, f) in {0..q-1}^L,
    enumerate every center a in ball_vecs, and count exact (d(a, y), d(a, z)).
    """
    assert e + p + u + v + f == L
    y = [0] * e + [1] * p + [1] * u + [0] * v + [1] * f
    z = [0] * e + [1] * p + [0] * u + [1] * v + [2] * f
    base_dy = p + u + f
    base_dz = p + v + f

    hist: dict[tuple[int, int], int] = defaultdict(int)
    for vec in ball_vecs:
        dy = base_dy
        dz = base_dz
        for pos, sym in vec:
            # Originally a[pos] = 0; now a[pos] = sym != 0
            yp = y[pos]
            if yp == 0:
                dy += 1
            elif yp == sym:
                dy -= 1
            zp = z[pos]
            if zp == 0:
                dz += 1
            elif zp == sym:
                dz -= 1
        hist[(dy, dz)] += 1
    return dict(hist)


# ---------------------------------------------------------------------------
# Triple & Centers certificate verifier
# ---------------------------------------------------------------------------

def build_triple_types(b: int, n: int, d: int):
    """
    Enumerate all valid ordered triple types t = (p2, u2, v2, pq, uq, vq, fq)
    with edges in D. Returns:
      - D, D_idx
      - types: list of (p2, u2, v2, pq, uq, vq, fq, i_xy, j_xy, i_xz, j_xz, i_yz, j_yz, orbit_key)
      - orbit_list: sorted list of canonical orbit keys (with full diagonal at index 0)
      - orbit_idx: dict orbit_key -> int
      - pair_orbit_idx: dict (i, j) in D -> orbit_idx of repeated-word orbit (0 for (0,0))
    """
    D = build_D(b, n, d)
    D_set = set(D)
    D_idx = {k: idx for idx, k in enumerate(D)}

    # Pre-enumerate binary and ternary valid tuples
    bin_tuples = []
    for p2 in range(b + 1):
        for u2 in range(b - p2 + 1):
            for v2 in range(b - p2 - u2 + 1):
                bin_tuples.append((p2, u2, v2, b - p2 - u2 - v2))

    ter_tuples = []
    for pq in range(n + 1):
        for uq in range(n - pq + 1):
            for vq in range(n - pq - uq + 1):
                for fq in range(n - pq - uq - vq + 1):
                    ter_tuples.append((pq, uq, vq, fq, n - pq - uq - vq - fq))

    types = []
    orbit_set = set()
    for p2, u2, v2, e2 in bin_tuples:
        dxy2 = p2 + u2
        dxz2 = p2 + v2
        dyz2 = u2 + v2
        for pq, uq, vq, fq, eq in ter_tuples:
            dxyq = pq + uq + fq
            if (dxy2, dxyq) not in D_set:
                continue
            dxzq = pq + vq + fq
            if (dxz2, dxzq) not in D_set:
                continue
            dyzq = uq + vq + fq
            if (dyz2, dyzq) not in D_set:
                continue
            s_sorted = tuple(sorted(((p2, pq), (u2, uq), (v2, vq))))
            orb = (s_sorted, fq)
            orbit_set.add(orb)
            types.append((
                p2, u2, v2, e2,
                pq, uq, vq, fq, eq,
                D_idx[(dxy2, dxyq)],
                D_idx[(dxz2, dxzq)],
                D_idx[(dyz2, dyzq)],
                orb,
            ))

    diag_orb = (((0, 0), (0, 0), (0, 0)), 0)
    assert diag_orb in orbit_set
    orbit_list = [diag_orb] + sorted(o for o in orbit_set if o != diag_orb)
    orbit_idx = {o: idx for idx, o in enumerate(orbit_list)}

    # Map each ordered type to its orbit index
    typed_rows = [row[:-1] + (orbit_idx[row[-1]],) for row in types]

    pair_orbit_idx = {}
    for k in D:
        if k == (0, 0):
            pair_orbit_idx[k] = 0
        else:
            orb = (tuple(sorted(((0, 0), (0, 0), k))), 0)
            pair_orbit_idx[k] = orbit_idx[orb]

    return D, D_idx, typed_rows, orbit_list, orbit_idx, pair_orbit_idx


def verify_triple_or_centers_cert(cert: dict[str, Any]) -> tuple[int, int, dict[str, int]]:
    """Verify a method in ('triple', 'centers') certificate from scratch."""
    cell = cert["cell"]
    method = cert["method"]
    b, n, q, d = parse_cell(cell)
    proof = cert["proof"]
    M = assert_int(proof["exclude"], "exclude")
    saved_margin = assert_int(proof["margin"], "margin")

    D, D_idx, typed_rows, orbit_list, orbit_idx, pair_orbit_idx = build_triple_types(b, n, d)
    n_orbits = len(orbit_list)
    combined = [0] * n_orbits

    # Helper to look up types by last edge for E(k)
    types_by_yz: dict[int, list[int]] = defaultdict(list)
    for row in typed_rows:
        types_by_yz[row[11]].append(row[12])

    # Accumulate S terms grouped by (l, s, h) using exact distributive law
    S_quad: dict[tuple[int, int, int], list[list[int]]] = {}
    # Accumulate W terms grouped by tag (for centers method)
    W_quad: dict[int, list[list[int]]] = {}

    shortener = ShorteningVerifier(d)
    rule_counts: dict[str, int] = defaultdict(int)
    verified_B_cache: dict[tuple[Any, int], bool] = {}

    for term_idx, term in enumerate(proof["terms"]):
        if len(term) != 2:
            raise ValueError(f"Malformed term {term_idx}")
        weight, rule = term
        weight = assert_int(weight, f"term[{term_idx}].weight")
        op = rule[0]
        rule_counts[op] += 1

        if op != "E" and weight <= 0:
            raise ValueError(f"Non-positive weight {weight} on inequality rule {op}")

        if op == "E":
            _, k2, kq = rule
            k = (assert_int(k2), assert_int(kq))
            if k not in D_idx:
                raise ValueError(f"E({k}) not in D")
            k_pos = D_idx[k]
            for oi in types_by_yz[k_pos]:
                combined[oi] += weight
            combined[pair_orbit_idx[k]] -= weight * M

        elif op == "K":
            _, a, t = rule
            g, h = row_K(b, n, q, M, D, assert_int(a), assert_int(t))
            for k_idx, k in enumerate(D):
                combined[pair_orbit_idx[k]] += weight * M * g[k_idx]
            combined[0] -= weight * h

        elif op == "P":
            _, a, t = rule
            g, h = row_P(b, n, q, M, D, assert_int(a), assert_int(t))
            for k_idx, k in enumerate(D):
                combined[pair_orbit_idx[k]] += weight * M * g[k_idx]
            combined[0] -= weight * h

        elif op == "F":
            _, a, t, r, side = rule
            a, t, r, side = assert_int(a), assert_int(t), assert_int(r), assert_int(side)
            if not (0 <= a <= b and 0 <= t <= n and side in (0, 1)):
                raise ValueError(f"Invalid F params: {rule}")
            # Singleton cap U on residual class size: delete d-1 largest alphabets
            rem_b, rem_n = b - a, n - t
            del_q = min(rem_n, d - 1)
            del_b = min(rem_b, (d - 1) - del_q)
            U = (2 ** (rem_b - del_b)) * (q ** (rem_n - del_q))
            # Expand polynomial p(z) = c0 + c1*z + c2*z^2 + c3*z^3
            if side == 0:
                # z(z - r)(z - r - 1) = z^3 - (2r+1)z^2 + r(r+1)z
                c0, c1, c2, c3 = 0, r * (r + 1), -(2 * r + 1), 1
            else:
                # (U - z)(z - r)(z - r - 1)
                c0 = U * r * (r + 1)
                c1 = -U * (2 * r + 1) - r * (r + 1)
                c2 = U + 2 * r + 1
                c3 = -1
            # Verify polynomial nonnegativity on 0..U (sanity check for r)
            # (Guaranteed algebraically for all integer r, since (z-r)(z-r-1) >= 0)
            proj_choices = math.comb(b, a) * math.comb(n, t)
            # Multiply entire inequality by M (using X_0 = M for constant and linear terms)
            # m0 * M -> m0 * X_0; m1 * M -> proj_choices * M * X_0
            combined[0] += weight * c0 * proj_choices * (2 ** a) * (q ** t)
            combined[0] += weight * c1 * proj_choices * M
            if c2 != 0:
                for k_idx, (i, j) in enumerate(D):
                    coeff = math.comb(b - i, a) * math.comb(n - j, t)
                    if coeff:
                        combined[pair_orbit_idx[(i, j)]] += weight * c2 * M * coeff
            if c3 != 0:
                for row in typed_rows:
                    e2, eq, oi = row[3], row[8], row[12]
                    if e2 >= a and eq >= t:
                        combined[oi] += weight * c3 * M * math.comb(e2, a) * math.comb(eq, t)

        elif op in ("B", "R"):
            _, k2, kq, s0, s1, s2, fq, U = rule
            k = (assert_int(k2), assert_int(kq))
            s_list = [
                (assert_int(s0[0]), assert_int(s0[1])),
                (assert_int(s1[0]), assert_int(s1[1])),
                (assert_int(s2[0]), assert_int(s2[1])),
            ]
            fq = assert_int(fq)
            U = assert_int(U)
            if s_list != sorted(s_list):
                raise ValueError(f"{op} singletons not sorted: {s_list}")
            if k not in D_idx:
                raise ValueError(f"{op} edge {k} not in D")
            orb = (tuple(s_list), fq)
            if orb not in orbit_idx:
                raise ValueError(f"{op} orbit {orb} not a valid triple orbit")

            # Determine p by subtraction from sum of singletons and last edge k
            S2 = s_list[0][0] + s_list[1][0] + s_list[2][0]
            Sq = s_list[0][1] + s_list[1][1] + s_list[2][1]
            p = (S2 - k[0], Sq - (k[1] - fq))
            if p not in s_list:
                raise ValueError(f"{op} inferred p={p} not among {s_list}")
            rem = list(s_list)
            rem.remove(p)
            u_vec, v_vec = rem[0], rem[1]
            if u_vec[0] + v_vec[0] != k[0] or u_vec[1] + v_vec[1] + fq != k[1]:
                raise ValueError(f"{op} edge mismatch for {rule}")
            # Verify (p, u, v, fq) is a valid ordered triple type
            dxy = (p[0] + u_vec[0], p[1] + u_vec[1] + fq)
            dxz = (p[0] + v_vec[0], p[1] + v_vec[1] + fq)
            if dxy not in D_idx or dxz not in D_idx:
                raise ValueError(f"{op} edges {dxy}, {dxz} not in D")
            if b - S2 < 0 or n - Sq - fq < 0:
                raise ValueError(f"{op} negative e2 or eq")

            groups = make_fiber_groups(b, n, q, p, u_vec, v_vec, fq)
            if op == "B":
                bkey = (groups, U)
                ok = verified_B_cache.get(bkey)
                if ok is None:
                    ok = verify_B_cap(groups, d, U)
                    verified_B_cache[bkey] = ok
                if not ok:
                    raise ValueError(f"B cap U={U} NOT justified for {rule}")
            else:
                if not shortener.impossible(groups, U + 1):
                    raise ValueError(f"R cap U={U} NOT justified for {rule}")

            # Add U * A_k - X_tau >= 0
            combined[pair_orbit_idx[k]] += weight * U
            combined[orbit_idx[orb]] -= weight

        elif op == "S":
            _, l, s, h, V = rule
            l, s, h = assert_int(l), assert_int(s), assert_int(h)
            if l < 0 or s < 0 or h < 0:
                raise ValueError(f"Negative S params: {(l, s, h)}")
            if len(V) != len(D):
                raise ValueError(f"S vector len {len(V)} != |D|={len(D)}")
            for val in V:
                assert_int(val, "S.V")
            key = (l, s, h)
            mat = S_quad.get(key)
            if mat is None:
                mat = [[0] * len(D) for _ in range(len(D))]
                S_quad[key] = mat
            # Accumulate w * V_i * V_j (exact integer outer product)
            nz_v = [(idx, val) for idx, val in enumerate(V) if val != 0]
            for i_idx, vi in nz_v:
                wvi = weight * vi
                row_i = mat[i_idx]
                for j_idx, vj in nz_v:
                    row_i[j_idx] += wvi * vj

        elif op == "W":
            if method != "centers" or b != 0 or q != 3:
                raise ValueError(f"W rule only valid for pure ternary centers method, got {method}, b={b}, q={q}")
            _, tag, V = rule
            tag = assert_int(tag, "W.tag")
            if tag not in (1, 2, 3, 100):
                raise ValueError(f"Unknown W tag: {tag}")
            if tag in (1, 2, 3):
                if d < 5:
                    raise ValueError(f"W tag {tag} requires disjoint radius-2 balls (d >= 5), got d={d}")
                vlen = n + 1
            else:
                # tag == 100: punctured length n-1, requires d-1 >= 5 => d >= 6
                if d < 6:
                    raise ValueError(f"W tag 100 requires disjoint radius-2 balls after puncture (d >= 6), got d={d}")
                vlen = n  # distances 0 .. n-1
            if len(V) != vlen:
                raise ValueError(f"W tag {tag} vector length {len(V)} != {vlen}")
            for val in V:
                assert_int(val, "W.V")
            mat = W_quad.get(tag)
            if mat is None:
                mat = [[0] * vlen for _ in range(vlen)]
                W_quad[tag] = mat
            nz_v = [(idx, val) for idx, val in enumerate(V) if val != 0]
            for i_idx, vi in nz_v:
                wvi = weight * vi
                row_i = mat[i_idx]
                for j_idx, vj in nz_v:
                    row_i[j_idx] += wvi * vj

        else:
            raise ValueError(f"Unknown rule op: {op!r}")

    # Apply accumulated S(l, s, h) quadratic forms across all ordered triple types
    for (l, s, h), mat in S_quad.items():
        # Cache binary and ternary factors separately
        bin_cache: dict[tuple[int, int, int, int], int] = {}
        ter_cache: dict[tuple[int, int, int, int, int], int] = {}
        for row in typed_rows:
            p2, u2, v2, e2, pq, uq, vq, fq, eq, i_xy, i_xz, _i_yz, oi = row
            qval = mat[i_xy][i_xz]
            if qval == 0:
                continue
            bkey = (e2, p2, u2, v2)
            bf = bin_cache.get(bkey)
            if bf is None:
                bf = group_S_factor(0, l, 2, e2, p2, u2, v2, 0)
                bin_cache[bkey] = bf
            if bf == 0:
                continue
            tkey = (eq, pq, uq, vq, fq)
            tf = ter_cache.get(tkey)
            if tf is None:
                tf = group_S_factor(s, h, q, eq, pq, uq, vq, fq)
                ter_cache[tkey] = tf
            if tf == 0:
                continue
            combined[oi] += qval * bf * tf

    # Apply accumulated W quadratic forms (pure ternary b=0, q=3)
    if W_quad:
        assert b == 0 and q == 3
        for tag, mat in W_quad.items():
            if tag in (1, 2):
                ball_vecs = build_ball_vectors(n, q, exact_weight=tag)
                for row in typed_rows:
                    _, _, _, _, pq, uq, vq, fq, eq, _, _, _, oi = row
                    hist = ball_distance_hist(n, q, eq, pq, uq, vq, fq, ball_vecs)
                    val = 0
                    for (dy, dz), cnt in hist.items():
                        val += cnt * mat[dy][dz]
                    combined[oi] += val

            elif tag == 3:
                # 1) All centers in {0,1,2}^n
                for k_idx, (i_bin, k_ter) in enumerate(D):
                    assert i_bin == 0
                    pcounts = pair_center_counts(q, n, k_ter)
                    val = 0
                    for (dy, dz), cnt in pcounts.items():
                        val += cnt * mat[dy][dz]
                    combined[pair_orbit_idx[(0, k_ter)]] += val
                # 2) Subtract covered centers in B_2(x) for all ordered triples (x, y, z)
                ball_vecs = build_ball_vectors(n, q, max_weight=2)
                for row in typed_rows:
                    _, _, _, _, pq, uq, vq, fq, eq, _, _, _, oi = row
                    hist = ball_distance_hist(n, q, eq, pq, uq, vq, fq, ball_vecs)
                    val = 0
                    for (dy, dz), cnt in hist.items():
                        val += cnt * mat[dy][dz]
                    combined[oi] -= val

            elif tag == 100:
                L_short = n - 1
                # 1) All centers in {0,1,2}^{n-1}, summed over all n deleted coordinates
                # Precompute G_{n-1}(k') for 0 <= k' <= n-1
                G_short = []
                for kp in range(L_short + 1):
                    pcounts = pair_center_counts(q, L_short, kp)
                    val = 0
                    for (dy, dz), cnt in pcounts.items():
                        val += cnt * mat[dy][dz]
                    G_short.append(val)
                for (i_bin, k_ter) in D:
                    assert i_bin == 0
                    total_k = 0
                    if n - k_ter > 0:
                        total_k += (n - k_ter) * G_short[k_ter]
                    if k_ter > 0:
                        total_k += k_ter * G_short[k_ter - 1]
                    combined[pair_orbit_idx[(0, k_ter)]] += total_k

                # 2) Subtract covered centers in B_2^{(n-1)}(pi_p(x)) summed over all n positions p
                ball_vecs_short = build_ball_vectors(L_short, q, max_weight=2)
                short_val_cache: dict[tuple[int, int, int, int, int], int] = {}

                def get_short_ball_val(ep: int, pp: int, up: int, vp: int, fp: int) -> int:
                    skey = (ep, pp, up, vp, fp)
                    res = short_val_cache.get(skey)
                    if res is None:
                        hist = ball_distance_hist(L_short, q, ep, pp, up, vp, fp, ball_vecs_short)
                        v_acc = 0
                        for (dy, dz), cnt in hist.items():
                            v_acc += cnt * mat[dy][dz]
                        short_val_cache[skey] = v_acc
                        res = v_acc
                    return res

                for row in typed_rows:
                    _, _, _, _, pq, uq, vq, fq, eq, _, _, _, oi = row
                    # Explicitly visit every deleted coordinate position 0..n-1 on canonical (x,y,z)
                    sub = 0
                    if eq > 0:
                        sub += eq * get_short_ball_val(eq - 1, pq, uq, vq, fq)
                    if pq > 0:
                        sub += pq * get_short_ball_val(eq, pq - 1, uq, vq, fq)
                    if uq > 0:
                        sub += uq * get_short_ball_val(eq, pq, uq - 1, vq, fq)
                    if vq > 0:
                        sub += vq * get_short_ball_val(eq, pq, uq, vq - 1, fq)
                    if fq > 0:
                        sub += fq * get_short_ball_val(eq, pq, uq, vq, fq - 1)
                    combined[oi] -= sub

    R = max(0, max(combined[1:])) if n_orbits > 1 else 0
    computed_margin = -combined[0] - (M * M - 1) * R
    if computed_margin <= 0:
        raise ValueError(f"Non-positive margin for {cell}: {computed_margin}")
    if computed_margin != saved_margin:
        raise ValueError(f"Margin mismatch for {cell}: computed={computed_margin} != saved={saved_margin}")
    return computed_margin, saved_margin, dict(rule_counts)


# ---------------------------------------------------------------------------
