#!/usr/bin/env python3
"""
ref_small.py -- naive small-n reference implementation for CRIM
(Column-Row Impartial Merge), used to validate solver_b (C).

This reference deliberately uses the "naive" scheme:
  * representation: partitions as DESCENDING tuples (l1 >= l2 >= ... >= lr >= 1)
  * enumeration: plain descending-lex recursive generator
  * memo: python dict keyed by the tuple, direct move generation

Game rules (verbatim from the task / arXiv:2606.16828v1 definitions):
  * row move:    remove the i-th part (i = 1..r)
  * column move: column j in 1..l1 decrements every part >= j by 1, drops zero parts
    (equivalently: conjugate, row-move, conjugate back; NOT Chomp)
  * [] is terminal; normal play; G([]) = 0; G = mex over one-move children.

Modes:
  calib                     : G map up to n=35; print the six "printed Grundy value"
                              calibration positions; a rule-variant study table;
                              mini Prop-10 / Thm-11 scans under the verbatim rules.
  ref N OUTFILE             : full statistics for n = 0..N as JSON lines -> OUTFILE
                              (also dumps G map to OUTFILE + ".gdump").
  compare CDUMP CSTATS N    : compare solver_b small-mode dump+stats against this
                              reference for n = 0..N; print the comparison report
                              (this output is small_n_comparison.txt).
"""

import json
import sys

FNV_BASIS = 14695981039346656037
FNV_PRIME = 1099511628211
MASK = (1 << 64) - 1

# A000041 for n = 0..75 (anchor values; ref only needs up to ~40)
A000041 = [
    1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77, 101, 135, 176, 231, 297, 385,
    490, 627, 792, 1002, 1255, 1575, 1958, 2436, 3010, 3718, 4565, 5604, 6842,
    8349, 10143, 12310, 14883, 17977, 21637, 26015, 31185, 37338, 44583, 53174,
    63261, 75175, 89134, 105558, 124754, 147273, 173525, 204226, 239943, 281589,
    329931, 386155, 451276, 526823, 614154, 715220, 831820, 966467, 1121505,
    1300156, 1505499, 1741630, 2012558, 2323520, 2679689, 3087735, 3554345,
    4087968, 4697205, 5392783, 6185689, 7089500, 8118264,
]


def gen_parts(n, cap=None):
    """All partitions of n as descending tuples (naive descending-lex order)."""
    if cap is None:
        cap = n
    if n == 0:
        yield ()
        return
    for first in range(min(cap, n), 0, -1):
        for rest in gen_parts(n - first, first):
            yield (first,) + rest


def moves(lam):
    """One-move children, verbatim rules (row = remove a part, column = decrement
    every part >= j and drop zeros). Returns a set of descending tuples."""
    out = set()
    r = len(lam)
    for i in range(r):
        out.add(lam[:i] + lam[i + 1:])
    l1 = lam[0] if lam else 0
    for j in range(1, l1 + 1):
        new = tuple((x - 1 if x >= j else x) for x in lam)
        out.add(tuple(x for x in new if x > 0))
    return out


def compute_g_map(N):
    """G for every partition of size <= N, bottom-up by size (dict keyed by tuple)."""
    G = {(): 0}
    for n in range(1, N + 1):
        for lam in gen_parts(n):
            ch = set()
            for m in moves(lam):
                ch.add(G[m])
            g = 0
            while g in ch:
                g += 1
            G[lam] = g
    return G


def fnv_tuple(lam):
    """FNV1a64 over the descending parts joined by commas, e.g. '5,3,2,2,1,1'."""
    s = ",".join(str(x) for x in lam).encode()
    h = FNV_BASIS
    for b in s:
        h ^= b
        h = (h * FNV_PRIME) & MASK
    return h


def conjugate(lam):
    if not lam:
        return ()
    return tuple(sum(1 for x in lam if x >= k) for k in range(1, lam[0] + 1))


