#!/usr/bin/env python3
# Line groups for pure q-ary codes (Q = 3, 4, 5): subgroups of PGL(2,q) on the projective line (n = q+1) or of
# AGL(1,q) with Frobenius (n = q), q in {4,5,7,8,9,11,13,16}, permuting the n coordinates; TW=1 adds multiplier
# twists (each coordinate scaled by a power of a generator of GF(Q)*, symbol 0 fixed), kept when the twisted group has
# order |H| and some non-identity element fixes a coordinate while scaling it. Subgroups <g> or <g,h> from
# random.Random(seed), deduplicated by (order, orbit lengths, element cycle types). Symbols for Q=4: 0,1,2=w,3=w^2.
# Optional 9th argument M (Q=3 only): M binary coordinates in front, fixed by the group; each group is also written
# with the central element 'flip every binary, negate every ternary' added (_z).
# Optional 10th argument BIN=1 (needs M >= 1): instead of _z, couple the binary coordinates through a homomorphism
# phi: H -> Z2 (an index-2 subgroup K); generators outside K also apply beta = flip all binaries (_bf), flip the first
# binary (_b1) or swap the first two binaries (_bs). Groups with no index-2 subgroup are skipped.
# usage: mk_pslq.py Q n d lb maxsub seed OUTDIR TW [M [BIN]]      prints "<name> <spec>" lines
import sys, os, random
Q, n, d, lb, maxsub, seed = map(int, sys.argv[1:7]); out = sys.argv[7]; TW = int(sys.argv[8]); M = int(sys.argv[9]) if len(sys.argv) > 9 else 0; BIN = int(sys.argv[10]) if len(sys.argv) > 10 else 0
rng = random.Random(seed)
FIELDS = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1]), 16: (2, [1, 1, 0, 0, 1]),
          5: (5, None), 7: (7, None), 11: (11, None), 13: (13, None)}
