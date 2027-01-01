"""python3 evidence/px_table.py MSE_RESULTS_DIR LOG_DIR META_DB [INSTANCE]   (standard library only)
For each public MSE 2026 run of PX-TT-Open-WBO-Inc on a single-cell-dna-sequencing file (logs in LOG_DIR, from logs.zip, Zenodo record 21358014):
the last printed cost, whether that value came out of the solver's crossover step, whether an assignment was printed, and the verdict in the MSE results.
For files whose optimum is known (meta.db, optimal_cost) it marks printed values below the optimum: no valid assignment can have them.
With INSTANCE (the 259e7a54b9 file) it also checks every assignment printed for that file against the clauses."""
import csv,glob,lzma,os,re,sqlite3,sys
res,logs,meta=sys.argv[1:4]; T={}; db=sqlite3.connect(':memory:'); db.executescript(open(meta).read()); OPT={h:int(o) for h,o in db.execute("select hash,optimal_cost from features where family='single-cell-dna-sequencing' and optimal_cost!='unknown'")}; low=0
for lim in ('60','300','1707'):
    with open(f'{res}/2026-anytime-weighted-{lim}s.csv') as f:
        R=csv.reader(f); head=next(R); k=[i for i,x in enumerate(head) if x.strip()=='PX-TT-Open-WBO-Inc']; assert len(k)==1,(lim,head)
        for r in R: T[r[0].split('.')[0],lim]=r[k[0]]
V=[]; n=bad=0
print('limit instance    last printed cost   from crossover  assignment printed  MSE verdict')
for p in sorted(glob.glob(logs+'/*.o*')):
    m=re.match(r'ANYTIME-W_(\d+)_PX-TT-Open-WBO-Inc_([0-9a-f]{32})',os.path.basename(p)); lim,h=m[1],m[2]
    t=(lzma.open(p,'rt',errors='replace') if p.endswith('.xz') else open(p,errors='replace')).read()
    o=[int(x) for x in re.findall(r'^o (\d+)\s*$',t,re.M)]; last=o[-1]
    x=re.search(r'crossover, costo: %d\b'%last,t) is not None; v=re.search(r'^v (.*)$',t,re.M); d=T[h,lim]
    print(f'{lim:>5} {h[:10]} {last:>20}   {"yes" if x else "no ":<14}  {"yes" if v else "no":<18}  {d:<16}'+(f'  known optimum {OPT[h]}'+('  PRINTED VALUE IS BELOW THE OPTIMUM' if last<OPT[h] else '') if h in OPT else '')); low+=h in OPT and x and last<OPT[h]
    if x and d!='no-sol': n+=1; bad+=d=='incorrect'
    if v and h.startswith('259e7a54b9'): V.append((lim,last,v[1].split()))
print(f'runs that ended on a crossover value and were judged: {n}; judged incorrect: {bad}; below a known optimum: {low}')
if len(sys.argv)>4:
    for lim,last,v in V:
        s=''.join(v) if len(v)==1 else None; val=[None]+([c=='1' for c in s] if s else [int(c)>0 for c in v]); hard=broken=cost=0; top=None
        for l in lzma.open(sys.argv[4],'rt'):
            if l[0]=='c' or not l.strip(): continue
            t=l.split()
            if t[0]=='p': top=int(t[4]); continue
            ok=any(val[abs(int(z))]==(int(z)>0) for z in t[1:-1])
            if t[0]=='h' or (top and int(t[0])>=top): hard+=1; broken+=not ok
            else: cost+=0 if ok else int(t[0])
        print(f'259e7a54b9, {lim} s run: printed cost {last}; its printed assignment breaks {broken} of {hard} hard clauses and has real cost {cost}')
