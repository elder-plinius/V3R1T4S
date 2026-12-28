"""Export core graph from JSON into C++ input, validating before handoff."""
import json,sys
from pathlib import Path as P
G=json.loads(P(sys.argv[1]).read_text());n=len(G);assert n==33
rot=lambda v:v//3*3+(v+1)%3
for i,t in enumerate(G):
 assert len(set(t))==len(t)==4 and i not in t and all(i in G[j] for j in t) and sorted(map(rot,t))==G[rot(i)]
 sq=[i]+t+[z for y in t for z in G[y] if z!=i];assert len(set(sq))==17
P(sys.argv[2]).write_text(''.join(' '.join(map(str,t))+'\n' for t in G));print('validated, vertices',n,'rotation +1 in each triple')