def field(q):
    p, poly = FIELDS[q]
    if poly is None: return p, (lambda a, b: (a + b) % p), (lambda a, b: a * b % p)
    k = len(poly) - 1
    tov = lambda a: [a // p**i % p for i in range(k)]; fromv = lambda v: sum(c * p**i for i, c in enumerate(v))
    def add(a, b): return fromv([(x + y) % p for x, y in zip(tov(a), tov(b))])
    def mul(a, b):
        x, y = tov(a), tov(b); r = [0] * (2 * k - 1)
        for i in range(k):
            for j in range(k): r[i + j] = (r[i + j] + x[i] * y[j]) % p
        for t in range(2 * k - 2, k - 1, -1):
            c = r[t]
            if c:
                for i in range(k + 1): r[t - k + i] = (r[t - k + i] - c * poly[i]) % p
        return fromv(r[:k])
    return p, add, mul
def full_groups():
    res = []
    for q in FIELDS:
        if q + 1 != n and q != n: continue
        p, add, mul = field(q)
        inv = {a: b for a in range(1, q) for b in range(1, q) if mul(a, b) == 1}
        neg = {a: next(b for b in range(q) if add(a, b) == 0) for a in range(q)}
        def frob(x):
            r = 1
            for _ in range(p): r = mul(r, x)
            return r if x else 0
        prim = next(a for a in range(2, q) if len({1} | {pow_(a, e, mul) for e in range(1, q)}) == q - 1) if q > 2 else 1
        if q + 1 == n:
            def mob(a, b, c, dd):
                img = []
                for x in range(q + 1):
                    num, den = (a, c) if x == q else (add(mul(a, x), b), add(mul(c, x), dd))
                    img.append(q if den == 0 else (mul(num, inv[den]) if num else 0))
                return tuple(img)
            gens = [mob(1, 1, 0, 1), mob(prim, 0, 0, 1), mob(0, neg[1], 1, 0)]
            if p != q: gens.append(tuple([frob(x) if x < q else q for x in range(q + 1)]))
            res.append(('pgl%d' % q, gens, [comp(mob(1, 1, 0, 1), mob(mul(prim, prim), 0, 0, 1)), mob(0, neg[1], 1, 0)]))
        if q == n:
            gens = [tuple(add(x, 1) for x in range(q)), tuple(mul(prim, x) for x in range(q))]
            if p != q: gens.append(tuple(frob(x) for x in range(q)))
            res.append(('agl%d' % q, gens, None))
    return res
def pow_(a, e, mul):
    r = 1
    for _ in range(e): r = mul(r, a)
    return r
def closure(gens):
    e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = tuple(g[x[i]] for i in range(n))
                if y not in G: G.add(y); nf.append(y)
        fr = nf
    return G
K = Q - 1
def tclosure(gens, exps, cap):
    e = (tuple(range(n)), tuple([0] * n)); G = {e}; fr = [e]
    while fr:
        nf = []
        for (pa, ea) in fr:
            for pb, eb in zip(gens, exps):
                c = (tuple(pb[pa[j]] for j in range(n)), tuple((eb[pa[j]] + ea[j]) % K for j in range(n)))
                if c not in G:
                    G.add(c); nf.append(c)
                    if len(G) > cap: return None
        fr = nf
    return G
def ctype(g):
    seen = [0] * n; t = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = 1; j = g[j]; l += 1
            t.append(l)
    return tuple(sorted(t))
def orbits(G):
    seen = set(); o = []
    for i in range(n):
        if i not in seen:
            orb = {g[i] for g in G}; seen |= orb; o.append(len(orb))
    return tuple(sorted(o))
def comp(a, b): return tuple(a[b[j]] for j in range(n))          # a after b
def inv_(a):
    r = [0] * n
    for j in range(n): r[a[j]] = j
    return tuple(r)
def homs_to_ZK(S):
    """all homomorphisms chi: S -> Z_K (S a list of permutations, a group), as dicts; brute force on a greedy
    generating set, checked on every product."""
    S = list(S); e = tuple(range(n)); gens = []; span = {e}
    for x in S:
        if x not in span:
            gens.append(x); span = closure(gens)
        if len(span) == len(S): break
    res = []
    import itertools
    for imgs in itertools.product(range(K), repeat=len(gens)):
        val = {e: 0}; fr = [e]; ok = True
        while fr and ok:
            nf = []
            for x in fr:
                for g, v in zip(gens, imgs):
                    y = comp(g, x); w = (val[x] + v) % K
                    if y in val:
                        if val[y] != w: ok = False; break
                    else: val[y] = w; nf.append(y)
                if not ok: break
            fr = nf
        if ok: res.append(val)
    return res
def induced_twist(sub, H):
    """multiplier exponents for the generators in sub, induced orbit by orbit from a random hom Stab(base) -> Z_K;
    None if every hom is trivial on every orbit."""
    H = list(H); exps = [[0] * n for _ in sub]; nontriv = False; seen = set()
    for b in range(n):
        if b in seen: continue
        orb = sorted({h[b] for h in H}); seen |= set(orb)
        stab = [h for h in H if h[b] == b]
        hs = homs_to_ZK(stab); nt = [c for c in hs if any(c.values())]
        if not nt: continue
        chi = rng.choice(nt); nontriv = True
        t = {}
        for h in H:
            if h[b] not in t: t[h[b]] = h
        for gi, g in enumerate(sub):
            for i in orb:
                st = comp(inv_(t[g[i]]), comp(g, t[i]))   # in Stab(b)
                exps[gi][i] = chi[st]
    if not nontriv: return None
    S = tclosure(sub, exps, len(H))
    if S is None: raise SystemExit('induced twist is not a homomorphism: bug')
    return exps
def gf2_twists(sub, H):
    """K=2 only: all sign twists of the generators in sub (up to the solution space) such that the twisted group maps
    onto H with kernel inside {I,-I}. BFS over H builds, for every element, its sign vector as GF(2)-linear forms in
    the unknown generator signs; each non-tree edge must give a sign difference that is constant over coordinates.
    Returns a random non-trivial solution or None."""
    nu = n * len(sub); e = tuple(range(n))
    form = {e: [0] * n}; fr = [e]; eqs = []
    while fr:
        nf = []
        for x in fr:
            fx = form[x]
            for gi, g in enumerate(sub):
                y = comp(g, x)
                c = [(1 << (gi * n + x[j])) ^ fx[j] for j in range(n)]   # sign at coordinate j of g*x
                if y not in form: form[y] = c; nf.append(y)
                else:
                    dlt = [c[j] ^ form[y][j] for j in range(n)]
                    for j in range(1, n):
                        q = dlt[j] ^ dlt[0]
                        if q: eqs.append(q)
        fr = nf
    # Gaussian elimination: find the solution space of eqs (homogeneous)
    piv = {}
    for q in eqs:
        for b in sorted(piv, reverse=True):
            if q >> b & 1: q ^= piv[b]
        if q:
            b = q.bit_length() - 1
            for bb in list(piv):
                if piv[bb] >> b & 1: piv[bb] ^= q
            piv[b] = q
    free = [b for b in range(nu) if b not in piv]
    for _ in range(64):
        x = 0
        for b in free:
            if rng.random() < 0.5: x |= 1 << b
        for b, q in piv.items():   # pivot bit b = parity of the other bits of q
            if bin(q & x & ~(1 << b)).count('1') % 2: x |= 1 << b
        exps = [[(x >> (gi * n + j)) & 1 for j in range(n)] for gi in range(len(sub))]
        S = tclosure(sub, exps, 2 * len(H))
        if S is None: continue
        mI = (e, tuple([1] * n)) in S
        if mI:
            if any(len({ee[i] for i in range(n) if pp[i] == i}) > 1 for pp, ee in S): return exps
            # non-split: some element squares to -I (e.g. SL(2,q) acting monomially, as on the ternary Golay code)
            if any(comp(pp, pp) == e and all((ee[pp[j]] + ee[j]) % 2 for j in range(n)) for pp, ee in S): return exps
        else:
            if any(pp != e and pp[i] == i and ee[i] for pp, ee in S for i in range(n)): return exps
    return None
def index2(H):
    """an index-2 subgroup of H (set of permutations) containing all squares, or None"""
    H = list(H); sq = closure([comp(h, h) for h in H])
    if len(sq) == len(H): return None
    if 2 * len(sq) == len(H): return sq
    for _ in range(200):
        Kc = closure(list(sq) + [rng.choice(H) for _ in range(rng.randrange(1, 4))])
        if 2 * len(Kc) == len(H): return Kc
    return None
def gfp_twists(sub, H):
    """K prime (2 or 3): multiplier twists solved exactly over GF(K). As gf2_twists, but the kernel may be any group of
    scalars (powers of the generator applied to every coordinate), so non-split twists are found too."""
    nu = n * len(sub); e = tuple(range(n)); zero = (0,) * nu
    def unit(i): v = [0] * nu; v[i] = 1; return tuple(v)
    def addv(a, b): return tuple((x + y) % K for x, y in zip(a, b))
    def subv(a, b): return tuple((x - y) % K for x, y in zip(a, b))
    form = {e: [zero] * n}; fr = [e]; rows = {}
    def reduce(v):
        v = list(v)
        for b in sorted(rows, reverse=True):
            if v[b]:
                c = v[b]; r = rows[b]; v = [(x - c * y) % K for x, y in zip(v, r)]
        return v
    def addeq(v):
        v = reduce(v)
        if any(v):
            b = max(i for i in range(nu) if v[i]); invc = pow(v[b], K - 2, K); v = [(x * invc) % K for x in v]
            for bb in list(rows):
                if rows[bb][b]:
                    c = rows[bb][b]; rows[bb] = [(x - c * y) % K for x, y in zip(rows[bb], v)]
            rows[b] = v
    while fr:
        nf = []
        for x in fr:
            fx = form[x]
            for gi, g in enumerate(sub):
                y = comp(g, x)
                c = [addv(unit(gi * n + x[j]), fx[j]) for j in range(n)]
                if y not in form: form[y] = c; nf.append(y)
                else:
                    dlt = [subv(c[j], form[y][j]) for j in range(n)]
                    for j in range(1, n):
                        q = subv(dlt[j], dlt[0])
                        if any(q): addeq(q)
        fr = nf
    free = [b for b in range(nu) if b not in rows]
    for _ in range(64):
        x = [0] * nu
        for b in free: x[b] = rng.randrange(K)
        for b in sorted(rows):   # x_b = - sum_{i != b} r_i x_i  (rows reduced: r_b = 1, other pivots 0)
            r = rows[b]; x[b] = (-sum(r[i] * x[i] for i in range(nu) if i != b)) % K
        exps = [[x[gi * n + j] for j in range(n)] for gi in range(len(sub))]
        S = tclosure(sub, exps, K * len(H))
        if S is None: continue
        scal = [ee for pp, ee in S if pp == e and any(ee)]
        if not scal:
            if any(pp != e and pp[i] == i and ee[i] for pp, ee in S for i in range(n)): return exps
        else:
            if any(len({ee[i] for i in range(n) if pp[i] == i}) > 1 for pp, ee in S): return exps
            # non-split: some lift of an element of order k has k-th power a non-trivial scalar
            for pp, ee in S:
                if pp == e: continue
                p2, e2, k = pp, list(ee), 1
                while p2 != e:
                    e2 = [(ee[p2[j]] + e2[j]) % K for j in range(n)]; p2 = comp(pp, p2); k += 1
                    if k > 64: break
                if p2 == e:
                    # e2 now holds the exponents of (pp,ee)^(k+1) with an extra factor; recompute cleanly
                    pw, ew = e, [0] * n
                    for _ in range(k): ew = [(ee[pw[j]] + ew[j]) % K for j in range(n)]; pw = comp(pp, pw)
                    if pw == e and any(ew): return exps
    return None
# symbol map for "multiply by generator^e": nonzero symbols listed in log order
LOGORD = {3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 4, 3]}[Q]
def smap(e):
    img = [0] * Q
    for i, s in enumerate(LOGORD): img[s] = LOGORD[(i + e) % K]
    return ''.join(map(str, img))
