#!/usr/bin/env python3
"""transfam.py -- groups H = <sigma, tau_v> for orbit_ils on mixed F2^m x F3^n (or pure q-ary with q=3).

sigma = (binary coordinate permutation) x (ternary coordinate permutation), built from cycle types;
tau_v = add the sigma-invariant ternary vector v (v constant on every ternary cycle).  sigma and tau_v commute,
so |H| = ord(sigma) * (3 if v != 0 else 1).  Filters: every nontrivial power of sigma moves >= d coordinates,
wt(v) >= d, ord(sigma) <= maxord.  v choices per sigma: 0, all-ones, and up to NV further invariant classes
(chosen with random.Random(seed), never the clock).

usage: transfam.py m n d maxsize lb OUTDIR seed [--maxord 12] [--nv 3] [--maxbc 2] [--maxtc 3]
writes OUTDIR/spec_<name>.txt and prints one job line per group: "<name> <specfile>"
"""
import sys, os, random, itertools, math, argparse

def cycle_types(k, maxc):
    """multisets of cycle lengths >= 2, at most maxc cycles, total <= k (as sorted tuples, descending)."""
    out = [()]
    def rec(rem, maxlen, cur):
        for L in range(min(rem, maxlen), 1, -1):
            nxt = cur + (L,)
            out.append(nxt)
            if len(nxt) < maxc:
                rec(rem - L, L, nxt)
    rec(k, k, ())
    return out

def lcm(a, b): return a * b // math.gcd(a, b)

def order(ct):
    o = 1
    for L in ct: o = lcm(o, L)
    return o

def moved_ok(bct, tct, d):
    o = order(bct + tct)
    for i in range(1, o):
        mv = sum(L for L in bct + tct if i % L != 0)
        if mv < d: return False
    return True

