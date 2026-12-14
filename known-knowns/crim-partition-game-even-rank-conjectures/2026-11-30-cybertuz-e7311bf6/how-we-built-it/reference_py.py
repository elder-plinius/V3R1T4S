#!/usr/bin/env python3
"""Reference implementation of CRIM (normal play) - naive dict-based, for small n.
Independent of solver_a.c: straightforward move generation on plain lists.

Usage: python reference_py.py N out.jsonl
Writes one JSON line per n = 0..N with the same statistic names as solver A
(hash convention identical: FNV1a64 of "a,b,c" decimal tuple * (G+1), summed mod 2^64).
"""
import json, sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
outpath = sys.argv[2] if len(sys.argv) > 2 else "out_ref.jsonl"

FNV_OFF = 14695981039346656037
FNV_PRIME = 1099511628211
MASK = (1 << 64) - 1

def fnv(parts):
    h = FNV_OFF
    s = ",".join(str(p) for p in parts)
    for ch in s.encode():
        h ^= ch
        h = (h * FNV_PRIME) & MASK
    return h

def conjugate(parts):
    if not parts:
        return []
    lam1 = parts[0]
    conj = []
    for k in range(1, lam1 + 1):
        conj.append(sum(1 for p in parts if p >= k))
    return conj

def moves(parts):
    """all legal moves, as tuples"""
    r = len(parts)
    res = set()
    for i in range(r):
        out = parts[:i] + parts[i+1:]
        res.add(tuple(out))
    lam1 = parts[0] if parts else 0
    for j in range(1, lam1 + 1):
        out = []
        for v in parts:
            if v >= j:
                v -= 1
            if v > 0:
                out.append(v)
        res.add(tuple(out))
    return res

# Grundy by size, bottom-up
grundy = {(): 0}
rows = []

def is_psc(parts):
    conj = conjugate(parts)
    K = max(len(parts), len(conj))
    for k in range(1, K + 1):
        a = parts[k-1] if k <= len(parts) else 0
        b = conj[k-1] if k <= len(conj) else 0
        if (a & 1) != (b & 1):
            return False
    return True

def is_oae(parts):
    conj = conjugate(parts)
    K = max(len(parts), len(conj))
    for k in range(1, K + 1, 2):
        a = parts[k-1] if k <= len(parts) else 0
        b = conj[k-1] if k <= len(conj) else 0
        if a % 2 or b % 2:
            return False
    return True

def is_eao(parts):
    conj = conjugate(parts)
    K = max(len(parts), len(conj))
    for k in range(2, K + 1, 2):
        a = parts[k-1] if k <= len(parts) else 0
        b = conj[k-1] if k <= len(conj) else 0
        if a % 2 != 1 or b % 2 != 1:
            return False
    return True

def peel_odd_hooks(parts, require_sc=False):
    parts = list(parts)
    if parts == [1]:
        return True
    if not parts:
        return False
    r = len(parts)
    c = parts[0]
    if c < 2:
        return False
    if r % 2 == 0 or c % 2 == 0:
        return False
    if require_sc and r != c:
        return False
    m = 1
    while m < r and parts[m] > 1:
        m += 1
    k = m - 1
    mu = [parts[1 + i] - 1 for i in range(k)]
    return peel_odd_hooks(mu, require_sc)

def is_thick_hook(parts):
    s = len(parts)
    if s < 3:
        return False
    c, b = parts[0], parts[-1]
    if parts[0] != parts[1]:
        return False
    if c <= b or b < 2:
        return False
    return all(x in (c, b) for x in parts)

def gen_partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for a in range(min(n, maxp), 0, -1):
        for rest in gen_partitions(n - a, a):
            yield (a,) + rest

# n = 0
rows.append({"n": 0, "p": 1, "P": 1, "odd_rank_P": 0, "psc": 1, "psc_N": 0,
             "viol_a": 0, "viol_b": 0, "oae": 1, "oae_in_N": 0, "eao_bad": 0,
             "hash": (FNV_OFF * 1) & MASK, "rank_hist": [1]})

import math
for n in range(1, NMAX + 1):
    P = 0; oddP = 0; psc = 0; pscN = 0; va = 0; vb = 0
    oae = 0; oaeN = 0; eao_bad = 0
    h = 0
    rank_hist = [0] * (n + 1)
    for parts in gen_partitions(n):
        g = 0
        seen = set()
        for mv in moves(list(parts)):
            seen.add(grundy[mv])
        while g in seen:
            g += 1
        grundy[parts] = g
        h = (h + fnv(parts) * (g + 1)) & MASK
        r = len(parts)
        rank = abs(r - parts[0])
        if g == 0:
            P += 1
            if rank % 2:
                oddP += 1
            rank_hist[rank] += 1
        if is_psc(parts):
            psc += 1
            if g > 0:
                pscN += 1
            pa = peel_odd_hooks(parts, False)
            pb = peel_odd_hooks(parts, True)
            if (g > 0) != pa:
                va += 1
            if (g > 0) != pb:
                vb += 1
        if is_oae(parts):
            oae += 1
            if g > 0:
                oaeN += 1
        if is_eao(parts) and parts[0] > 1 and r > 1:
            rk = abs(r - parts[0])
            if (g == 0) != (rk % 2 == 0):
                eao_bad += 1
    rows.append({"n": n, "p": math.comb(0,0) and len(list(gen_partitions(n))) or 0, "P": P,
                 "odd_rank_P": oddP, "psc": psc, "psc_N": pscN, "viol_a": va, "viol_b": vb,
                 "oae": oae, "oae_in_N": oaeN, "eao_bad": eao_bad, "hash": h,
                 "rank_hist": rank_hist})
    print(f"n={n} P={P}", file=sys.stderr)

with open(outpath, "w") as f:
    for row in rows:
        f.write(json.dumps(row) + "\n")
print(f"wrote {outpath}")
