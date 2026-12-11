#!/usr/bin/env python3
"""transfam_tw.py -- twisted (signed) variant of transfam.py, for orbit_ils on F2^m x F3^n.

H = <sigma', tau_v [, tau_u] [, fn]> where sigma' is a coordinate permutation built from cycle types
(as in transfam.py) with sign twists:
  - a twisted ternary k-cycle negates one coordinate per step (negacyclic, order 2k);
  - a twisted binary k-cycle flips one coordinate per step (order 2k);
  - twisted fixed coordinates are negated (ternary) or flipped (binary) by sigma'.
Twist units: every cycle of length >= 2, plus "all binary fixed coords" and "all ternary fixed coords".
Per cycle type: the all-units pattern plus NT-1 random patterns (random.Random(seed), never the clock).
v (ternary translation) is constant on untwisted ternary cycles and 0 on twisted ones; u (binary translation)
is constant on binary cycles.  Filters: order(sigma') <= maxord, every nontrivial power of sigma' moves
(permutes, or for twisted cycles at odd multiples of k, sign-changes) >= d coordinates, wt(v), wt(u) >= d.

usage: transfam_tw.py m n d maxsize lb OUTDIR seed [--maxord 24] [--nv 2] [--maxbc 2] [--maxtc 3] [--nt 4]
                      [--nu 0] [--fn 0]
writes OUTDIR/spec_<name>.txt; prints "<name> <specfile>" per group.
name: b<bct>_t<tct>_w<twisted-unit indices>[_v...][_u...][_fn]
"""
import sys, os, random, itertools, argparse
from transfam import cycle_types, lcm, perm_from

