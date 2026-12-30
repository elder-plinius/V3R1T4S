#!/usr/bin/env python3
"""Structural checks of object/p30.g6 and object/witness.json (standard library only).

Checks, from the definitions:
  1. object/p30.g6 decodes as a simple graph on 30 vertices; its edges equal the edge list in
     object/witness.json, and the graph6 strings agree.
  2. The graph is the bordered Paley graph P_29 + K_1: vertices 0..28 are adjacent iff
     (j - i) mod 29 is a nonzero quadratic residue mod 29, and vertex 29 is adjacent to all others.
  3. The explicit E_7 witness: applying the local complementations in lc_sequence gives a graph in
     which the 7 listed vertices form an independent set, so beta(G) >= 7.
Prints WITNESS: OK or WITNESS: FAIL. Exit 0 only on OK.
"""
import json, sys

def parse_g6(s):
    s = s.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        if not 0 <= v < 64:
            raise ValueError("bad graph6 character")
        bits += [(v >> b) & 1 for b in range(5, -1, -1)]
    need = n * (n - 1) // 2
    if len(bits) < need or any(bits[need:]):
        raise ValueError("bad graph6 length or nonzero padding")
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj

def lc(adj, v):
    adj = list(adj)
    nb = adj[v]
    m = nb
    while m:
        u = (m & -m).bit_length() - 1
        m &= m - 1
        adj[u] ^= nb & ~(1 << u)
    return adj

def edges(n, adj):
    return sorted((i, j) for j in range(n) for i in range(j) if (adj[i] >> j) & 1)

def main():
    g6path = sys.argv[1] if len(sys.argv) > 1 else "object/p30.g6"
    wpath = sys.argv[2] if len(sys.argv) > 2 else "object/witness.json"
    fails = []
    try:
        g6 = open(g6path).read().strip()
        n, adj = parse_g6(g6)
        w = json.load(open(wpath))
    except Exception as e:
        print("WITNESS: cannot read object:", e)
        print("WITNESS: FAIL")
        return 1
    if n != 30:
        fails.append("order is %d, not 30" % n)
    E = edges(n, adj)
    print("object/p30.g6: n=%d edges=%d" % (n, len(E)))
    if len(E) != 232:
        fails.append("edge count %d, not 232" % len(E))
    if w.get("graph6") != g6:
        fails.append("witness graph6 differs from object/p30.g6")
    if w.get("n") != n:
        fails.append("witness n differs")
    we = sorted(tuple(e) for e in w.get("edges", []))
    if we != E:
        fails.append("witness edge list differs from object/p30.g6")
    else:
        print("witness edge list matches object/p30.g6 (%d edges)" % len(we))
    if n == 30:
        qr = {(x * x) % 29 for x in range(1, 29)}
        ok = True
        for i in range(29):
            for j in range(i + 1, 29):
                if bool((adj[i] >> j) & 1) != (((j - i) % 29) in qr):
                    ok = False
            if not (adj[i] >> 29) & 1:
                ok = False
        degs = sorted(bin(a).count("1") for a in adj)
        if ok:
            print("structure: bordered Paley graph P_29 + K_1 (quadratic residues mod 29: %s); degrees %s" %
                  (sorted(qr), "%d x 15, 1 x 29" % 29 if degs == [15] * 29 + [29] else degs))
        else:
            fails.append("graph is not the bordered Paley graph P_29 + K_1")
    wit = w.get("explicit_E7_witness", {})
    seq = wit.get("lc_sequence", [])
    S = wit.get("independent_set", [])
    cur = adj
    try:
        for v in seq:
            if not 0 <= v < n:
                raise ValueError("lc vertex out of range")
            cur = lc(cur, v)
        internal = [(a, b) for a in S for b in S if a < b and (cur[a] >> b) & 1]
        if len(set(S)) == len(S) and len(S) >= 7 and not internal and all(0 <= a < n for a in S):
            print("E_7 witness: %d local complementations %s give independent set %s (size %d), so beta(G) >= 7" %
                  (len(seq), seq, S, len(S)))
        else:
            fails.append("E_7 witness does not give an independent set of size >= 7 (internal edges %s)" % internal)
    except Exception as e:
        fails.append("E_7 witness error: %s" % e)
    for f in fails:
        print("WITNESS CHECK FAILED:", f)
    print("WITNESS: FAIL" if fails else "WITNESS: OK")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