os.makedirs(out, exist_ok=True)
for fam, gens, pslg in full_groups():
    G = sorted(closure(gens)); sig = set(); kept = 0; tries = 0
    while kept < maxsub and tries < 4000:
        tries += 1
        if tries == 1 and pslg: sub = pslg          # PSL(2,q) itself first
        else:
            g = rng.choice(G); sub = [g] if rng.random() < 0.4 else [g, rng.choice(G)]
        H = closure(sub)
        if len(H) < 3 or len(H) > 1500: continue
        if not TW and min(sum(1 for i in range(n) if h[i] != i) for h in H if h != tuple(range(n))) < d: continue
        s = (len(H), orbits(H), tuple(sorted(ctype(h) for h in H)))
        if s in sig: continue
        sig.add(s); exps = [[0] * n for _ in sub]
        if TW:
            exps = gf2_twists(sub, H) if K == 2 else (gfp_twists(sub, H) if K == 3 else induced_twist(sub, H))
            if exps is None: continue
        if BIN:
            K2 = index2(H)
            if K2 is None: continue
            variants = ['bf', 'b1'] + (['bs'] if M >= 2 else [])
        else:
            variants = ['', 'z'] if M else ['']
        for z in variants:
            name = '%s_o%d_%s%s%s_%d' % (fam, len(H), '-'.join(map(str, orbits(H))), '_tw' if TW else '', ('_' + z) if z else '', kept)
            lines = []
            for h, ex in zip(sub, exps):
                bp = list(range(M)); bm = ['01'] * M
                if z.startswith('b') and h not in K2:
                    if z == 'bf': bm = ['10'] * M
                    elif z == 'b1': bm[0] = '10'
                    elif z == 'bs': bp[0], bp[1] = 1, 0
                lines.append(' '.join(map(str, bp + [M + h[j] for j in range(n)])) + ' ' + ' '.join(bm + [smap(ex[j]) for j in range(n)]))
            if z == 'z': lines.append(' '.join(map(str, range(M + n))) + ' ' + ' '.join(['10'] * M + ['021'] * n))
            sp = os.path.join(out, 'spec_%s.txt' % name)
            with open(sp, 'w') as f:
                f.write('alph %s\nd %d\nmaxsize %d\nH %d\n%s\nend\n' % (('2^%d,%d^%d' % (M, Q, n)) if M else '%d^%d' % (Q, n), d, 10**6, len(lines), '\n'.join(lines)))
            print(name, sp)
        kept += 1
