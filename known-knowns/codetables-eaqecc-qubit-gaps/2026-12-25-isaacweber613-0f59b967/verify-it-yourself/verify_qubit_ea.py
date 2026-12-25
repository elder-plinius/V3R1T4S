"""Exact checker for qubit EAQECC [[n,k,d;c]]_2 built from a GF(4) classical code C
with Hermitian hull dimension h, via S = phi(C^perp_H) (Brun-Devetak-Hsieh / standard construction).

Definitions checked exactly:
  - GF(4) = GF(2)[w]/(w^2+w+1), elements encoded 0,1,2(w),3(w+1)=w^2.
  - phi(a+b w) = (a | b) in GF(2)^{2n}; symplectic form <(x|z),(x'|z')> = x.z' + z.x' (mod 2).
  - S is a binary matrix of 2(n-kappa) rows and 2n columns (rows are phi of a basis of C^perp_H).
  - rank(S) = s, rank(S Omega S^T) = 2c over GF(2), k_ea = n - s + c.
  - d = minimum symplectic weight of a vector in span(S)^perp not in span(S) cap span(S)^perp,
        by FULL enumeration (Gray code), and independently by full enumeration of the codewords of C.

Usage:
  python verify_qubit_ea.py self-test
  python verify_qubit_ea.py check OBJECT.json
"""
import json, sys

# GF(4)
ADD = [[a ^ b for b in range(4)] for a in range(4)]
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
CONJ = [0, 1, 3, 2]
INV = [0, 1, 3, 2]


