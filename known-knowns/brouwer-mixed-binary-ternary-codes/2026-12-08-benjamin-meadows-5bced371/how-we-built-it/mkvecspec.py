#!/usr/bin/env python3
# mkvecspec.py OUT D M J VEC [VEC...]: spec of the group of translations by the given ternary vectors (length n, each zero
# in coordinate J), for codes where ternary coordinate J was replaced by M binary coordinates placed first
# (tern2bin.py: M=2). Binary coordinates are left alone.
import sys
out,D,M,J=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); vecs=sys.argv[5:]
maps={'0':'012','1':'120','2':'201'}; lines=[]
for v in vecs:
    assert v[J]=='0'
    rest=v[:J]+v[J+1:]; L=M+len(rest)
    lines.append(' '.join(map(str,range(L)))+' '+' '.join(['01']*M+[maps[c] for c in rest]))
open(out,'w').write('alph 2^%d,3^%d\nd %d\nmaxsize 1000000\nH %d\n%s\nend\n'%(M,len(vecs[0])-1,D,len(lines),'\n'.join(lines)))
