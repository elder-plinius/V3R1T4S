"""Shows that cost 0 is impossible: python3 zero.py INSTANCE.wcnf.xz. Cost 0 needs every soft clause true. All unit soft clauses are
set true and the hard clauses are applied repeatedly (unit propagation). A hard clause left with no literal means cost 0 cannot happen."""
import lzma,sys
val={}; top=None
def lines():
    global top
    with lzma.open(sys.argv[1],'rb') as f:
        for l in f:
            if l[:1]==b'c' or not l.strip(): continue
            t=l.split()
            if l[:1]==b'p': top=int(t[4]); continue
            yield (l[:1]==b'h' or (top is not None and int(t[0])>=top)),t[1:-1]
for h,c in lines():
    if not h and len(c)==1:
        x=int(c[0])
        if val.get(abs(x),x>0)!=(x>0): print('IMPOSSIBLE: opposite soft clauses on variable',abs(x)); sys.exit()
        val[abs(x)]=x>0
n=0
while True:
    n+=1; new=0
    for h,c in lines():
        if not h: continue
        left=[]
        for s in c:
            x=int(s); v=val.get(abs(x))
            if v is None: left.append(x)
            elif v==(x>0): break
        else:
            if not left: print('IMPOSSIBLE: hard clause',b' '.join(c[:6]).decode(),'is violated, pass',n); sys.exit()
            if len(left)==1: val[abs(left[0])]=left[0]>0; new+=1
    if not new or n>30: print('NOT SHOWN after',n,'passes'); sys.exit(1)
