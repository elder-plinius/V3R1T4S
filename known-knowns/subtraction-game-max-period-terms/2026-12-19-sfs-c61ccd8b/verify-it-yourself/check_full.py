"""Standalone, offline verification of one enumerated row, with no trust in stored totals."""
from collections import Counter
from pathlib import Path
import sys
import subprocess
import tempfile
from witness import verify

N=27
TOTAL=1 << (N-1)
BLOCK=1 << 20
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/"how-we-built-it"
OBJ=ROOT/"object"/"A389690_27.txt"

def need(predicate,msg):
    if not predicate:
        raise ValueError(msg)

def decimal(s):
    need(s.isascii() and s.isdecimal() and str(int(s))==s,"expected decimal")
    return int(s)

def counts(lines,total):
    result={}
    last=0
    for line in lines:
        k,w=map(decimal,line.split())
        need(line==f"{k} {w}" and k>last and w>0,"invalid count")
        result[k]=w
        last=k
    need(sum(result.values())==total,"incomplete counts")
    return result

def read_object():
    raw=OBJ.read_bytes()
    rows=raw.decode('ascii').splitlines()
    need(raw==('\n'.join(rows)+'\n').encode('ascii'),"line endings")
    need(rows[:2]==['sequence A389690','n 27'] and len(rows)>6,"wrong row")
    def numbers(i,tag):
        key,*s=rows[i].split()
        need(key==tag and rows[i]==' '.join([key]+s),"bad "+tag)
        return list(map(decimal,s))
    p,=numbers(2,"value")
    need(numbers(3,"sets")==[TOTAL],"wrong set count")
    moves=numbers(4,"maximising")
    need(moves==sorted(set(moves)) and moves[-1]==N and min(moves)>=1,"illegal move set")
    h=counts(rows[6:],TOTAL)
    need(max(h)==p and numbers(5,"histogram")==[len(h)],"histogram header")
    return p,moves,h

def call(exe,n,lo,hi):
    proc=subprocess.run([str(exe),str(n),str(lo),str(hi)],text=True,
                        capture_output=True,check=True,timeout=120)
    need(not proc.stderr,"program error")
    header,*rows=proc.stdout.splitlines()
    width,start,end,done,peak,witness,freq=map(decimal,header.split())
    need([width,start,end,done]==[n,lo,hi,hi-lo] and lo<=witness<hi,"coverage")
    h=counts(rows,done)
    need(max(h)==peak and h[peak]==freq,"interval max or multiplicity")
    return peak,witness,h

def check(exe,p,moves,expected):
    for m,q in enumerate([6,2,5,4]):
        need(call(exe,3,m,m+1)==(q,m,{q:1}),"n=3")
    for m,q in [(0,2*N),(TOTAL-1,N+1)]:
        need(call(exe,N,m,m+1)==(q,m,{q:1}),"extreme move sets")
    combined=Counter()
    top=0
    least=None
    for start in range(0,TOTAL,BLOCK):
        stop=min(TOTAL,start+BLOCK)
        q,m,bins=call(exe,N,start,stop)
        combined.update(bins)
        if q>top:
            top,least=q,m
        if (stop//BLOCK)%16==0:
            print(exe.name,"through",stop,flush=True)
    need(top==p and dict(combined)==expected,"exhaustive counts differ")
    need(least==sum(2**(d-1) for d in moves[:-1]),"wrong first maximiser")
    print(exe.name,"sets",sum(combined.values()),"bins",len(combined),
          "maximum",top,"multiplicity",combined[top],flush=True)

def main():
    p,moves,h=read_object()
    mu,shorter=verify(moves,p)
    print("witness",*moves,"onset",mu,"period",p,
          "proper divisor shifts rejected",len(shorter),flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT) as d:
        paths=[]
        for name in ["window","replay"]:
            exe=Path(d)/name
            subprocess.run(["c++","-std=c++17","-O3",str(BUILD/(name+".cpp")),
                            "-o",str(exe)],check=True,timeout=90)
            check(exe,p,moves,h)
            paths.append(str(exe))
        subprocess.run([sys.executable,"-I","-B",str(BUILD/"control_check.py"),str(OBJ),*paths],
                       check=True,timeout=150)
    print("PASS")

if __name__=="__main__":
    try:
        main()
    except Exception as e:
        print(str(e),file=sys.stderr)
        print("FAIL")
        sys.exit(1)
