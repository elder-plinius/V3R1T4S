#!/usr/bin/env python3
"""Reassociate single-use sums, keeping every stored vector in {-1,0,1}.
For a fixed list of shared quantities and its ordered input groups, a group
can be optimized by splitting subsets. No new matrix coefficients are needed.
This optimizes local depth only. It does not establish a minimum addition count.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import sys
from exact import check, require, load, stage

def direction(x):
    return 1 if x>0 else -1
def levels(doc,k,inputs):
    delay=inputs.copy()
    def depth(row):
        return max(delay[t["index"]] for t in row)+len(row)-1
    for row in doc[k+"_fresh"]:
        delay.append(depth(row))
    return [depth(row) for row in doc[k]]

def arrivals(doc):
    return [max(x,y)+1 for x,y in zip(levels(doc,"u",[0]*12),levels(doc,"v",[0]*42))]
def metric(doc):
    p=arrivals(doc)
    f=levels(doc,"w",p)
    return max(p)-1,max(f),sum(f)

def groups(doc,k,n):
    def row(line):
        return [x["value"]*(x["index"]+1)for x in line]
    fresh=list(map(row,doc[k+"_fresh"]))
    require(all(len(x)==1 for x in doc[k]),"Unary outputs required")
    out=[row(line)[0] for line in doc[k]]
    uses=Counter(abs(x) for line in fresh for x in line)
    terminal=set(map(abs,out))
    leaves=[[i+1]for i in range(n)]
    known=[]
    for i,line in enumerate(fresh,n+1):
        total=[direction(ref)*t for ref in line for t in leaves[abs(ref)-1]]
        if i in terminal or uses[i]>1:
            require(len(set(map(abs,total)))==len(total),"Repeated reference in flattened group")
            known.append((i,total))
            total=[i]
        leaves.append(total)
    return known,out

def compile_stage(doc,k,arrival,mode):
    n=len(arrival)
    fixed,final=groups(doc,k,n)
    values=[None]+[tuple(int(i==j)for j in range(n)) for i in range(n)]
    time=[None]+arrival
    refs={i:i for i in range(1,n+1)}
    ids={v:i for i,v in enumerate(values)if i}
    gates=[]
    def value(t):
        return values[t] if t>0 else tuple(-x for x in values[-t])
    def emit(t):
        return {"index":abs(t)-1,"value":direction(t)}
    def wire(t):
        return direction(t)*refs[abs(t)]
    def add(i,j):
        v=tuple(x+y for x,y in zip(value(i),value(j)))
        require(abs(i)!=abs(j) and max(map(abs,v))==1,"Illegal gate")
        if v in ids:return ids[v]
        minus=tuple(-x for x in v)
        if minus in ids:return -ids[minus]
        t=len(values)
        values.append(v)
        ids[v]=t
        time.append(1+max(time[abs(i)],time[abs(j)]))
        gates.append([emit(i),emit(j)])
        return t
    for original,row in fixed:
        inputs=[wire(i)for i in row]
        @lru_cache(None)
        def plan(mask):
            if mask&(mask-1)==0:
                t=inputs[mask.bit_length()-1]
                return time[abs(t)],0,0,(t,)
            v=tuple(sum(coord)for coord in zip(*(value(t)for i,t in enumerate(inputs)if mask>>i&1)))
            if max(map(abs,v))!=1:return None
            best=None
            a=(mask-1)&mask
            while a:
                b=mask^a
                if a<b:
                    p=plan(a);q=plan(b)
                    if p and q:
                        finish=max(p[0],q[0])+1
                        depth=p[1]+q[1]+finish
                        mass=p[2]+q[2]+sum(map(abs,v))
                        ans=finish,depth,mass,(a,b)
                        if mode=="alternating":
                            # The recorded secondary order swaps support and depth
                            # totals at each internal node. Only depth is primary.
                            ans=finish,mass,depth,(a,b)
                        if best is None or ans<best:best=ans
                a=(a-1)&mask
            return best
        def materialize(mask):
            key=plan(mask)
            require(key is not None,"No ternary parenthesization")
            if len(key[-1])==1:return key[-1][0]
            a,b=key[-1]
            return add(materialize(a),materialize(b))
        refs[original]=materialize((1<<len(inputs))-1)
        plan.cache_clear()
    return gates,[[emit(wire(t))]for t in final]

def balance(z,mode="depth"):
    c=check(z)
    y={"n":z["n"],"m":z["m"],"z2":False}
    for k,n,m in [("u",12,65),("v",42,65),("w",65,14)]:
        incoming=arrivals(y) if k=="w" else [0]*n
        y[k+"_fresh"],y[k]=compile_stage(z,k,incoming,mode)
        require(stage(y,k,n,m)[0]==stage(z,k,n,m)[0],"Changed map")
    y["complexity"]={"reduced":sum(len(y[k+"_fresh"])for k in "uvw"),"naive":c["naive"]}
    require(check(y)["reduced"]<=c["reduced"],"Higher cost")
    return y
