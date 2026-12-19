"""Offline check of A389690 at n=26. Run from the package root."""
from pathlib import Path
from collections import Counter
import subprocess
import tempfile
import sys

N = 26
TOTAL = 1 << (N-1)

def insist(ok, message):
    if not ok:
        raise ValueError(message)

def integer(s):
    insist(s.isascii() and s.isdecimal() and str(int(s)) == s, "decimal token")
    return int(s)

def histogram(lines):
    h = {}
    prev = 0
    for line in lines:
        p, count = map(integer, line.split())
        insist(p > prev and count > 0, "period or count")
        h[p] = count
        prev = p
    insist(sum(h.values()) == TOTAL, "number of move sets")
    return h

def read_object(path):
    rows = path.read_text(encoding="ascii").splitlines()
    insist(rows[:2] == ["sequence A389690", f"n {N}"], "wrong entry")
    def digits(i, label):
        key, *nums = rows[i].split()
        insist(key == label, "expected " + label)
        return [integer(s) for s in nums]
    p, = digits(2, "value")
    insist(digits(3, "sets") == [TOTAL], "wrong size")
    steps = digits(4, "maximising")
    insist(steps and steps == sorted(set(steps)) and steps[0]>0 and steps[-1]==N, "moves")
    bins = histogram(rows[6:])
    insist(digits(5, "histogram") == [len(bins)] and max(bins)==p, "histogram")
    return p,steps,bins

def check_witness(steps,expected):
    # Compute until the first repeated *complete* state; equality is exact.
    g = []
    seen = {}
    while True:
        t = len(g)
        taken = {g[t-d] for d in steps if d <= t}
        v = 0
        while v in taken:
            v += 1
        g.append(v)
        if len(g) < N:
            continue
        state = bytes(g[-N:])
        if state in seen:
            start = seen[state]
            break
        seen[state] = len(g)-N
    p = len(g)-N-start
    insist(p==expected, "period mismatch")
    cycle = bytes(g[start:start+p])
    insist(cycle not in (cycle+cycle)[1:-1], "proper repetition")
    insist(not start or g[start-1]!=g[start+p-1], "transient")
    print("witness",*steps,"onset",start,"least period",p,flush=True)

def engine(executable,n,lo,hi):
    proc = subprocess.run([str(executable),str(n),str(lo),str(hi)],check=True,
                          stdout=subprocess.PIPE,text=True,timeout=180)
    header,*lines = proc.stdout.splitlines()
    return [integer(s) for s in header.split()],lines

def full(name,folder,p,steps,h):
    binary = folder / name
    source = Path("how-we-built-it", name + ".cpp")
    subprocess.run(["c++","-std=c++17","-O3",str(source),"-o",str(binary)],
                   check=True,timeout=120)
    header,lines=engine(binary,3,0,4)
    insist(header==[3,0,4,4,6,0,1] and lines==["2 1","4 1","5 1","6 1"],"n=3")
    # A complete contiguous traversal. Never extrapolate samples.
    totals=Counter()
    largest=0
    least=None
    block=1<<20
    for lo in range(0,TOTAL,block):
        hi=min(TOTAL,lo+block)
        values,lines=engine(binary,N,lo,hi)
        n,begin,end,size,mx,mask,count=values
        insist((n,begin,end,size)==(N,lo,hi,hi-lo) and lo<=mask<hi,"interval")
        chunk=Counter()
        prev=0
        for line in lines:
            key,weight=map(integer,line.split())
            insist(prev<key and weight>0,"interval bins")
            chunk[key]=weight
            prev=key
        insist(sum(chunk.values())==size and max(chunk)==mx and chunk[mx]==count,"header")
        totals.update(chunk)
        if mx>largest:
            largest,least=mx,mask
    insist(largest==p and least==sum(1<<(d-1) for d in steps[:-1]),"maximizer")
    insist(dict(totals)==h, "complete histogram differs")
    print(name, sum(totals.values()),"sets",len(h),"periods",largest,"maximum",h[p],"maximizers",flush=True)

def main():
    p,steps,h = read_object(Path("object/A389690_26.txt"))
    check_witness(steps,p)
    with tempfile.TemporaryDirectory(dir=".") as directory:
        for name in ("window","replay"):
            full(name, Path(directory).resolve(),p,steps,h)
    print("PASS")

if __name__=="__main__":
    try:
        main()
    except Exception as err:
        print(err,file=sys.stderr)
        print("FAIL")
        sys.exit(1)
