#!/usr/bin/env python3
"""Standalone finite-field and linear-algebra toolkit for internal adversarial review.
Written completely from scratch (zero code reused from persistent/work/ or sibling rounds).
"""
from functools import lru_cache


class GF:
    """Exact finite field F_q for q in {2, 3, 4, 5, 7, 8, 9}."""

    def __init__(self, q: int):
        self.q = q
        self.add = [[0] * q for _ in range(q)]
        self.sub = [[0] * q for _ in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        self.neg = [0] * q
        self.inv = [0] * q

        if q in (2, 3, 5, 7):
            self.p = q
            self.exp = 1
            for a in range(q):
                self.neg[a] = (-a) % q
                for b in range(q):
                    self.add[a][b] = (a + b) % q
                    self.sub[a][b] = (a - b) % q
                    self.mul[a][b] = (a * b) % q
        elif q == 4:
            # F_2[z]/(z^2 + z + 1), digits a0 + a1*z -> a0 + 2*a1
            self.p, self.exp = 2, 2
            for a in range(4):
                self.neg[a] = a
                for b in range(4):
                    self.add[a][b] = a ^ b
                    self.sub[a][b] = a ^ b
                    # poly mul mod z^2 + z + 1 (0b111)
                    prod = 0
                    for i in range(2):
                        if (a >> i) & 1:
                            prod ^= b << i
                    if prod & 4:
                        prod ^= 7
                    self.mul[a][b] = prod
        elif q == 8:
            # F_2[z]/(z^3 + z + 1), digits a0 + 2*a1 + 4*a2
            self.p, self.exp = 2, 3
            for a in range(8):
                self.neg[a] = a
                for b in range(8):
                    self.add[a][b] = a ^ b
                    self.sub[a][b] = a ^ b
                    prod = 0
                    for i in range(3):
                        if (a >> i) & 1:
                            prod ^= b << i
                    for bit in (4, 3):
                        if prod & (1 << bit):
                            prod ^= 0b1011 << (bit - 3)
                    self.mul[a][b] = prod
        elif q == 9:
            # F_3[z]/(z^2 + 1), digits a0 + 3*a1, so z^2 = 2 mod 3
            self.p, self.exp = 3, 2
            for a in range(9):
                a0, a1 = a % 3, a // 3
                self.neg[a] = ((-a0) % 3) + 3 * ((-a1) % 3)
                for b in range(9):
                    b0, b1 = b % 3, b // 3
                    self.add[a][b] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3)
                    self.sub[a][b] = ((a0 - b0) % 3) + 3 * ((a1 - b1) % 3)
                    c0 = (a0 * b0 - a1 * b1) % 3
                    c1 = (a0 * b1 + a1 * b0) % 3
                    self.mul[a][b] = c0 + 3 * c1
        else:
            raise ValueError(f"Unsupported field order q={q}")

        for a in range(1, q):
            found = [b for b in range(1, q) if self.mul[a][b] == 1]
            assert len(found) == 1, f"Inverse failure in GF({q}) for {a}"
            self.inv[a] = found[0]

        # Self-test field axioms
        for a in range(q):
            assert self.add[a][self.neg[a]] == 0
            for b in range(q):
                assert self.add[a][b] == self.add[b][a]
                assert self.mul[a][b] == self.mul[b][a]
                assert self.add[self.sub[a][b]][b] == a
                for c in range(q):
                    assert self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]

    def div(self, a: int, b: int) -> int:
        assert b != 0
        return self.mul[a][self.inv[b]]

    def unpack(self, val: int, length: int):
        out = [0] * length
        for i in range(length):
            out[i] = val % self.q
            val //= self.q
        assert val == 0, f"Value overflow for length {length}"
        return out

    def pack(self, vec) -> int:
        val = 0
        mult = 1
        for x in vec:
            val += x * mult
            mult *= self.q
        return val

    def dot(self, u, v) -> int:
        s = 0
        add, mul = self.add, self.mul
        for a, b in zip(u, v):
            if a and b:
                s = add[s][mul[a][b]]
        return s

    def normalize(self, vec):
        """Normalize by first nonzero entry (coordinate 0 first)."""
        for x in vec:
            if x != 0:
                inv = self.inv[x]
                mul = self.mul
                return tuple(mul[v][inv] for v in vec)
        raise ValueError("Cannot normalize zero vector")


