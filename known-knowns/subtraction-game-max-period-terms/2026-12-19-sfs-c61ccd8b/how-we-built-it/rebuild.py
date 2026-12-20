"""Rebuild a row without consulting the answer file. Use from package root."""
from pathlib import Path
from collections import Counter
import sys,subprocess,tempfile,hashlib
import argparse

def need(cond,why):
    if not cond: raise ValueError(why)

def build(program,n,bits=18):
    count=1 << (n-1)
    h=Counter()
    first=None
    best=0
    for lo in range(0,count,1<<bits):
        hi=min(lo+(1<<bits),count)
        rows=subprocess.run([str(program),str(n),str(lo),str(hi)],stdout=subprocess.PIPE,
                            text=True,check=True,timeout=90).stdout.splitlines()
        v,a,b,mxsize,p,mask,freq=map(int,rows[0].split())
        need((v,a,b,mxsize)==(n,lo,hi,hi-lo) and lo<=mask<hi,"interval")
        part={}
        last=0
        for row in rows[1:]:
            q,w=map(int,row.split())
            need(w>0 and q>last,"counts")
            part[q]=w
            last=q
        need(last==p and part[p]==freq and sum(part.values())==hi-lo,"totals")
        h.update(part)
        if p>best: first,best=mask,p
    need(sum(h.values())==count,"row")
    steps=[str(d) for d in range(1,n) if first & (1<<(d-1))]+[str(n)]
    header=["sequence A389690",f"n {n}",f"value {best}",f"sets {count}",
            "maximising "+" ".join(steps),f"histogram {len(h)}"]
    table=''.join(f"{k} {h[k]}\n" for k in sorted(h))
    return ('\n'.join(header)+'\n'+table).encode('ascii'),best,hashlib.sha256(table.encode('ascii')).hexdigest()

def main():
    args=argparse.ArgumentParser()
    args.add_argument('name',choices=['window','replay'])
    args.add_argument('--earlier',action='store_true',help='reproduce earlier maxima and selected histogram hashes')
    opt=args.parse_args()
    with tempfile.TemporaryDirectory(dir=".") as d:
        binary=Path(d).resolve()/opt.name
        subprocess.run(['c++','-std=c++17','-O3',str(Path(__file__).with_name(opt.name+'.cpp')),'-o',str(binary)],check=True,timeout=90)
        if opt.earlier:
            rows=Path(__file__).with_name('earlier.txt').read_text().splitlines()
            need(len(rows)==26,"earlier row count")
            for i,line in enumerate(rows,1):
                n,p,digest=line.split()
                need(int(n)==i,"earlier row order")
                _,v,h=build(binary,i)
                need(v==int(p) and (digest=='-' or digest==h),"earlier result mismatch")
                print(i,v,h if digest!='-' else '-',flush=True)
            print('PASS')
        else:
            sys.stdout.buffer.write(build(binary,27)[0])
if __name__=='__main__':main()