def is_thick_hook(lam):
    """[c^a, b^(len-a)] with a >= 2, len-a >= 1, c > b >= 2 (descending tuple)."""
    ln = len(lam)
    if ln < 3:
        return False
    b = lam[-1]
    if b < 2:
        return False
    c = lam[0]
    if c <= b:
        return False
    a = 1
    while a < ln and lam[a] == c:
        a += 1
    if a < 2:
        return False
    return all(x == b for x in lam[a:])


def peel(lam, selfconj):
    """Odd-hooks peel reading (base case lambda == [1]; [] is NOT peelable).
    selfconj=True additionally requires r == c at every level (reading b)."""
    cur = list(lam)
    while True:
        if len(cur) == 1 and cur[0] == 1:
            return True
        if len(cur) == 0:
            return False
        c, rr = cur[0], len(cur)
        if c % 2 == 0 or rr % 2 == 0:
            return False
        if selfconj and c != rr:
            return False
        nxt = [x - 1 for x in cur[1:] if x > 1]
        if not nxt:
            return False  # mu = [] is not peelable
        cur = nxt


def meld_maps(G, N):
    """Bottom-up meld flags. M1[lam]=1 iff lam is a meld of >= 1 losing thick
    hooks (a single losing thick hook counts); M2[lam]=1 iff lam is a meld of
    >= 2 losing thick hooks."""
    M1 = {(): 0}
    M2 = {(): 0}
    for n in range(1, N + 1):
        for lam in gen_parts(n):
            r = len(lam)
            g = G[lam]
            m2 = 0
            for m in range(1, r):
                if lam[m - 1] > lam[m]:
                    mu1 = lam[m]
                    lp = tuple(x - mu1 for x in lam[:m])
                    if is_thick_hook(lp) and G[lp] == 0 and M1[lam[m:]]:
                        m2 = 1
                        break
            M2[lam] = m2
            M1[lam] = 1 if ((is_thick_hook(lam) and g == 0) or m2) else 0
    return M1, M2


def _pk(t, k):
    """k-th part of tuple t, missing entries = 0 (k is 1-based)."""
    return t[k - 1] if k <= len(t) else 0


def all_stats(N, G, M2):
    """Per-n statistics over all partitions of size n (definitions per the task)."""
    out = []
    for n in range(0, N + 1):
        st = {
            "n": n, "p": A000041[n], "P": 0, "odd_rank_P": 0, "psc": 0, "psc_N": 0,
            "viol_a": 0, "viol_b": 0, "oae": 0, "oae_in_N": 0, "eao_bad": 0,
            "meld2": 0, "meld2_bad": 0, "stack": 0, "stack_bad": 0, "stack_we": 0,
        }
        hist = [0] * (n + 1)
        h = 0
        for lam in gen_parts(n):
            r = len(lam)
            l1 = lam[0] if lam else 0
            g = G[lam]
            h = (h + fnv_tuple(lam) * (g + 1)) & MASK
            dr = abs(r - l1)
            if g == 0:
                st["P"] += 1
                hist[dr] += 1
                if dr & 1:
                    st["odd_rank_P"] += 1
            conj = conjugate(lam)
            K = max(r, len(conj))
            ispsc = all(((_pk(lam, k) ^ _pk(conj, k)) & 1) == 0 for k in range(1, K + 1))
            if ispsc:
                st["psc"] += 1
                if g > 0:
                    st["psc_N"] += 1
                pa = peel(lam, False)
                pb = peel(lam, True)
                if (g > 0) != pa:
                    st["viol_a"] += 1
                if (g > 0) != pb:
                    st["viol_b"] += 1
            isoae = all(((_pk(lam, k) | _pk(conj, k)) & 1) == 0 for k in range(1, K + 1, 2))
            if isoae:
                st["oae"] += 1
                if g > 0:
                    st["oae_in_N"] += 1
            iseao = all(((_pk(lam, k) & 1) and (_pk(conj, k) & 1)) for k in range(2, K + 1, 2))
            if iseao and l1 > 1 and r > 1:
                if (g == 0) != ((r - l1) % 2 == 0):
                    st["eao_bad"] += 1
            if M2.get(lam, 0):
                st["meld2"] += 1
                if g != 0:
                    st["meld2_bad"] += 1
            if r >= 2 and l1 >= 2:
                k = 0
                while k + 1 < r and lam[k + 1] > 1:
                    k += 1
                hs = l1 + r - 1
                if k >= 1:
                    hook = tuple([l1] + [1] * (r - 1))
                    mu = tuple(x - 1 for x in lam[1:k + 1])
                    if G.get(hook) == 0 and G.get(mu) == 0:
                        st["stack"] += 1
                        if g != 0:
                            st["stack_bad"] += 1
                else:
                    if g == 0:
                        st["stack_we"] += 1
        st["hash"] = h
        st["rank_hist"] = hist if n >= 1 else []
        out.append(st)
    return out


