#!/usr/bin/env python3
"""check_s1_10_tri.py — standalone checker for the S1-10 2D-triangular-lattice
HP-model energy claim (stdlib only). Written from the definition:

  A conformation is a self-avoiding walk on the 2D triangular lattice
  (Z^2 with the 6 neighbours (x+/-1,y), (x,y+/-1), (x+1,y+1), (x-1,y-1)).
  Energy = -(number of H-H residue pairs with |i-j|>1 on neighbouring sites).

usage: check_s1_10_tri.py <exhibit-file> <record-cell-file>
Prints the properties and PASS iff: the decoded sequence equals the published
run-length sequence character-for-character, the walk is valid (unit
triangular steps, self-avoiding), the contact count equals the exhibit's
declared energy, and that energy is strictly below the published bar.
"""
import re
import sys

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1))


def expand_runlength(s):
    """Expand Thachuk run-length notation: H4P4(H12P3)3HPH -> string."""
    out = []
    i = 0
    # first expand (X)k groups
    while i < len(s):
        c = s[i]
        if c == '(':
            j = s.index(')', i)
            inner = s[i + 1:j]
            k = ''
            j += 1
            while j < len(s) and s[j].isdigit():
                k += s[j]
                j += 1
            out.append(inner * (int(k) if k else 1))
            i = j
        else:
            out.append(c)
            i += 1
    t = ''.join(out)
    # then expand letter runs: H4 -> HHHH
    res = []
    i = 0
    while i < len(t):
        c = t[i]
        if c.isalpha():
            j = i + 1
            num = ''
            while j < len(t) and t[j].isdigit():
                num += t[j]
                j += 1
            res.append(c * (int(num) if num else 1))
            i = j
        else:
            i += 1
    return ''.join(res)


def main():
    exhibit, cellf = sys.argv[1], sys.argv[2]
    cell = open(cellf).read()
    # published row (Thachuk Table 1, from the fetched XML):
    m = re.search(r"S1-10 \| 100 \| -50 \| (\S+)", cell)
    assert m, "published S1-10 row not found in the record cell file"
    pub_seq = expand_runlength(m.group(1))
    # published bar (Bouroubi-Boumedine, 2D triangular, Table row 9, GALSTS):
    m2 = re.search(r"bar: -(\d+)", cell)
    assert m2, "published bar not found in the record cell file"
    bar = -int(m2.group(1))

    seq = None
    pts = []
    decl = None
    for line in open(exhibit):
        t = line.split()
        if not t:
            continue
        if t[0] == 'seq':
            seq = t[1]
        elif t[0] == 'energy':
            decl = int(t[1])
        elif len(t) == 4:
            pts.append((int(t[0]), int(t[1]), int(t[2]), int(t[3])))
    n = len(pts)
    ok = True

    def fail(msg):
        nonlocal ok
        ok = False
        print("FAIL:", msg)

    print("published S1-10 (expanded from run-length): n=%d, H=%d" %
          (len(pub_seq), pub_seq.count('H')))
    print("exhibit: n=%d, H=%d, declared energy=%s" % (n, seq.count('H'), decl))
    if seq != pub_seq:
        fail("sequence is NOT character-for-character equal to the published S1-10")
    else:
        print("sequence: verbatim match")
    # order + 2D
    idx = [p[0] for p in pts]
    if idx != list(range(n)):
        fail("residue indices not 0..n-1 in order")
    if any(p[3] != 0 for p in pts):
        fail("non-planar conformation (z != 0)")
    xy = [(p[1], p[2]) for p in pts]
    # unit triangular steps
    bad = [i for i in range(n - 1)
           if (xy[i + 1][0] - xy[i][0], xy[i + 1][1] - xy[i][1]) not in DIRS]
    if bad:
        fail("non-unit/non-triangular step at residue %d" % bad[0])
    else:
        print("steps: all %d consecutive pairs are unit triangular steps" % (n - 1))
    # self-avoidance
    if len(set(xy)) != n:
        fail("two residues share a site (not self-avoiding)")
    else:
        print("self-avoidance: %d distinct sites" % n)
    # contacts
    occ = {p: i for i, p in enumerate(xy)}
    c = 0
    for i, p in enumerate(xy):
        if seq[i] != 'H':
            continue
        for d in DIRS:
            j = occ.get((p[0] + d[0], p[1] + d[1]))
            if j is not None and j > i + 1 and seq[j] == 'H':
                c += 1
    energy = -c
    print("H-H contacts (|i-j|>1, triangular adjacency): %d -> energy %d" % (c, energy))
    if decl is None or energy != decl:
        fail("declared energy != recomputed energy")
    if energy >= bar:
        fail("energy %d is NOT strictly below the published bar %d" % (energy, bar))
    else:
        print("energy %d is strictly below the published bar %d" % (energy, bar))
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