@lru_cache(maxsize=16)
def get_gf(q: int) -> GF:
    return GF(q)


def poly_trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def poly_mul(a, b, gf: GF):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    add, mul = gf.add, gf.mul
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj:
                out[i + j] = add[out[i + j]][mul[ai][bj]]
    return poly_trim(out)


def poly_mod(a, m, gf: GF):
    a = list(a)
    m = poly_trim(m)
    dm = len(m) - 1
    lc_inv = gf.inv[m[-1]]
    sub, mul = gf.sub, gf.mul
    while len(a) - 1 >= dm:
        c = mul[a[-1]][lc_inv]
        shift = len(a) - 1 - dm
        if c:
            for i in range(dm + 1):
                if m[i]:
                    a[shift + i] = sub[a[shift + i]][mul[c][m[i]]]
        a.pop()
    return poly_trim(a)


def poly_gcd(a, b, gf: GF):
    a = poly_trim(a)
    b = poly_trim(b)
    while b:
        a, b = b, poly_mod(a, b, gf)
    if a:
        inv = gf.inv[a[-1]]
        a = [gf.mul[c][inv] for c in a]
    return a


def poly_powmod(base, exp: int, mod, gf: GF):
    res = [1]
    b = poly_mod(base, mod, gf)
    while exp > 0:
        if exp & 1:
            res = poly_mod(poly_mul(res, b, gf), mod, gf)
        b = poly_mod(poly_mul(b, b, gf), mod, gf)
        exp >>= 1
    return res


def is_irreducible(coeffs, gf: GF) -> bool:
    """Exact Rabin irreducibility test for polynomial coeffs[0] + ... + coeffs[d]*x^d over GF(q)."""
    m = poly_trim(coeffs)
    d = len(m) - 1
    if d <= 0:
        return False
    if d == 1:
        return True
    q = gf.q
    # Check x^(q^d) == x mod m
    x = [0, 1]
    xp = x
    for r in range(1, d + 1):
        xp = poly_powmod(xp, q, m, gf)
        if r <= d // 2:
            # Compute xp - x
            diff = list(xp)
            while len(diff) < 2:
                diff.append(0)
            diff[1] = gf.sub[diff[1]][1]
            g = poly_gcd(diff, m, gf)
            if len(g) > 1:
                return False
    return xp == [0, 1]


