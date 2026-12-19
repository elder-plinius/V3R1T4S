#!/usr/bin/env python3
"""Read a support search result and confirm the frozen job order.
This is a check on the search trajectory. The integer proof is separate.
"""
import argparse
from pathlib import Path

def require(test,why):
    if not test:
        raise ValueError(why)

def read(pool,solution):
    with pool.open() as stream:
        size,mandatory,initial=map(int,next(stream).split())
        rows=[]
        for line in stream:
            bits=[int(x)for x in line.split()]
            require(len(bits)==42 and set(bits)<={0,1},"Bad support")
            rows.append(sum(x<<i for i,x in enumerate(bits)))
    require(len(rows)==len(set(rows))==size and 42<mandatory<=initial<=size,"Bad pool")
    require(rows[:42]==[1<<i for i in range(42)],"Bad primary inputs")
    indices={i:i for i in range(42)}
    order=[]
    for line in solution.read_text().splitlines():
        t,*args=map(int,line.split())
        require(t not in indices and 0<=t<size,"Repeated or invalid job")
        ids=[abs(j)-1 for j in args]
        require(len(ids) in (2,3) and len(set(ids))==len(ids),"Bad job size")
        total=0
        for x in ids:
            require(x in indices,"Unavailable dependency")
            total^=rows[x]
        require(total==rows[t],"Parity support mismatch")
        order.append(" ".join(str(indices[x]) for x in ids))
        indices[t]=len(indices)
    require(set(range(mandatory))<=indices.keys(),"Missing target")
    return ("\n".join(order)+"\n").encode()

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pool",type=Path)
    p.add_argument("solution",type=Path)
    p.add_argument("expected",type=Path)
    a=p.parse_args()
    got=read(a.pool,a.solution)
    require(got==a.expected.read_bytes(),"Different schedule from the recorded run")
    print("PASS",a.pool.name,"jobs",len(got.splitlines()),"cost",sum(len(t.split())-1 for t in got.splitlines()))
