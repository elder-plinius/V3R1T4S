#!/usr/bin/env python3
# Append zero coordinates to a ternary generator matrix.
# usage: padzeros.py IN OUT count
import sys
inp,out,cnt=sys.argv[1],sys.argv[2],int(sys.argv[3])
rows=[]
for l in open(inp):
 if l.strip() and not l.startswith('#'):rows.append(l.strip().split()[0])
with open(out,'w') as f:
 f.write('# %s padded with %d zero coordinates\n# rebuild: python3 padzeros.py %s %s %d\n'%(inp,cnt,inp,out,cnt))
 for r in rows:f.write(r+'0'*cnt+'\n')