TADD = ["012", "120", "201"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("n", type=int); ap.add_argument("d", type=int)
    ap.add_argument("maxsize", type=int); ap.add_argument("lb", type=int)
    ap.add_argument("outdir"); ap.add_argument("seed", type=int)
    ap.add_argument("--maxord", type=int, default=24); ap.add_argument("--nv", type=int, default=2)
    ap.add_argument("--maxbc", type=int, default=2); ap.add_argument("--maxtc", type=int, default=3)
    ap.add_argument("--nt", type=int, default=4)
    ap.add_argument("--nu", type=int, default=0); ap.add_argument("--fn", type=int, default=0)
    ap.add_argument("--tt", type=int, default=0, help="1: also translation twists (+1 per step) on ternary cycles of length divisible by 3, order 3k")
    a = ap.parse_args()
    m, n, d = a.m, a.n, a.d
    rng = random.Random(a.seed)
    os.makedirs(a.outdir, exist_ok=True)
    alph = ("2^%d,3^%d" % (m, n)) if m > 0 else ("3^%d" % n)
    L = m + n
    bcts = cycle_types(m, a.maxbc) if m > 0 else [()]
    tcts = cycle_types(n, a.maxtc)
    count = 0
    for bct in bcts:
        for tct in tcts:
            pb, bcyc = perm_from(bct, m, 0)
            pt, tcyc = perm_from(tct, n, m)
            sigma = pb + pt
            units = [("b", [c]) for c in bcyc if len(c) >= 2] + [("t", [c]) for c in tcyc if len(c) >= 2]
            bf = [c for c in bcyc if len(c) == 1]
            tfx = [c for c in tcyc if len(c) == 1]
            if bf: units.append(("b", bf))
            if tfx: units.append(("t", tfx))
            if a.tt:
                units += [("T", [c]) for c in tcyc if len(c) >= 3 and len(c) % 3 == 0]
            nu_ = len(units)
            if nu_ == 0: continue
            allp = tuple(range(nu_))
            def clash(p):  # a cycle cannot carry both a sign twist and a translation twist
                ks = [units[i][1][0][0] for i in p if units[i][0] == "T"]
                return any(units[i][0] == "t" and units[i][1][0][0] in ks and len(units[i][1]) == 1 and len(units[i][1][0]) >= 3 for i in p)
            subs = [s for r in range(1, nu_ + 1) for s in itertools.combinations(range(nu_), r) if s != allp and not clash(s)]
            rng.shuffle(subs)
            pats = ([allp] if not clash(allp) else []) + subs[:max(0, a.nt - (0 if clash(allp) else 1))]
            if a.tt:   # make sure translation-twist patterns get tried: all T units alone, and with all sign units on the rest
                tun = tuple(i for i in range(nu_) if units[i][0] == "T")
                if tun and tun not in pats: pats.append(tun)
            for pat in pats:
                twb, twt, twT = set(), set(), set()
                for ui in pat:
                    kind, cs = units[ui]
                    for c in cs:
                        {"b": twb, "t": twt, "T": twT}[kind].add(c[0])
                # tw factor: 1 untwisted, 2 sign/flip twist, 3 translation twist
                cyc_all = [(c, 2 if c[0] in twb else 1) for c in bcyc] + \
                          [(c, 3 if c[0] in twT else (2 if c[0] in twt else 1)) for c in tcyc]
                o = 1
                for c, tw in cyc_all:
                    o = lcm(o, tw * len(c))
                if o == 1 or o > a.maxord: continue
                ok = True
                for i in range(1, o):
                    mv = 0
                    for c, tw in cyc_all:
                        k = len(c)
                        if i % k: mv += k
                        elif tw > 1 and (i // k) % tw: mv += k
                    if mv < d:
                        ok = False; break
                if not ok: continue
                smap = ["01"] * m + ["012"] * n
                for c in bcyc:            # cycle indices are local to the binary part
                    if c[0] in twb: smap[c[-1]] = "10"
                for c in tcyc:            # local to the ternary part: global index m + j
                    if c[0] in twt: smap[m + c[-1]] = "021"
                    if c[0] in twT: smap[m + c[-1]] = "120"
                # ternary translations: constant on untwisted ternary cycles, 0 on twisted ones
                free = [i for i, c in enumerate(tcyc) if c[0] not in twt and c[0] not in twT]
                vals = []
                if free and 3 ** len(free) <= 4096:
                    for t in itertools.product(range(3), repeat=len(free)):
                        nz = [x for x in t if x]
                        if nz and nz[0] == 1: vals.append(t)
                elif free:
                    seen = set()
                    for _ in range(2000):
                        t = tuple(rng.randrange(3) for _ in free)
                        nz = [x for x in t if x]
                        if not nz: continue
                        if nz[0] == 2: t = tuple((2 * x) % 3 for x in t)
                        seen.add(t)
                    vals = sorted(seen)

                def vvec(t):
                    vv = [0] * n
                    for i, x in zip(free, t):
                        for j in tcyc[i]: vv[j] = x
                    return vv
                good = [t for t in vals if sum(1 for x in vvec(t) if x) >= d]
                ones = tuple([1] * len(free))
                others = [t for t in good if t != ones]
                rng.shuffle(others)
                vlist = [None] + ([ones] if ones in good else []) + others[:max(0, a.nv - 1)]
                ulist = [None]
                if a.nu and m >= d:
                    ucl = [t for t in itertools.product(range(2), repeat=len(bcyc)) if any(t)]
                    ucl = [t for t in ucl if sum(len(c) for c, x in zip(bcyc, t) if x) >= d]
                    uones = tuple([1] * len(bcyc))
                    rest = [t for t in ucl if t != uones]
                    rng.shuffle(rest)
                    ulist = [None] + ([uones] if uones in ucl else []) + rest[:max(0, a.nu - 1)]
                for v, u in itertools.product(vlist, ulist):
                    name = "b%s_t%s_w%s" % ("-".join(map(str, bct)) or "1", "-".join(map(str, tct)) or "1",
                                            "".join(("T" if units[i][0] == "T" else "") + str(i) for i in pat))
                    gens = [(sigma, smap)]
                    if v is not None:
                        vv = vvec(v)
                        name += "_v" + "".join(map(str, vv))
                        gens.append((list(range(L)), ["01"] * m + [TADD[x] for x in vv]))
                    if u is not None:
                        uu = [0] * m
                        for c, x in zip(bcyc, u):
                            for j in c: uu[j] = x
                        name += "_u" + "".join(map(str, uu))
                        gens.append((list(range(L)), [["01", "10"][x] for x in uu] + ["012"] * n))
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
