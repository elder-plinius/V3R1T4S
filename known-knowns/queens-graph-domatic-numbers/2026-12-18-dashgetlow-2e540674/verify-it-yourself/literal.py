import sys,hashlib,re
from pathlib import Path
def read(raw,k):
    a=[s.split() for s in raw.decode('ascii').splitlines()]
    if len(a)!=12 or any(len(r)!=12 for r in a): raise ValueError('shape')
    if any(not re.fullmatch('[0-9]+',s) for r in a for s in r): raise ValueError('syntax')
    b=[[int(x) for x in row] for row in a]
    if set(sum(b,[]))!=set(range(k)): raise ValueError('labels')
    return b
def holes(b,k):
    n=len(b)
    return [(r,c,t) for r in range(n) for c in range(n) for t in range(k)
      if not any(b[i][j]==t and (i,j)!=(r,c) and (i==r or j==c or abs(i-r)==abs(j-c))
                 for i in range(n) for j in range(n))]
if __name__=='__main__':
    k=int(sys.argv[1])
    raw=Path(sys.argv[2]).read_bytes()
    b=read(raw,k)
    h=holes(b,k)
    print(hashlib.sha256(raw).hexdigest(),k,'sizes',[sum(b,[]).count(t) for t in range(k)],'missing',len(h),h[:20])
    sys.exit(bool(h))
