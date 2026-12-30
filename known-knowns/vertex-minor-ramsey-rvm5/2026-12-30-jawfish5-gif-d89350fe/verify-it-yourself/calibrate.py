#!/usr/bin/env python3
"""Calibration of the two supplied checkers against brute-force labelled LC-orbit BFS.

Usage: python3 verify-it-yourself/calibrate.py METHOD1_BINARY METHOD2_BINARY

Cases, as named in the spec's verification_method:
  - the complement of C_6 (beta = 2, labelled LC orbit size 132);
  - Bae's six 10-vertex extremal graphs (beta = 3, labelled LC orbit size 8712);
  - 30 random 7-vertex graphs (seed 20261230, edge probability drawn uniformly from [0.25, 0.75]).
For every case the brute-force BFS computes beta exactly, and each checker must report has_Ek=1 at
k = beta and has_Ek=0 at k = beta + 1. Prints CALIBRATION: OK or CALIBRATION: FAIL.
"""
import random, subprocess, sys
from collections import deque

def to_graph6(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6:
        bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = (v << 1) | b
        out.append(chr(v + 63))
    return "".join(out)

def parse_g6(s):
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits += [(v >> b) & 1 for b in range(5, -1, -1)]
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj

def alpha_exact(n, adj):
    best = 0
    def bt(rem, sz):
        nonlocal best
        if sz + bin(rem).count("1") <= best:
            return
        if rem == 0:
            best = sz
            return
        v = (rem & -rem).bit_length() - 1
        rem2 = rem ^ (1 << v)
        bt(rem2 & ~adj[v], sz + 1)
        bt(rem2, sz)
    bt((1 << n) - 1, 0)
    return best

def lc_orbit_bfs(n, adj):
    seen = {tuple(adj)}
    q = deque([tuple(adj)])
    best = alpha_exact(n, adj)
    while q:
        cur = q.popleft()
        for v in range(n):
            nb = cur[v]
            if bin(nb).count("1") < 2:
                continue
            nxt = list(cur)
            m = nb
            while m:
                u = (m & -m).bit_length() - 1
                m &= m - 1
                nxt[u] ^= nb ^ (1 << u)
            t = tuple(nxt)
            if t not in seen:
                seen.add(t)
                best = max(best, alpha_exact(n, t))
                q.append(t)
    return best, len(seen)

def comp_c6():
    n = 6
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and (j - i) % n not in (1, n - 1):
                adj[i] |= 1 << j
    return n, adj

def has_ek(binary, k, g6):
    out = subprocess.run([binary, str(k), g6, "1"], capture_output=True, text=True, timeout=600)
    for tok in out.stdout.split():
        if tok.startswith("has_Ek="):
            return int(tok.split("=")[1])
    raise RuntimeError("no has_Ek in output of %s: %r %r" % (binary, out.stdout, out.stderr))

def main():
    m1, m2 = sys.argv[1], sys.argv[2]
    cases = []
    n, adj = comp_c6()
    cases.append(("complement_C6", to_graph6(n, adj), 2, 132))
    for i, g6 in enumerate(["ICQ`fm}~w", "ICQ`fn}no", "ICQdbh{NO", "ICQb`pzlw", "ICQb`twlw", "IUZ~vz}}o"]):
        cases.append(("Bae10_%d" % i, g6, 3, 8712))
    rng = random.Random(20261230)
    for idx in range(30):
        n = 7
        p = rng.uniform(0.25, 0.75)
        adj = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        cases.append(("random7_%02d" % idx, to_graph6(n, adj), None, None))
    ok_count = 0
    rand_ok = 0
    for name, g6, exp_beta, exp_orbit in cases:
        n, adj = parse_g6(g6)
        beta, orbit = lc_orbit_bfs(n, adj)
        r = {}
        for label, b in (("M1", m1), ("M2", m2)):
            r[label] = (has_ek(b, beta, g6), has_ek(b, beta + 1, g6))
        ok = r["M1"] == (1, 0) and r["M2"] == (1, 0)
        if exp_beta is not None:
            ok = ok and beta == exp_beta and orbit == exp_orbit
        ok_count += ok
        if name.startswith("random7"):
            rand_ok += ok
        if not name.startswith("random7") or not ok:
            print("%-14s g6=%-12s bfs_beta=%d orbit=%d M1(k=beta,k=beta+1)=%s M2=%s OK=%s" %
                  (name, g6, beta, orbit, r["M1"], r["M2"], bool(ok)))
    print("random 7-vertex graphs: %d/30 agree (BFS beta; M1 and M2 give has_Ek=1 at beta and 0 at beta+1)" % rand_ok)
    print("CALIBRATION SUMMARY: %d/%d cases agree" % (ok_count, len(cases)))
    print("CALIBRATION: OK" if ok_count == len(cases) else "CALIBRATION: FAIL")
    return 0 if ok_count == len(cases) else 1

if __name__ == "__main__":
    sys.exit(main())
