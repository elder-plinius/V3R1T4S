#!/usr/bin/env python3
"""Write the words of a union of cosets of a ternary [11,6] code, each with three binary digits in front.

usage: python3 expand_cosets.py COSETS_FILE > words.txt

The base code C is the ternary code of length 11 with generator matrix [I6 | A], where the rows of A are the six
5-digit rows 11000, 10100, 01100, 21100, 12100, 11200 (the "Matriz de triples" in the HTML comment on
https://aeb.win.tue.nl/codes/23codes.html for the 11T03D_D3_40095 construction). Its 729 words are listed with the
information digits u (6 ternary digits) running in lexicographic order, u followed by uA mod 3.
Each line of COSETS_FILE is "b z": b in 0..7 gives the binary digits b0 b1 b2 (bit 0 of b first), and z in 0..242
gives the coset representative (0,0,0,0,0,0, z4,z3,z2,z1,z0), the base-3 digits of z, most significant first. The
coset contributes the 729 words b0 b1 b2 followed by (c + representative) mod 3, c running over C in the order above.
Output: one word per line, 14 characters, cosets in file order.
"""
import itertools
import sys

A = ["11000", "10100", "01100", "21100", "12100", "11200"]
A = [[int(ch) for ch in row] for row in A]


def base_code():
    out = []
    for u in itertools.product(range(3), repeat=6):
        par = [sum(u[i] * A[i][j] for i in range(6)) % 3 for j in range(5)]
        out.append(list(u) + par)
    return out


def main(argv):
    C = base_code()
    lines = [l.split() for l in open(argv[1]) if l.strip() and not l.startswith("#")]
    w = sys.stdout.write
    for b, z in ((int(x), int(y)) for x, y in lines):
        assert 0 <= b < 8 and 0 <= z < 243
        bits = "%d%d%d" % (b & 1, (b >> 1) & 1, (b >> 2) & 1)
        zd = [(z // 3 ** (4 - k)) % 3 for k in range(5)]
        rep = [0] * 6 + zd
        for c in C:
            w(bits + "".join(str((c[i] + rep[i]) % 3) for i in range(11)) + "\n")


if __name__ == "__main__":
    main(sys.argv)
