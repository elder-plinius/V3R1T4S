#!/usr/bin/env python3
"""Rebuild object/p30.g6: the bordered Paley graph P_29 + K_1.

Vertices 0..28: i ~ j iff (j - i) mod 29 is a nonzero quadratic residue mod 29.
Vertex 29 is joined to every other vertex.
Usage: python3 how-we-built-it/gen_p30.py   (prints the graph6 string)
"""
n = 30
qr = {(x * x) % 29 for x in range(1, 29)}
adj = [0] * n
for i in range(29):
    for j in range(29):
        if (j - i) % 29 in qr:
            adj[i] |= 1 << j
for i in range(29):
    adj[i] |= 1 << 29
    adj[29] |= 1 << i
bits = []
for j in range(1, n):
    for i in range(j):
        bits.append((adj[i] >> j) & 1)
while len(bits) % 6:
    bits.append(0)
g6 = chr(n + 63) + "".join(chr(int("".join(map(str, bits[k:k + 6])), 2) + 63) for k in range(0, len(bits), 6))
print(g6)
