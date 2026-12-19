"""Optional replay: all smaller rows and 400 deterministic individual inputs."""
from collections import Counter
from pathlib import Path
import hashlib
import random
import subprocess
import tempfile
from reference import exact

# 1-22 from Rui Yao's entry. The next three were reported by DmitrL-dev in #781.
values=[None,2,4,6,8,10,12,22,25,28,58,54,87,114,144,189,336,306,456,728,1178,1180,4464,3570,3680,4104]
old23="760aabce6a540d00660f1e4ab4a243b83a5d6e3640773d6497d67ea630bc00ac"

def check(ok,what):
    if not ok:
        raise ValueError(what)

def run(binary,n,lo,hi):
    raw=subprocess.check_output([str(binary),str(n),str(lo),str(hi)],timeout=180)
    header,*lines=raw.decode("ascii").splitlines()
    k,a,b,size,maximum,witness,count=map(int,header.split())
    check((n,lo,hi,hi-lo)==(k,a,b,size) and a<=witness<b,"coverage")
    hist=dict(tuple(map(int,l.split())) for l in lines)
    check(len(hist)==len(lines) and min(hist)>0 and min(hist.values())>0,"histogram")
    check(sum(hist.values())==size and maximum==max(hist) and count==hist[maximum],"extremum")
    return raw,maximum,witness,hist

def moves(n,mask):
    return [s for s in range(1,n) if mask & 2**(s-1)] + [n]

def compare(bins,n,lo,hi):
    x=run(bins[0],n,lo,hi)
    y=run(bins[1],n,lo,hi)
    check(x==y,("disagreement",n,lo,hi))
    return x[1:]

def main():
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        binaries=[]
        for name in ("window","replay"):
            out=Path(tmp).resolve()/name
            subprocess.run(["c++","-std=c++17","-O3",str(Path(__file__).with_name(name+".cpp")),
                            "-o",str(out)],check=True,timeout=120)
            binaries.append(out)
        for mask in random.Random(389690).sample(range(1<<25),400):
            p,w,h=compare(binaries,26,mask,mask+1)
            check(w==mask and h=={p:1} and exact(moves(26,mask))[1]==p,"direct calibration")
        print("400 diagnostic masks passed",flush=True)
        for n in range(1,26):
            stop=2**(n-1)
            block=2**18
            complete=Counter()
            top=0
            for lo in range(0,stop,block):
                p,w,h=compare(binaries,n,lo,min(stop,lo+block))
                if p>top:
                    top=p
                    winner=w
                complete.update(h)
            check(top==values[n] and sum(complete.values())==stop,"prior result")
            check(exact(moves(n,winner))[1]==top,"prior witness")
            if n==23:
                hist="".join(f"{k} {v}\n" for k,v in sorted(complete.items()))
                check(hashlib.sha256(hist.encode()).hexdigest()==old23,"n=23 distribution")
            print(n,stop,len(complete),top,complete[top],flush=True)
        print("PASS")
if __name__=="__main__":
    main()
