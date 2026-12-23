#!/usr/bin/env python3
"""mkspec.py ALPH d maxsize GEN [GEN ...] > spec   -- build an orbit_small/orbit_ils spec.
Each GEN is a ';'-separated list of block actions applied together as ONE generator.  Block action:
  B<i>:perm=<p0.p1...>   permutation of block i's coordinates (block-local indices, '.'-separated images)
  B<i>:cyc               cyclic shift of all coordinates of block i
  B<i>:cyc<k>            cyclic shift of the first k coordinates of block i (others fixed)
  B<i>:qc<t>             block split into t cycles of equal length, each shifted
  B<i>:mul<a>            i -> a*i mod n on block i
  B<i>:sym=<map>         symbol map on every coordinate of block i (e.g. 021 negation for q=3, 10 flip for q=2)
Blocks are numbered from 0 in ALPH order (e.g. 2^4,3^10: B0 binary, B1 ternary)."""
import sys
def parse_alph(a):
    qs=[]; blocks=[]
    for t in a.split(","):
        q,n=map(int,t.split("^")); blocks.append((q,len(qs),n)); qs+=[q]*n
    return qs,blocks
def main():
    alph, d, maxsize = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    qs, blocks = parse_alph(alph); L=len(qs)
    lines=[]
    for g in sys.argv[4:]:
        perm=list(range(L)); maps=[list(range(q)) for q in qs]
        for act in g.split(";"):
            b, what = act.split(":", 1); q, off, n = blocks[int(b[1:])]
            if what.startswith("perm="):
                p=[int(x) for x in what[5:].split(".")]; assert sorted(p)==list(range(n))
                for j in range(n): perm[off+j]=off+p[j]
            elif what.startswith("cyc"):
                k=int(what[3:]) if len(what)>3 else n
                for j in range(k): perm[off+j]=off+(j+1)%k
            elif what.startswith("qc"):
                t=int(what[2:]); m=n//t; assert m*t==n
                for c in range(t):
                    for i in range(m): perm[off+c*m+i]=off+c*m+(i+1)%m
            elif what.startswith("mul"):
                a=int(what[3:])
                for j in range(n): perm[off+j]=off+(a*j)%n
                assert sorted(perm[off:off+n])==list(range(off,off+n))
            elif what.startswith("sym="):
                m=[int(c) for c in what[4:]]; assert sorted(m)==list(range(q))
                for j in range(off,off+n): maps[j]=m
            else: raise SystemExit("bad action "+act)
        lines.append(" ".join(map(str,perm))+" "+" ".join("".join(map(str,m)) for m in maps))
    print(f"alph {alph}\nd {d}\nmaxsize {maxsize}\nH {len(lines)}\n"+"\n".join(lines)+"\nend")
main()
