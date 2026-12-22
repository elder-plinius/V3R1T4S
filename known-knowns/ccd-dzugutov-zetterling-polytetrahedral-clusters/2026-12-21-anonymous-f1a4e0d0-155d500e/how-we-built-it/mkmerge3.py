"""job lines that merge every unpanelled pool: usage mkmerge3.py outdir secs seeds(comma) N...   parents = states at N-3..N+3 from
runs 2026-12-19, 2026-12-20 and this run (never a packaged object, nor states at N within one atom of one), one per distinct energy,
lowest 45, own-N first"""
import sys,os,glob,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')); U=os.path.dirname(R)
O=U+'/2026-12-19-0706'; Y=U+'/2026-12-20-0706'
bad={p+d for p in (195,212,223,231,241,249) for d in (-1,0,1)}
dirs=(O+'/attempts/constructor-carves/states',O+'/attempts/sigma-deep/states',O+'/attempts/sigma-deep/followup',Y+'/attempts/square-triangle/states',
      Y+'/attempts/leads-deep/states',Y+'/attempts/glue-seeds/states',Y+'/attempts/merge/states',R+'/attempts/merge-deep/states',R+'/attempts/tiling-fresh/states')
S={}
for dd in dirs:
    for f in glob.glob(dd+'/*'):
        n=int(re.match(r'\d+',os.path.basename(f))[0])
        if n in bad or f.endswith('.tmp'): continue
        try: e=float(open(f).read().split('\n')[1].split()[1])
        except Exception: continue
        S.setdefault(n,{}).setdefault(round(e,4),f)
od,secs,seeds=sys.argv[1:4]
for s in seeds.split(','):
    for N in map(int,sys.argv[4:]):
        p=[f for k in (0,-1,1,-2,2,-3,3) for e,f in sorted(S.get(N+k,{}).items())[:8 if k==0 else 6]][:45]
        print(f'{N} {secs} {s} {od}/{N}_m{s}',*p)
