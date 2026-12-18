import sys,time,os; sys.path.insert(0,'.')
import ckt, satwin
src=sys.argv[1]; seed=int(sys.argv[2]); mins=float(sys.argv[3]); out=sys.argv[4]
plateau=float(sys.argv[5]) if len(sys.argv)>5 else 0.0
i,g,o=ckt.parse(src)
tgt=ckt.target_maj(13)
best=len(g)
dl=time.time()+60*mins
while time.time()<dl:
    i,g,o=satwin.improve(i,g,o,13,lambda v:v==[tgt],iters=200,seed=seed,plateau=plateau,kmin=int(os.environ.get("KMIN",4)),kmax=int(os.environ.get("KMAX",7)),maxin=int(os.environ.get("MAXIN",7)),budget=int(os.environ.get("BUDGET",20000)),deadline=dl,log=lambda s:print(s,flush=True))
    seed+=1000
    if len(g)<best:
        best=len(g); ckt.write(out,i,g,o); print('BEST',best,flush=True)
print('END',best,len(g))