class ExtField:
    """Extension field F_{q^deg} defined by t^deg = sum_{i<deg} f_i t^i."""

    def __init__(self, gf: GF, deg: int, poly_packed: int):
        self.gf = gf
        self.q = gf.q
        self.deg = deg
        self.size = self.q ** deg
        self.f_vec = gf.unpack(poly_packed, deg)
        # Monic defining polynomial: x^deg - sum f_i x^i
        self.mod_poly = [gf.neg[c] for c in self.f_vec] + [1]
        assert is_irreducible(self.mod_poly, gf), (
            f"Polynomial {self.mod_poly} (packed {poly_packed}) is NOT irreducible over GF({self.q})!"
        )
        # Precompute power table for t^0 .. t^(2*deg-2)
        self.t_pows = [[0] * deg for _ in range(2 * deg)]
        for i in range(deg):
            self.t_pows[i][i] = 1
        self.t_pows[deg] = list(self.f_vec)
        add, mul = gf.add, gf.mul
        for k in range(deg + 1, 2 * deg):
            prev = self.t_pows[k - 1]
            nxt = [0] * deg
            for i in range(deg - 1):
                nxt[i + 1] = prev[i]
            top = prev[deg - 1]
            if top:
                for i in range(deg):
                    nxt[i] = add[nxt[i]][mul[top][self.f_vec[i]]]
            self.t_pows[k] = nxt

        # Precompute Frobenius matrix: (t^i)^q for i=0..deg-1
        self.frob_cols = []
        for i in range(deg):
            ei = [0] * deg
            ei[i] = 1
            self.frob_cols.append(self.pow_vec(ei, self.q))

        # Precompute trace vector: Tr(t^i) for i=0..deg-1
        self.trace_vec = []
        for i in range(deg):
            v = [0] * deg
            v[i] = 1
            acc = list(v)
            cur = v
            for _ in range(deg - 1):
                cur = self.frob_vec(cur)
                acc = self.add_vec(acc, cur)
            assert all(acc[j] == 0 for j in range(1, deg)), f"Trace not in base field: {acc}"
            self.trace_vec.append(acc[0])

    def unpack(self, a: int):
        return self.gf.unpack(a, self.deg)

    def pack(self, v) -> int:
        return self.gf.pack(v)

    def add_vec(self, u, v):
        add = self.gf.add
        return [add[a][b] for a, b in zip(u, v)]

    def sub_vec(self, u, v):
        sub = self.gf.sub
        return [sub[a][b] for a, b in zip(u, v)]

    def mul_vec(self, u, v):
        add, mul = self.gf.add, self.gf.mul
        d = self.deg
        raw = [0] * (2 * d - 1)
        for i in range(d):
            ui = u[i]
            if not ui:
                continue
            for j in range(d):
                vj = v[j]
                if vj:
                    raw[i + j] = add[raw[i + j]][mul[ui][vj]]
        out = raw[:d]
        for k in range(d, 2 * d - 1):
            rk = raw[k]
            if rk:
                tp = self.t_pows[k]
                for i in range(d):
                    if tp[i]:
                        out[i] = add[out[i]][mul[rk][tp[i]]]
        return out

    def pow_vec(self, v, exp: int):
        res = [0] * self.deg
        res[0] = 1
        base = list(v)
        while exp > 0:
            if exp & 1:
                res = self.mul_vec(res, base)
            base = self.mul_vec(base, base)
            exp >>= 1
        return res

    def frob_vec(self, v):
        add, mul = self.gf.add, self.gf.mul
        out = [0] * self.deg
        for i, vi in enumerate(v):
            if vi:
                col = self.frob_cols[i]
                for j in range(self.deg):
                    if col[j]:
                        out[j] = add[out[j]][mul[vi][col[j]]]
        return out

    def inv_vec(self, v):
        assert any(v), "Inversion of zero in ExtField"
        return self.pow_vec(v, self.size - 2)

    def trace_of_vec(self, v) -> int:
        return self.gf.dot(v, self.trace_vec)

    def add(self, a: int, b: int) -> int:
        return self.pack(self.add_vec(self.unpack(a), self.unpack(b)))

    def sub(self, a: int, b: int) -> int:
        return self.pack(self.sub_vec(self.unpack(a), self.unpack(b)))

    def mul(self, a: int, b: int) -> int:
        return self.pack(self.mul_vec(self.unpack(a), self.unpack(b)))

    def inv(self, a: int) -> int:
        return self.pack(self.inv_vec(self.unpack(a)))

    def frob(self, a: int) -> int:
        return self.pack(self.frob_vec(self.unpack(a)))

    def trace(self, a: int) -> int:
        return self.trace_of_vec(self.unpack(a))


