"""job lines that merge every unpanelled pool: usage mkmerge.py outdir secs seeds(comma) N...   parents = the states of both
runs at N-3..N+3 (no packaged object, no beam output), one per distinct energy, lowest 45, own-N first"""
import sys,os,glob,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); O=os.path.join(os.path.dirname(R),'2026-12-19-0706'); bad={195,212,223,241,249}
F=[f for d in (O+'/attempts/constructor-carves/states',O+'/attempts/sigma-deep/states',O+'/attempts/sigma-deep/followup',R+'/attempts/square-triangle/states',R+'/attempts/leads-deep/states',R+'/attempts/glue-seeds/states',R+'/attempts/merge/states') for f in glob.glob(d+'/*')]
S={}
for f in F:
    n=int(re.match(r'\d+',os.path.basename(f))[0])
    if n in bad or f.endswith('.tmp'): continue
    S.setdefault(n,{}).setdefault(round(float(open(f).read().split('\n')[1].split()[1]),4),f)
od,secs,seeds=sys.argv[1:4]
for s in seeds.split(','):
    for N in map(int,sys.argv[4:]):
        p=[f for k in (0,-1,1,-2,2,-3,3) for e,f in sorted(S.get(N+k,{}).items())[:8 if k==0 else 6]][:45]
        print(f'{N} {secs} {s} {od}/{N}_m{s}',*p)
