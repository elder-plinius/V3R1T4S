import sys,time

def load(fn):
 out=[]
 for l in open(fn):
  s=l.strip()
  if s and not s.startswith('#') and all(c in '01' for c in s):out.append(sum(1<<i for i,c in enumerate(s) if c=='1'))
 return out

def writec(fn,code,n):
 with open(fn,'w') as f:
  f.write(f'# degree1 augmentation size={len(code)}\n')
  for x in sorted(code):f.write(''.join('1' if x>>i&1 else '0' for i in range(n))+'\n')

def gosper(x):
 c=x&-x;r=x+c;return (((r^x)>>2)//c)|r

def step(code,n,w,verbose=True):
 S=set(code);owner={}
 for idx,x in enumerate(code):
  xx=x
  while xx:
   b=xx&-xx;owner.setdefault(x^b,[]).append(idx);xx&=xx-1
 groups={}
 x=(1<<w)-1
 while x<(1<<n):
  if x not in S:
   bl=[];xx=x
   while xx:
    b=xx&-xx;bl.extend(owner.get(x^b,[]));xx&=xx-1
   bl=list(set(bl))
   if len(bl)==1:groups.setdefault(bl[0],[]).append(x)
  x=gosper(x)
 best=None
 # choose a largest-improvement independent subset per blocker by simple exact branch for small groups.
 def expand_group(vs):
  # First pair suffices; collect greedily maximal compatible candidates.
  order=vs
  chosen=[]
  for a in order:
   ok=True
   for b in chosen:
    if (a^b).bit_count()<=2:ok=False;break
   if ok:chosen.append(a)
   if len(chosen)>=2:break
  return chosen
 for idx,vs in sorted(groups.items(),key=lambda z:-len(z[1])):
  ch=expand_group(vs)
  if len(ch)>=2:
   best=(idx,ch,len(vs));break
 if not best:return None
 idx,add,gs=best
 new=[x for ii,x in enumerate(code) if ii!=idx]+add
 if verbose:print('replace blocker index',idx,'groupsize',gs,'add',len(add),'delta',len(add)-1,flush=True)
 return new
if __name__=='__main__':
 inp,out,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);limit=int(sys.argv[5]) if len(sys.argv)>5 else 100
 code=load(inp);t0=time.time()
 for it in range(limit):
  nw=step(code,n,w)
  if nw is None:print('no move at',len(code),'iter',it,'time',time.time()-t0,flush=True);break
  print('iter',it,'size',len(code),'->',len(nw),flush=True);code=nw
 writec(out,code,n);print('wrote',out,len(code),flush=True)