def rref(rows, n: int, gf: GF):
    """Return canonical reduced row echelon form (left-to-right pivots) as tuple of tuples."""
    mat = [list(r) for r in rows]
    m = len(mat)
    add, sub, mul, inv = gf.add, gf.sub, gf.mul, gf.inv
    pivots = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_v = inv[mat[r][c]]
        if inv_v != 1:
            mat[r] = [mul[x][inv_v] for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                row_r = mat[r]
                row_i = mat[i]
                for j in range(c, n):
                    if row_r[j]:
                        row_i[j] = sub[row_i[j]][mul[fac][row_r[j]]]
        pivots.append(c)
        r += 1
        if r == m:
            break
    return tuple(tuple(mat[i]) for i in range(r)), tuple(pivots)


def rank(rows, n: int, gf: GF) -> int:
    basis, _ = rref(rows, n, gf)
    return len(basis)


def subspace_distance(u_rows, v_rows, n: int, gf: GF) -> int:
    du = rank(u_rows, n, gf)
    dv = rank(v_rows, n, gf)
    ds = rank(list(u_rows) + list(v_rows), n, gf)
    return 2 * ds - du - dv


def dual_space(rows, n: int, gf: GF):
    """Orthogonal complement under standard coordinate dot product."""
    basis, pivots = rref(rows, n, gf)
    piv_set = set(pivots)
    free_cols = [c for c in range(n) if c not in piv_set]
    neg = gf.neg
    dual = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for row, pc in zip(basis, pivots):
            if row[fc]:
                vec[pc] = neg[row[fc]]
        dual.append(vec)
    d_basis, _ = rref(dual, n, gf)
    return d_basis


def vector_span_set(rows, n: int, gf: GF):
    """Explicit set of all packed vectors in the span of rows (for small subspaces)."""
    basis, _ = rref(rows, n, gf)
    q = gf.q
    add, mul = gf.add, gf.mul
    vecs = [[0] * n]
    for b in basis:
        new_vecs = []
        for v in vecs:
            new_vecs.append(v)
            for c in range(1, q):
                new_vecs.append([add[vi][mul[c][bi]] for vi, bi in zip(v, b)])
        vecs = new_vecs
    return {gf.pack(v) for v in vecs}


def all_projective_points(n: int, gf: GF):
    """All normalized projective points in F_q^n (first nonzero entry == 1)."""
    q = gf.q
    pts = []
    for first in range(n):
        rest = n - 1 - first
        for mask in range(q ** rest):
            vec = [0] * n
            vec[first] = 1
            x = mask
            for j in range(first + 1, n):
                vec[j] = x % q
                x //= q
            pts.append(tuple(vec))
    return pts


def all_subspaces_codim1(basis, n: int, gf: GF):
    """Return canonical RREF of every (k-1)-subspace of the k-space spanned by basis."""
    k = len(basis)
    if k == 0:
        return []
    if k == 1:
        return [()]
    q = gf.q
    add, mul = gf.add, gf.mul
    # Each hyperplane is kernel of a normalized linear form f in (F_q^k)^*
    forms = all_projective_points(k, gf)
    res = []
    for f in forms:
        # Find first nonzero index p in f (it is 1)
        p = f.index(1)
        h_rows = []
        for i in range(k):
            if i == p:
                continue
            # basis[i] - f[i] * basis[p]
            fi = f[i]
            if fi == 0:
                h_rows.append(basis[i])
            else:
                nf = gf.neg[fi]
                h_rows.append([add[basis[i][j]][mul[nf][basis[p][j]]] for j in range(n)])
        rb, _ = rref(h_rows, n, gf)
        assert len(rb) == k - 1
        res.append(rb)
    return res


if __name__ == "__main__":
    for q in (2, 3, 4, 5, 7, 8, 9):
        gf = get_gf(q)
        # Test a degree-3 irreducible for each q
        found = None
        for poly in range(1, q ** 3):
            mod = [gf.neg[c] for c in gf.unpack(poly, 3)] + [1]
            if is_irreducible(mod, gf):
                found = poly
                break
        ef = ExtField(gf, 3, found)
        # Spot-check inverse
        a = ef.unpack(q + 1)
        ai = ef.inv_vec(a)
        assert ef.mul_vec(a, ai) == [1, 0, 0]
        print(f"GF({q}) OK; sample deg-3 poly={found}, Tr(1)={ef.trace(1)}")
    print("ALL SELF-TESTS PASSED")
