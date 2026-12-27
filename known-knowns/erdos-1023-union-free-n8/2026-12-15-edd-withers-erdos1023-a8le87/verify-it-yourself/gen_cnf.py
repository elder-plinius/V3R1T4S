#!/usr/bin/env python3
"""SAT encoder for union-free families (Erdos 1023 / OEIS A347025).

Usage: gen_cnf.py <n> <k> <out.dimacs>
Encodes: exists a union-free family of >= k nonempty subsets of {1..n}.
Union-freeness: for every S in the family, some e in S lies in no other
family member T proper-subset S (any union of others equal to S would use
only proper subsets of S). Cardinality via Sinz (2005) sequential
at-most-(N-k) on complements. Plain DIMACS out; var x_S = bitmask S.
"""
import sys

n, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
N = (1 << n) - 1          # number of nonempty subsets; x_S var number = bitmask S
clauses = []
nv = N

def newvar():
    global nv
    nv += 1
    return nv

for S in range(1, N + 1):
    elems = [e for e in range(n) if S >> e & 1]
    # priv vars per element of S
    priv = {}
    for e in elems:
        p = newvar()
        priv[e] = p
        # p -> not x_T for every nonempty T proper-subset S containing e
        Ts = [T for T in range(1, S) if T & S == T and (T >> e & 1)]
        for T in Ts:
            clauses.append([-p, -T])
    # x_S -> OR_e p_{S,e}
    clauses.append([-S] + [priv[e] for e in elems])

# cardinality: at least k true among vars 1..N  <=>  at most m false, m = N-k
# Sinz sequential counter s[i][j] = "at least j of y_1..y_i are true", y_i = -x_i
m = N - k
if m < 0:
    sys.exit("k > N: trivially UNSAT by cardinality")
if m >= 0:
    s = [[0] * (m + 1) for _ in range(N + 1)]
    for i in range(1, N + 1):
        for j in range(1, min(i, m) + 1):
            s[i][j] = newvar()
    for i in range(1, N + 1):
        # y_i -> s[i][1]:  clause (not y_i or s[i][1]); not-y_i literal = +i
        clauses.append([i, s[i][1]])
    for i in range(2, N + 1):
        for j in range(1, min(i - 1, m) + 1):
            # s[i-1][j] -> s[i][j]
            clauses.append([-s[i - 1][j], s[i][j]])
        for j in range(2, min(i, m) + 1):
            # y_i and s[i-1][j-1] -> s[i][j]
            clauses.append([i, -s[i - 1][j - 1], s[i][j]])
        if i - 1 >= m:
            # s[i-1][m] and y_i -> false
            clauses.append([-s[i - 1][m], i])
    # note: y_i -> s[i][1] uses literal -i (y_i true means x_i false)

with open(out, "w") as f:
    f.write("p cnf %d %d\n" % (nv, len(clauses)))
    for c in clauses:
        f.write(" ".join(map(str, c)) + " 0\n")
print("n=%d k=%d vars=%d clauses=%d" % (n, k, nv, len(clauses)))
