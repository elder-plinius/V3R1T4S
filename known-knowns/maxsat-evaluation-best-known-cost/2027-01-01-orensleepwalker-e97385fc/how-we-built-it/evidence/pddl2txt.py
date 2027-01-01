"""python3 pddl2txt.py p09.pddl : print the compact form of the transport task (p09.txt). Places are numbered in alphabetical order."""
import re,sys
s=open(sys.argv[1]).read(); A={(a,b):int(c) for a,b,c in re.findall(r'\(= \(road-length (\S+) (\S+)\) (\d+)\)',s)}; R=set(re.findall(r'\(road (\S+) (\S+)\)',s)); assert R==set(A) and all(A[b,a]==c for (a,b),c in A.items())
init=s[s.index('(:init'):s.index('(:goal')]; goal=s[s.index('(:goal'):]; at=dict(re.findall(r'\(at (\S+) (\S+?)\)',init)); gl=dict(re.findall(r'\(at (\S+) (\S+?)\)',goal))
L=sorted({a for a,_ in A}|set(at.values())); ix={l:i for i,l in enumerate(L)}; tr=sorted(k for k in at if k.startswith('truck')); pk=sorted(gl); E=sorted((ix[a],ix[b],c) for (a,b),c in A.items() if ix[a]<ix[b])
print(len(L),len(E),len(tr),len(pk)); [print(*e) for e in E]; print(*[ix[at[t]] for t in tr]); [print(ix[at[p]],ix[gl[p]]) for p in pk]
