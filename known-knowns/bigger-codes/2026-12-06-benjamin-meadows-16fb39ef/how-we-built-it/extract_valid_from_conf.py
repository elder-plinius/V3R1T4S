# Extract a valid code from a target-size fixedsize beststate by deleting a minimum cover of conflict edges.
import sys,itertools

def load(fn,n,w):
 out=[]
 for l in open(fn):
  s=l.strip()
  if len(s)==n and set(s)<=set('01'):
   x=sum(1<<i for i,c in enumerate(s) if c=='1')
   if x.bit_count()==w:out.append(x)
 return out
def subsets(x,t):
 ps=[i for i in range(64) if (x>>i)&1]
 for inds in itertools.combinations(ps,t):yield sum(1<<q for q in inds)
def write(fn,words,n,note):
 with open(fn,'w') as f:
  f.write(f'# {note} size={len(words)}\n')
  for x in sorted(words):f.write(''.join('1' if x>>i&1 else '0' for i in range(n))+'\n')
def main():
 inp,n,d,w,out=sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5]
 code=load(inp,n,w);t=w-d//2+1
 own={}
 for i,x in enumerate(code):
  for y in subsets(x,t):own.setdefault(y,[]).append(i)
 ep=set()
 for z,lst in own.items():
  for a,b in itertools.combinations(lst,2):ep.add((a,b))
 if not ep:print('already valid',len(code));write(out,code,n,'already valid');return
 adj={}
 for a,b in ep:adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
 # exact branch for minimum vertex cover; edges usually few/disjoint
 edges=set(tuple(sorted(x)) for x in ep);best=None
 def rec(rem,cov):
  nonlocal best
  if best is not None and len(cov)>=len(best):return
  if not rem:
   if best is None or len(cov)<len(best):best=set(cov)
   return
  # choose highest degree edge endpoint branching
  deg={}
  for a,b in rem:deg[a]=deg.get(a,0)+1;deg[b]=deg.get(b,0)+1
  a,b=max(rem,key=lambda e:max(deg[e[0]],deg[e[1]]))
  for u in (a,b):
   rec([e for e in rem if u not in e],cov+[u])
 rec(sorted(edges),[])
 keep=[x for i,x in enumerate(code) if i not in best]
 print('input',len(code),'conflict_edges',len(edges),'cover',len(best),sorted(best),'validout',len(keep))
 write(out,keep,n,'extracted valid conflict cover')
if __name__=='__main__':main()