# ---------------------------------------------------------------------------
# rule-variant study (calibration investigation)
# ---------------------------------------------------------------------------

def moves_variant(lam, variant):
    out = set()
    r = len(lam)
    l1 = lam[0] if lam else 0
    if variant == "chomp":
        # pick a cell (i,j); remove all cells (i2>=i, j2>=j)
        for i in range(1, r + 1):
            for j in range(1, lam[i - 1] + 1):
                new = []
                for k2 in range(1, r + 1):
                    if k2 < i:
                        new.append(lam[k2 - 1])
                    elif k2 == i:
                        new.append(j - 1)
                    else:
                        new.append(min(lam[k2 - 1], j - 1))
                out.add(tuple(x for x in new if x > 0))
        return out
    if variant == "v9":
        # "row" move removes ALL parts equal to a value; column standard
        for val in set(lam):
            out.add(tuple(x for x in lam if x != val))
    elif variant == "v6":
        # column move by INDEX: decrement parts with index >= j (j = 1..r)
        for j in range(1, r + 1):
            new = tuple((x - 1 if k2 >= j else x) for k2, x in enumerate(lam, 1))
            out.add(tuple(x for x in new if x > 0))
        for i in range(r):
            out.add(lam[:i] + lam[i + 1:])
        return out
    elif variant == "v4":
        # truncate: keep only parts <= j-1 (drop all columns >= j), j = 1..l1
        for j in range(1, l1 + 1):
            out.add(tuple(x for x in lam if x < j))
        for i in range(r):
            out.add(lam[:i] + lam[i + 1:])
        return out
    else:
        # v1 / v2 / v13 row moves: remove one part
        for i in range(r):
            out.add(lam[:i] + lam[i + 1:])
    for j in range(1, l1 + 1):
        new = tuple((x - 1 if x >= j else x) for x in lam)
        out.add(tuple(x for x in new if x > 0))
    return out


