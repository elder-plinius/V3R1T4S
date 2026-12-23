"""Reconstruct the published binary prerequisite. Python 3.9+ and C++17."""
from array import array
from collections import Counter
from pathlib import Path
import subprocess,sys,hashlib

def demand(ok,why):
    if not ok: raise ValueError(why)

def solve(exe,n,prior=None,verbose=False):
    size=1<<(n-1)
    methods=['past','events']
    bins=[Counter(),Counter()]
    winners=[[],[]]
    streams=[hashlib.sha256(),hashlib.sha256()]
    for lo in range(0,size,1<<18):
        hi=min(lo+(1<<18),size)
        blobs=[]
        for j,method in enumerate(methods):
            data=subprocess.check_output([str(exe),method,str(n),str(lo),str(hi)])
            demand(len(data)==4*(hi-lo),'binary length')
            blobs.append(data)
            streams[j].update(data)
            vals=array('I')
            vals.frombytes(data)
            demand(vals.itemsize==4,'word size')
            if sys.byteorder!='little':vals.byteswap()
            counts=Counter(vals)
            demand(min(counts)>0,'zero label')
            best=max(counts)
            before=max(bins[j],default=0)
            if best>=before:
                if best>before:winners[j].clear()
                winners[j].extend(lo+k for k,z in enumerate(vals) if z==best)
            bins[j].update(counts)
        demand(blobs[0]==blobs[1],'binary label mismatch')
        if verbose and n==25: print('binary',n,lo,hi,hashlib.sha256(blobs[0]).hexdigest(),flush=True)
    demand(bins[0]==bins[1] and winners[0]==winners[1],'binary aggregate')
    hist=bins[0]
    strongest=max(hist)
    demand(sum(hist.values())==size and len(winners[0])==hist[strongest],'total or ties')
    if prior is not None:demand(strongest==prior,'known binary value')
    games=[tuple([i+1 for i in range(n-1) if w&(1<<i)]+[n]) for w in winners[0]]
    if n==25:
        demand((5,8,17,20,25) in games and strongest==1036 and len(hist)==422,'binary prerequisite')
    head=f'outcome {n} {size} {strongest} {len(games)} {len(hist)}'
    print(head,'labels',streams[0].hexdigest(),flush=True)
    lines=[head]
    for s in games:
        lines.append('moves '+' '.join(map(str,s)))
    lines.extend(f'{p} {hist[p]}' for p in sorted(hist))
    return ('\n'.join(lines)+'\n').encode('ascii')

if __name__=='__main__':
    path=Path(sys.argv[2])
    demand(not path.exists(),'fresh file needed')
    path.write_bytes(solve(Path(sys.argv[1]).resolve(),25,1036,True))
    print('bytes',path.stat().st_size,'sha256',hashlib.sha256(path.read_bytes()).hexdigest())
    print('PASS')
