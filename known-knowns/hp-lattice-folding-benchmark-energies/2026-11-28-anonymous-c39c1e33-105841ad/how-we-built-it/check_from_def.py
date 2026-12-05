#!/usr/bin/env python3
"""check_hp_tri.py — deterministic checker for the 2D TRIANGULAR-lattice variant
of hp-lattice-folding-benchmark-energies (bank partial win fcc-or-tri-new-best).

The 2D triangular lattice is Z^2 with adjacency
    (x±1,y), (x,y±1), (x+1,y+1), (x-1,y-1)   ["same-parity" diagonals],
each site has exactly 6 neighbours. A conformation file (same format as
check_hp.py: 'seq <sequence>' + 'i x y z' lines) is checked for
 (a) the decoded HP string equals the published sequence character-for-character,
 (b) consecutive residues are triangular unit neighbours,
 (c) no two residues share a site,
 (d) energy = -(H-H pairs with |i-j|>1 and triangular adjacency).
Exit 0 valid, 1 invalid. Prints VALID/INVALID and the energy.
usage: check_hp_tri.py CONFORMATION [SEQFILE]   (SEQFILE: assert (a) verbatim)"""
import sys

TRI = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1))

def load(path):
    seq = None
    coords = {}
    for line in open(path):
        t = line.split()
        if not t:
            continue
        if t[0] == "seq":
            seq = "".join(t[1:])
        elif t[0].lstrip("-").isdigit():
            i, x, y, z = int(t[0]), int(t[1]), int(t[2]), int(t[3])
            coords[i] = (x, y, z)
    return seq, coords

def tdist1(a, b):
    return (a[0] - b[0], a[1] - b[1]) in TRI

def main(path, seqfile=None):
    seq, coords = load(path)
    if seq is None or not coords:
        print("INVALID: missing seq or coordinates")
        return 1
    if seqfile:
        want = open(seqfile).read().split()[0]
        if seq != want:
            print("INVALID: seq mismatch with %s (char-for-char)" % seqfile)
            return 1
    n = len(seq)
    if set(coords) != set(range(n)):
        print("INVALID: residue indices must be exactly 0..%d" % (n - 1))
        return 1
    if len(set(coords.values())) != n:
        print("INVALID: two residues share a site")
        return 1
    for i in range(n - 1):
        if not tdist1(coords[i], coords[i + 1]):
            print("INVALID: residues %d,%d are not triangular unit neighbours %s->%s"
                  % (i, i + 1, coords[i], coords[i + 1]))
            return 1
    contacts = 0
    for i in range(n):
        if seq[i] != "H":
            continue
        for j in range(i + 2, n):
            if seq[j] == "H" and tdist1(coords[i], coords[j]):
                contacts += 1
    energy = -contacts
    print("VALID: n=%d, lattice=2D-triangular, H-H contacts=%d, energy=%d"
          % (n, contacts, energy))
    return 0

if __name__ == "__main__":
    a = sys.argv[1]
    b = sys.argv[2] if len(sys.argv) > 2 else None
    sys.exit(main(a, b))