def g_variant_table(positions, variants):
    """G of each position under each variant, memoized recursion per variant."""
    res = {}
    for variant in variants:
        memo = {(): (1 if variant == "v2" else 0)}

        def rec(lam):
            v = memo.get(lam)
            if v is not None:
                return v
            ch = {rec(m) for m in moves_variant(lam, variant)}
            if variant == "v13":
                g = 1
                while g in ch:
                    g += 1
            else:
                g = 0
                while g in ch:
                    g += 1
            memo[lam] = g
            return g

        res[variant] = [rec(p) for p in positions]
    return res


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "calib"

    if mode == "calib":
        N = 35
        G = compute_g_map(N)
        for n in (0, 5, 10, 20, 35):
            got = sum(1 for _ in gen_parts(n))
            assert got == A000041[n], (n, got, A000041[n])
        print("== printed Grundy values (calibration 1) under the verbatim rules ==")
        positions = [
            ("[2,2,1]", (2, 2, 1), 3),
            ("[4,4,3,2,1]", (4, 4, 3, 2, 1), 3),
            ("[3,3,2,1]", (3, 3, 2, 1), 2),
            ("[5,5,4,3,2,1]", (5, 5, 4, 3, 2, 1), 5),
            ("PS_6=[6,6,5,4,3,2,1]", (6, 6, 5, 4, 3, 2, 1), 1),
            ("PS_7=[7,7,6,5,4,3,2,1]", (7, 7, 6, 5, 4, 3, 2, 1), 3),
        ]
        for idx, (name, lam, exp) in enumerate(positions):
            got = G[lam]
            print(f"  G({name}): expected {exp}, computed {got} -> "
                  f"{'PASS' if got == exp else 'FAIL'}")
        print("== variant study: G under alternative rule readings ==")
        variants = ["v1", "v2", "v9", "v6", "v4", "chomp", "v13"]
        print("  variant key: v1=verbatim(G([])=0), v2=verbatim+mex-with-G([])=1,")
        print("    v9=row removes ALL equal parts, v6=column decrement by part index,")
        print("    v4=truncate columns >= j, chomp=Chomp corner removal, v13=mex from 1, G([])=0")
        table = g_variant_table([p[1] for p in positions], variants)
        hdr = "  position".ljust(30) + "".join(v.rjust(8) for v in variants) + "   paper"
        print(hdr)
        for idx, (name, lam, exp) in enumerate(positions):
            row = ("  " + name).ljust(30)
            for v in variants:
                row += str(table[v][idx]).rjust(8)
            row += str(exp).rjust(8)
            print(row)
        print("== mini Prop-10 scan (verbatim rules), a+b <= 35 ==")
        v2 = 0
        for a in range(1, 35):
            for b in range(1, min(a, 35 - a) + 1):
                if (G[(a, b)] == 0) != (a % 2 == 0):
                    v2 += 1
        print(f"  violations: {v2} -> {'PASS' if v2 == 0 else 'FAIL'}")
        print("== mini Thm-11 scan (verbatim rules), a+b+c <= 35, a >= 3 ==")
        v3 = 0
        for a in range(3, 34):
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    if a + b + c > 35:
                        continue
                    expP = (a % 2 == 1 and b % 2 == 1 and (b == 1 or c > 1))
                    if (G[(a, b, c)] == 0) != expP:
                        v3 += 1
        print(f"  violations: {v3} -> {'PASS' if v3 == 0 else 'FAIL'}")
        return

    if mode == "ref":
        N = int(sys.argv[2])
        outfile = sys.argv[3]
        G = compute_g_map(N)
        M1, M2 = meld_maps(G, N)
        stats = all_stats(N, G, M2)
        with open(outfile, "w") as f:
            for st in stats:
                f.write(json.dumps(st) + "\n")
        with open(outfile + ".gdump", "w") as f:
            for lam, g in G.items():
                f.write(f"{sum(lam)}|{g}|{','.join(map(str, lam))}\n")
        print(f"ref: wrote {len(stats)} stat lines and G map to {outfile}(+.gdump)")
        return

    if mode == "compare":
        cdump, cstats, N = sys.argv[2], sys.argv[3], int(sys.argv[4])
        G = compute_g_map(N)
        M1, M2 = meld_maps(G, N)
        stats = all_stats(N, G, M2)

        cref = {}
        with open(cdump) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                n, g, parts = line.split("|")
                lam = tuple(int(x) for x in parts.split(",")) if parts else ()
                assert sum(lam) == int(n)
                cref[lam] = int(g)

        fields = ["p", "P", "odd_rank_P", "psc", "psc_N", "viol_a", "viol_b",
                  "oae", "oae_in_N", "eao_bad", "meld2", "meld2_bad", "stack",
                  "stack_bad", "stack_we", "hash"]
        cstats_list = []
        with open(cstats) as f:
            for line in f:
                line = line.strip()
                if line:
                    cstats_list.append(json.loads(line))

        print("CRIM solver B small-n validation")
        print("  C solver  : solver_b small (ascending parts, ascending-colex enumeration,")
        print("              Q[s][c] perfect-packing rank; rules verbatim)")
        print("  reference : ref_small.py (descending tuples, dict memo, direct move gen)")
        print(f"  scope     : n = 0..{N}")
        print()
        print(f"G map comparison (every partition of every size 0..{N}):")
        ref_keys = set(G)
        cref_keys = set(cref)
        only_ref = ref_keys - cref_keys
        only_c = cref_keys - ref_keys
        mismatch = [(k, G[k], cref[k]) for k in sorted(ref_keys & cref_keys, key=lambda t: (sum(t), t))
                    if G[k] != cref[k]]
        print(f"  partitions in ref: {len(ref_keys)}, in C dump: {len(cref_keys)}")
        print(f"  only in ref: {len(only_ref)}, only in C: {len(only_c)}, G mismatches: {len(mismatch)}")
        for k, gr, gc in mismatch[:20]:
            print(f"    G({','.join(map(str, k))}): ref={gr} C={gc}")
        print()
        print("per-n statistics comparison (all fields incl. hash and rank_hist):")
        all_ok = True
        for st in stats:
            n = st["n"]
            c = cstats_list[n]
            bad = []
            for fld in fields:
                if st[fld] != c[fld]:
                    bad.append(f"{fld}: ref={st[fld]} C={c[fld]}")
            if st["rank_hist"] != c["rank_hist"]:
                bad.append(f"rank_hist: ref={st['rank_hist']} C={c['rank_hist']}")
            status = "OK" if not bad else "MISMATCH"
            if bad:
                all_ok = False
            print(f"  n={n:3d}: {status}" + ("" if not bad else "  [" + "; ".join(bad) + "]"))
        print()
        print("reference self-checks:")
        for n in range(0, N + 1):
            cnt = sum(1 for _ in gen_parts(n))
            assert cnt == A000041[n]
        print(f"  p(n) = A000041 for all n <= {N}: PASS")
        v2 = sum(1 for a in range(1, N + 1) for b in range(1, min(a, N - a) + 1)
                 if (G[(a, b)] == 0) != (a % 2 == 0))
        print(f"  mini Prop-10 scan (a+b <= {N}): {v2} violations")
        v3 = 0
        for a in range(3, N - 1):
            for b in range(1, a + 1):
                for c in range(1, b + 1):
                    if a + b + c > N:
                        continue
                    expP = (a % 2 == 1 and b % 2 == 1 and (b == 1 or c > 1))
                    if (G[(a, b, c)] == 0) != expP:
                        v3 += 1
        print(f"  mini Thm-11 scan (a+b+c <= {N}, a >= 3): {v3} violations")
        print()
        print("printed Grundy values (calibration 1) under verbatim rules (reference):")
        for name, lam, exp in [
            ("[2,2,1]", (2, 2, 1), 3), ("[4,4,3,2,1]", (4, 4, 3, 2, 1), 3),
            ("[3,3,2,1]", (3, 3, 2, 1), 2), ("[5,5,4,3,2,1]", (5, 5, 4, 3, 2, 1), 5),
            ("PS_6=[6,6,5,4,3,2,1]", (6, 6, 5, 4, 3, 2, 1), 1),
            ("PS_7=[7,7,6,5,4,3,2,1]", (7, 7, 6, 5, 4, 3, 2, 1), 3),
        ]:
            got = G.get(lam)
            if got is not None:
                print(f"  G({name}): expected {exp}, computed {got} -> "
                      f"{'PASS' if got == exp else 'FAIL'}")
        print()
        gm_ok = (not only_ref and not only_c and not mismatch)
        print("RESULT: " + ("PASS - full G maps and all statistics agree for n = 0..%d" % N
                            if (gm_ok and all_ok) else "FAIL - differences listed above"))
        return

    print("unknown mode", file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