def rank_gf4(M):
    M = [list(r) for r in M]
    rows = len(M); cols = len(M[0]) if rows else 0
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = INV[M[r][c]]
        M[r] = [MUL[v][inv] for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [ADD[M[i][j]][MUL[f][M[r][j]]] for j in range(cols)]
        r += 1
    return r


def nullspace_gf4(M, ncols):
    M = [list(r) for r in M]
    rows = len(M)
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, rows) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = INV[M[r][c]]
        M[r] = [MUL[v][inv] for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [ADD[M[i][j]][MUL[f][M[r][j]]] for j in range(ncols)]
        piv.append(c); r += 1
        if r == rows:
            break
    basis = []
    for f in (c for c in range(ncols) if c not in piv):
        v = [0] * ncols
        v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = ADD[0][MUL[M[i][f]][INV[1]]]  # -x = x in char 2
        basis.append(v)
    return basis


def herm_dual_basis(G, n):
    # D = {x : G conj(x)^T = 0} = conj(nullspace(G))
    N = nullspace_gf4(G, n)
    return [[CONJ[v] for v in row] for row in N]


def phi_rows(GFrows, n):
    out = []
    for row in GFrows:
        a = 0; b = 0
        for i, v in enumerate(row):
            if v & 1: a |= 1 << i
            if v & 2: b |= 1 << i
        out.append(a | (b << n))
    return out


def rank_gf2(rows):
    basis = []
    for v in rows:
        x = v
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def symp(u, v, n):
    mask = (1 << n) - 1
    x = u & mask; z = u >> n
    xp = v & mask; zp = v >> n
    return ((x & zp) ^ (z & xp)).bit_count() & 1


def nullspace_gf2(constraints, ncols):
    # constraints: list of packed ints, row space; return basis of orthogonal complement under dot product
    # row-reduce constraint matrix into pivot form
    piv = {}
    for v in constraints:
        x = v
        while x:
            p = x.bit_length() - 1
            if p in piv:
                x ^= piv[p]
            else:
                piv[p] = x
                break
    # back-substitute to RREF
    ps = sorted(piv.keys())
    for i, p in enumerate(ps):
        for q in ps[i + 1:]:
            if (piv[q] >> p) & 1:
                piv[q] ^= piv[p]
    basis = []
    for f in range(ncols):
        if f in piv:
            continue
        v = 1 << f
        for p in ps:
            if (piv[p] >> f) & 1:
                v |= 1 << p
        basis.append(v)
    return basis


def full_min_weight_gf2(basis, n, isotropic_prefix=0):
    """Gray-code enumerate all vectors in span(basis). basis has isotropic_prefix vectors first
    (the isotropic part). Skip vectors whose coefficient bits outside the prefix are all zero
    except the zero vector. Returns (min_weight, count, total)."""
    d = len(basis)
    iso = isotropic_prefix
    mask = (1 << n) - 1
    v = 0
    best = 10 ** 9
    count = 0
    for t in range(1, 1 << d):
        g = t ^ (t >> 1)
        prev = (t - 1) ^ ((t - 1) >> 1)
        diff = g ^ prev
        j = diff.bit_length() - 1
        v ^= basis[j]
        if iso and (g >> iso) == 0:
            continue
        x = v & mask; z = v >> n
        w = (x | z).bit_count()
        if w < best:
            best = w; count = 1
        elif w == best:
            count += 1
    return best, count, (1 << d)


def analyze_GF4(G, n, claimed=None, verbose=True):
    kappa = len(G)
    assert all(len(r) == n for r in G)
    rk = rank_gf4(G)
    if rk != kappa:
        raise ValueError("G rows are not independent over GF(4): rank %d != %d" % (rk, kappa))
    D = herm_dual_basis(G, n)
    S_rows = []
    for drow in D:
        S_rows += phi_rows([drow, [MUL[2][v] for v in drow]], n)
    s = rank_gf2(S_rows)
    assert s == 2 * (n - kappa), (s, 2 * (n - kappa))
    gram = [0] * s
    # Gram matrix over GF(2) on the S rows (use row-reduced basis of S)
    Sb = [x for x in S_rows]
    # gram rows as bitmasks over s coordinates
    gr = []
    for i in range(s):
        row = 0
        for j in range(s):
            if symp(Sb[i], Sb[j], n):
                row |= 1 << j
        gr.append(row)
    rank_gram = rank_gf2(gr)
    assert rank_gram % 2 == 0
    c = rank_gram // 2
    k_ea = n - s + c
    # orthogonal complement of S under symplectic form: constraint vector for v is (z | x) if row=(x|z)
    mask = (1 << n) - 1
    constraints = []
    for row in Sb:
        x = row & mask; z = row >> n
        constraints.append(z | (x << n))
    perp = nullspace_gf2(constraints, 2 * n)
    assert len(perp) == 2 * n - s
    # isotropic part I = span(S) cap span(S)^perp = radical of the symplectic Gram form on S:
    # basis = ambient vectors obtained from the kernel of the s x s Gram matrix over GF(2).
    gram_coef = nullspace_gf2(gr, s)
    Ib = []
    for a in gram_coef:
        v = 0
        for j in range(s):
            if (a >> j) & 1:
                v ^= Sb[j]
        x = v
        for b in Ib:
            x = min(x, x ^ b)
        if x:
            # keep the reduced vector itself in the basis (same span as the raw radical vectors)
            Ib.append(x); Ib.sort(reverse=True)
    # every radical vector must be in perp
    assert all((sum(((c & v).bit_count() & 1) for c in constraints) % 2) == 0 for v in Ib)
    assert len(Ib) == s - rank_gram, (len(Ib), s, rank_gram)
    # basis for perp with isotropic basis vectors first, then independent completion
    rest = []
    for v in perp:
        x = v
        for b in Ib + rest:
            x = min(x, x ^ b)
        if x:
            rest.append(x)
    pbasis = Ib + rest
    assert rank_gf2(pbasis) == len(perp)
    dim_iso = len(Ib)
    d_perp, cnt_perp, total_perp = full_min_weight_gf2(pbasis, n, isotropic_prefix=dim_iso)
    # independent enumeration over classical code C: basis phi(G rows) and phi(w*G rows)
    Crows = []
    for row in G:
        Crows.append(phi_rows([row], n)[0])
        Crows.append(phi_rows([[MUL[2][v] for v in row]], n)[0])
    assert rank_gf2(Crows) == 2 * kappa
    d_C, cnt_C, total_C = full_min_weight_gf2(Crows, n, isotropic_prefix=0)
    res = dict(n=n, kappa=kappa, s=s, c=c, k=k_ea, d_perp=d_perp, count_perp=cnt_perp,
               total_perp=total_perp, dim_iso=dim_iso, d_C=d_C, count_C=cnt_C, total_C=total_C,
               agree=(d_perp == d_C))
    if verbose:
        print(json.dumps(res))
    return res, S_rows


def check_object(path):
    o = json.load(open(path))
    n = o["n"]; G = [[int(v) for v in row] for row in o["G"]]
    res, S_rows = analyze_GF4(G, n, verbose=False)
    print("computed:", json.dumps(res))
    ok = True
    if (res["n"], res["k"], res["c"]) != (o["n"], o["k"], o["c"]):
        print("FAIL: (n,k,c) mismatch claimed", (o["n"], o["k"], o["c"]))
        ok = False
    if not res["agree"]:
        print("FAIL: two enumerations disagree", res["d_perp"], res["d_C"])
        ok = False
    if res["d_perp"] != o["d"]:
        print("FAIL: d mismatch claimed", o["d"], "computed", res["d_perp"])
        ok = False
    # verify saved S equals phi(C^perp_H) rowspace
    if "S" in o:
        Ssaved = []
        for row in o["S"]:
            v = 0
            for i, b in enumerate(row):
                if int(b) & 1: v |= 1 << i
            Ssaved.append(v)
        if rank_gf2(Ssaved) != res["s"] or rank_gf2(S_rows + Ssaved) != res["s"]:
            print("FAIL: saved S rowspace differs from phi(C^perp_H)")
            ok = False
        else:
            print("saved S rowspace matches phi(C^perp_H); rank(S) =", res["s"])
    print("CHECK:", "PASS" if ok else "FAIL")
    print("d=%d count=%d enumerated=%d vectors (2^%d); classical C enumeration: d=%d count=%d enumerated=%d (4^%d)" %
          (res["d_perp"], res["count_perp"], res["total_perp"], res["s"] and (2 * n - res["s"]),
           res["d_C"], res["count_C"], res["total_C"], res["kappa"]))
    return ok


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "self-test":
        print("known good: repetition [3,1,3]_4 over GF(4), hull 0 -> [[3,1,3;2]]_2")
        r, _ = analyze_GF4([[1, 1, 1]], 3)
        assert (r["k"], r["c"], r["d_perp"], r["d_C"], r["agree"]) == (1, 2, 3, 3, True)
        r2, _ = analyze_GF4([[1, 1, 1, 1, 1]], 5)
        print("known good 2: [5,1,5]_4 ->", (r2["k"], r2["c"], r2["d_perp"]))
        assert (r2["k"], r2["c"], r2["d_perp"]) == (1, 4, 5)
        print("known bad 1: [3,1] code [1,1,0] has hull dimension 1, so claimed k=1,c=2 must be rejected")
        rb, _ = analyze_GF4([[1, 1, 0]], 3)
        print("  computed:", (rb["k"], rb["c"], rb["d_perp"]))
        assert (rb["k"], rb["c"]) == (0, 1)
        print("known bad 2: wrong distance claim 4 for [5,1,5] must be rejected")
        assert r2["d_perp"] != 4
        print("SELF-TEST PASS")
    elif len(sys.argv) >= 3 and sys.argv[1] == "check":
        sys.exit(0 if check_object(sys.argv[2]) else 1)
    else:
        print("usage: verify_qubit_ea.py self-test | check OBJECT.json")
