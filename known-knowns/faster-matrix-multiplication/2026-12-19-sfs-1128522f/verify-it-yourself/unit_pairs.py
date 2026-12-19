#!/usr/bin/env python3
"""An independent direct interpreter for one 2-by-6 times 6-by-7 program.
Over the integers, bilinearity makes all 12 times 42 pairs of matrix units
a complete test. Within a stage the only allowed instructions are signed
binary additions from earlier registers. Outputs here must be unary copies.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sys

def need(condition,message):
    if not condition:
        raise ValueError(message)

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),"Duplicate JSON field")
    return d

def parse(payload):
    z=json.loads(payload,object_pairs_hook=unique)
    headers={"n","m","z2","complexity","u","v","w","u_fresh","v_fresh","w_fresh"}
    need(type(z)is dict and set(z)==headers,"Unexpected fields")
    need(z["n"]==[2,6,7] and all(type(t)is int for t in z["n"]),"Dimensions")
    need(type(z["m"])is int and z["m"]==65 and z["z2"] is False,"Products or ring")
    meta=z["complexity"]
    need(type(meta)is dict and set(meta)=={"reduced","naive"} and
         all(type(x)is int for x in meta.values()),"Cost metadata")
    return z

class Layer:
    def __init__(self,z,key,inputs,outputs):
        self.inputs=inputs
        self.key=key
        self.code=[]
        self.out=[]
        used=set()
        for field,arity in ((key+"_fresh",2),(key,1)):
            need(type(z[field])is list,"List required")
            for row in z[field]:
                need(type(row)is list and len(row)==arity,"Unexpected arity")
                args=[]
                for entry in row:
                    need(type(entry)is dict and set(entry)=={"index","value"},"Wire fields")
                    i=entry["index"]
                    s=entry["value"]
                    need(type(i)is int and 0<=i<inputs+len(self.code),"Bad or future wire")
                    need(type(s)is int and abs(s)==1,"Non-unit scalar")
                    args.append((i,s))
                    used.add(i)
                if arity==2:
                    (a,d),(b,e)=args
                    need(a!=b,"Same input twice")
                    self.code.append((a,d,b,e))
                else:
                    self.out.append(args[0])
        need(len(self.out)==outputs,"Number of outputs")
        need(used==set(range(inputs+len(self.code))),"Unreferenced register")

    def __call__(self,inputs):
        t=list(inputs)
        need(len(t)==self.inputs,"Input length")
        for a,d,b,e in self.code:
            t.append(d*t[a]+e*t[b])
        return t,tuple(f*t[i]for i,f in self.out)

    def basis(self):
        tests=[self(int(i==j)for j in range(self.inputs))for i in range(self.inputs)]
        wires,images=zip(*tests)
        largest=max(abs(x) for vector in wires for x in vector)
        need(largest==1,"Nonternary intermediate")
        need(all(any(x) for x in zip(*wires)),"Zero register")
        need(all(any(x) for x in zip(*images)),"Zero output row")
        naive=sum(sum(x!=0 for x in image) for image in images)-len(self.out)
        return images,naive,largest

def verify(payload,verbose=True):
    z=parse(payload)
    u,v,w=[Layer(z,k,n,m) for k,n,m in (("u",12,65),("v",42,65),("w",65,14))]
    (A,au,mu),(B,bv,mv),(C,cw,mw)=[s.basis()for s in (u,v,w)]
    stages=[len(s.code)for s in (u,v,w)]
    count=sum(stages)
    need(stages==[54,101,106]and count==261 and count<262,"Addition count")
    need(z["complexity"]=={"naive":au+bv+cw,"reduced":count} and au+bv+cw==805,"Stated costs")
    need(len(A[0])==len(B[0])==len(C)==65 and all(any(row)for row in C),"Missing product")
    def canon(t):
        first=next(x for x in t if x)
        return tuple(x*first for x in t)
    terms={(canon(x),canon(y),canon(t))for x,y,t in zip(zip(*A),zip(*B),C)}
    need(len(terms)==65,"Repeated rank term up to sign")
    frequencies=Counter()
    for a,image_a in enumerate(A):
        row,inner_a=divmod(a,6)
        for b,image_b in enumerate(B):
            inner_b,col=divmod(b,7)
            products=[x*y for x,y in zip(image_a,image_b)]
            _,actual=w(products)
            wanted=[0]*14
            if inner_a==inner_b:
                wanted[2*col+row]=1
            need(actual==tuple(wanted),f"Wrong image at A unit {a}, B unit {b}")
            frequencies.update(actual)
    need(frequencies=={1:84,0:6972},"Structure constants")
    if verbose:
        print("Standard integer product, shape",z["n"],"products",len(terms))
        print("Matrix-unit pairs",len(A)*len(B),"entries",sum(frequencies.values()),
              "ones",frequencies[1],"zeros",frequencies[0])
        print("Maximum absolute stored coefficient",mu,mv,mw)
        print("Additions",*stages,"total",count,"naive",au+bv+cw)
        print("SHA-256",hashlib.sha256(payload).hexdigest())
    return z

if __name__=="__main__":
    try:
        verify(Path(sys.argv[1]).read_bytes())
    except (ValueError,KeyError,TypeError,IndexError,OSError,RecursionError,OverflowError) as err:
        print("FAIL",err,file=sys.stderr)
        sys.exit(1)
    print("PASS")