def perm_from(ct, k, off):
    p = list(range(k)); pos = 0; cyc = []
    for L in ct:
        idx = list(range(pos, pos + L))
        for j in range(L): p[idx[j]] = idx[(j + 1) % L]
        cyc.append(idx); pos += L
    for j in range(pos, k): cyc.append([j])
    return [x + off for x in p], cyc

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("n", type=int); ap.add_argument("d", type=int)
    ap.add_argument("maxsize", type=int); ap.add_argument("lb", type=int)
    ap.add_argument("outdir"); ap.add_argument("seed", type=int)
    ap.add_argument("--maxord", type=int, default=12); ap.add_argument("--nv", type=int, default=3)
    ap.add_argument("--maxbc", type=int, default=2); ap.add_argument("--maxtc", type=int, default=3)
    ap.add_argument("--np", type=int, default=0, help="also emit up to NP groups with two independent translations (q=3 only)")
    ap.add_argument("--nu", type=int, default=0, help="binary translations: also try up to NU sigma-invariant u with wt(u) >= d")
    ap.add_argument("--fn", type=int, default=0, help="1: emit only groups with an extra generator (flip all binary, negate all ternary)")
    ap.add_argument("--q", type=int, default=3, help="alphabet of the non-binary part (3, 4 or 5); q!=3 needs m=0")
    a = ap.parse_args()
    m, n, d = a.m, a.n, a.d
    rng = random.Random(a.seed)
    os.makedirs(a.outdir, exist_ok=True)
    q = a.q
    assert q == 3 or m == 0
    alph = ("2^%d,3^%d" % (m, n)) if m > 0 else ("%d^%d" % (q, n))
    ident = "".join(map(str, range(q)))
    def addmap(x):  # translation by symbol x: Z_q for q=3,5; F4 additive (labels as 2-bit vectors, XOR) for q=4
        if q == 4: return "".join(str(s ^ x) for s in range(4))
        return "".join(str((s + x) % q) for s in range(q))
    L = m + n
    bcts = cycle_types(m, a.maxbc) if m > 0 else [()]
    tcts = cycle_types(n, a.maxtc)
    count = 0
    for bct in bcts:
        for tct in tcts:
            if not bct and not tct: continue
            if order(bct + tct) > a.maxord: continue
            if not moved_ok(bct, tct, d): continue
            pb, bcyc = perm_from(bct, m, 0)
            pt, tcyc = perm_from(tct, n, m)
            sigma = pb + pt
            # invariant v classes: one value per ternary cycle; up to scalar (first nonzero = 1)
            nc = len(tcyc)
            vals = []
            if q ** nc <= 4096:
                for t in itertools.product(range(q), repeat=nc):
                    nz = [x for x in t if x]
                    if not nz or (q != 4 and nz[0] != 1): continue
                    vals.append(t)
            else:
                seen = set()
                for _ in range(2000):
                    t = tuple(rng.randrange(q) for _ in range(nc))
                    nz = [x for x in t if x]
                    if not nz: continue
                    if q != 4:
                        inv = pow(nz[0], q - 2, q)
                        t = tuple((inv * x) % q for x in t)
                    seen.add(t)
                vals = sorted(seen)
            def wt(t): return sum(len(c) for c, x in zip(tcyc, t) if x)
            good = [t for t in vals if wt(t) >= d]
            ones = tuple([1] * nc)
            others = [t for t in good if t != ones]
            rng.shuffle(others)
            vlist = [None] + ([ones] if ones in good else []) + others[:a.nv]
            pairs = []
            if a.np and q == 3:
                def vec(t):
                    vv = [0] * n
                    for c, x in zip(tcyc, t):
                        for j in c: vv[j] = x
                    return vv
                cand = good[:]
                rng.shuffle(cand)
                for i1 in range(len(cand)):
                    for i2 in range(i1 + 1, len(cand)):
                        A, B = vec(cand[i1]), vec(cand[i2])
                        ok = True
                        for x in range(3):
                            for y in range(3):
                                if x == 0 and y == 0: continue
                                w = sum(1 for j in range(n) if (x * A[j] + y * B[j]) % 3)
                                if w < d: ok = False
                        if ok: pairs.append((cand[i1], cand[i2]))
                        if len(pairs) >= a.np: break
                    if len(pairs) >= a.np: break
            ulist = [None]
            if a.nu and m >= d:
                ucl = [t for t in itertools.product(range(2), repeat=len(bcyc)) if any(t)]
                ucl = [t for t in ucl if sum(len(c) for c, x in zip(bcyc, t) if x) >= d]
                uones = tuple([1] * len(bcyc))
                rest = [t for t in ucl if t != uones]; rng.shuffle(rest)
                ulist = [None] + ([uones] if uones in ucl else []) + rest[:max(0, a.nu - 1)]
            for v, u in itertools.product(vlist + pairs, ulist):
                name = "b%s_t%s" % ("-".join(map(str, bct)) or "1", "-".join(map(str, tct)) or "1")
                gens = [(sigma, ["01"] * m + [ident] * n)]
                vs = [] if v is None else (list(v) if isinstance(v[0], tuple) else [v])
                for vt in vs:
                    vv = [0] * n
                    for c, x in zip(tcyc, vt):
                        for j in c: vv[j] = x
                    name += "_v" + "".join(map(str, vv))
                    gens.append((list(range(L)), ["01"] * m + [addmap(x) for x in vv]))
                if u is not None:
                    uu = [0] * m
                    for c, x in zip(bcyc, u):
                        for j in c: uu[j] = x
                    name += "_u" + "".join(map(str, uu))
                    gens.append((list(range(L)), [["01", "10"][x] for x in uu] + [ident] * n))
                if a.fn:
                    gens.append((list(range(L)), ["10"] * m + ["021"] * n))
                    name += "_fn"
                spec = os.path.join(a.outdir, "spec_%s.txt" % name)
                with open(spec, "w") as f:
                    f.write("alph %s\nd %d\nmaxsize %d\nH %d\n" % (alph, d, a.maxsize, len(gens)))
                    for p, s in gens:
                        f.write(" ".join(map(str, p)) + " " + " ".join(s) + "\n")
                    f.write("end\n")
                print(name, spec)
                count += 1
    print("# groups:", count, file=sys.stderr)

if __name__ == "__main__":
    main()
