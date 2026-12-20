"""Exact singleton checks. Run in the packet root. See how-we-built-it/PREREG.md."""
from pathlib import Path
import random
import subprocess
import tempfile
import sys

N=27
SIZE=1 << (N-1)
def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def score(m):
    # Decode by walking positions in the *printed* binary numeral, from the left.
    moves=[N]+[N-i-1 for i,c in enumerate(format(m,"026b")) if c=='1']
    g=bytearray()
    seen={}
    while True:
        k=len(g)
        reachable={g[k-d] for d in moves if k>=d}
        v=0
        while v in reachable:
            v+=1
        g.append(v)
        if len(g)>=N:
            w=bytes(g[-N:])
            if w in seen:
                return seen[w]-N,len(g)-seen[w]
            seen[w]=len(g)

def single(program,m,p):
    s=subprocess.run([str(program),str(N),str(m),str(m+1)],
                     check=True,capture_output=True,text=True,timeout=60)
    expected=f"{N} {m} {m+1} 1 {p} {m} 1\n{p} 1\n"
    need(s.stdout==expected and not s.stderr,"wrong single-mask result")

def check(obj,bins):
    lines=obj.read_text().splitlines()
    need(lines[:2]==["sequence A389690","n 27"],"wrong sequence")
    moves=list(map(int,lines[4].split()[1:]))
    need(moves==sorted(set(moves)) and moves[-1]==N and moves[0]>=1,"bad moves")
    real=sum(1<<(d-1) for d in moves[:-1])
    values=random.Random(38969027).sample(range(SIZE),400)
    need(len(set(values))==400,"control labels")
    scores=[]
    for m in values+[real]:
        mu,p=score(m)
        for b in bins:
            single(b,m,p)
        scores.append(p)
    need(lines[2]==f"value {scores[-1]}","real wrong")
    high=max(scores[:-1])
    status="yes" if scores[-1]>high else "no"
    print("controls:",len(values))
    print("best_control:",high)
    print("real:",scores[-1])
    print("real_beats_all_controls:",status)
    print("command: python3 -B how-we-built-it/control_check.py")
    need(status=='yes',"extra screen failed")

if __name__=="__main__":
    if len(sys.argv)==4:
        obj,*bins=[Path(s).resolve(strict=True) for s in sys.argv[1:]]
        check(obj,bins)
    else:
        need(len(sys.argv)==1,"unexpected arguments")
        with tempfile.TemporaryDirectory(dir=".") as temp:
            bins=[]
            for name in ("window","replay"):
                exe=Path(temp).resolve()/name
                subprocess.run(["c++","-O3","-std=c++17",f"how-we-built-it/{name}.cpp","-o",str(exe)],check=True,timeout=90)
                bins.append(exe)
            check(Path("object/A389690_27.txt"),bins)
