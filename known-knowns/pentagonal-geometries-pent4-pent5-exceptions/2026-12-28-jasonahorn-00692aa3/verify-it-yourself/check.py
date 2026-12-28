"""Definition checker A: unordered pair ledger. Plain ASCII rows, no header."""
import re,sys,itertools,collections,pathlib

def need(b,message):
    if not b: raise ValueError(message)

def verify(raw,k,r):
    n=(k-1)*r+k+1
    need(k>=2 and r>=1 and (n*r)%k==0,'parameters')
    if raw.endswith(b'\n'):raw=raw[:-1]
    rows=raw.split(b'\n');need(len(rows)==n*r//k,'line count')
    points=set(range(n)); lines=set();counts=collections.Counter();used=set()
    for i,row in enumerate(rows):
        need(re.fullmatch(rb'(?:0|[1-9][0-9]*)(?: (?:0|[1-9][0-9]*))*',row),'syntax')
        vals=list(map(int,row.split(b' '))); block=frozenset(vals)
        need(len(vals)==k and len(block)==k,'size')
        need(block<=points,'point range');need(block not in lines,'duplicate line')
        counts.update(vals);lines.add(block)
        for e in itertools.combinations(sorted(block),2):
            need(e not in used,'repeated pair');used.add(e)
    need(all(counts[x]==r for x in points),'degree')
    missing={x:points-{x} for x in points}
    for i,j in used:missing[i].remove(j);missing[j].remove(i)
    opp=[frozenset(missing[i]) for i in range(n)]
    need(all(len(t)==k and t in lines for t in opp),'opposite')
    return dict(k=k,r=r,points=n,lines=len(lines),pairs=len(used),opposites=len(opp),distinct=len(set(opp)))

if __name__=='__main__':
    try:
        if len(sys.argv)!=4:raise ValueError('usage: check.py k r lines.txt')
        result=verify(pathlib.Path(sys.argv[3]).read_bytes(),int(sys.argv[1]),int(sys.argv[2]))
    except (ValueError,OSError) as e:print('REJECT',e);sys.exit(1)
    print('PASS A',*(f'{k}={v}' for k,v in result.items()))
