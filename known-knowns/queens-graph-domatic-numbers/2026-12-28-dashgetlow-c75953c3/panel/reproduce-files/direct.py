from board import *
import time,subprocess,json
def command(cmd,expected=0,log=None,timeout=180):
    print(time.ctime(),cmd,flush=True)
    fp=open(log,'wb') if log else None
    with subprocess.Popen(list(map(str,cmd)),stdout=fp,stderr=subprocess.STDOUT) as child:
        print('pid',child.pid,flush=True)
        try:rc=child.wait(timeout)
        except BaseException:
            child.kill()
            raise
    if fp:
        fp.close()
        print(log,Path(log).read_bytes()[:44],Path(log).read_bytes()[-120:],flush=True)
    print(time.ctime(),'exit',rc,flush=True)
    assert rc==expected

def cnf_ok(path,truth):
    with path.open() as stream:
        p,cn,n,m=next(stream).split()
        assert p=='p' and cn=='cnf'
        assert set(range(1,int(n)+1))=={abs(z) for z in truth if abs(z)<=int(n)}
        for j,line in enumerate(stream,1):
            lits=list(map(int,line.split()))
            assert lits.pop()==0 and any(z in truth for z in lits)
        assert int(m)==j
        print(path,n,m,'satisfied')
def read_model(path):
    lines=path.read_text().splitlines()
    assert 's SATISFIABLE' in lines
    vs=[int(z) for row in lines if row.startswith('v ') for z in row.split()[1:]]
    assert vs.pop()==0 and sorted(abs(z) for z in vs)==list(range(1,len(vs)+1))
    return set(vs)
def validate(side,path,interval=False):
    root=claim/'proof'/('range' if interval else side)
    truth=read_model(path)
    if interval:
        cnf_ok(root/(side+'.cnf'),truth)
        cnf_ok(root/(side+'21.cnf'),truth)
        stored=load(root/(side+'-decoded.txt'))
    else:
        cnf_ok(root/'sat21.cnf',truth)
        flip=set(json.loads((root/'flip.json').read_text()))
        truth={-z if abs(z) in flip else z for z in truth}
        for name in ['21','shade21' if side=='A' else 'holes21']:
            cnf_ok(root/(name+'.cnf'),truth)
        stored=load(root/'sat21-decoded.txt')
    labels=[]
    for v in range(169):
        def cell(c):
            if c<21:
                if side=='B': return 1+v*21+c
                return 1+169*(c if interval else (c-1)%21)+v
            return (5544+(c-21)*169+v if side=='A' else 6862+(c-21)*245+v)
        a,=[c for c in range(37 if interval else 21) if cell(c) in truth]
        labels.append(a)
    grid=[labels[i:i+13] for i in range(0,169,13)]
    assert grid==stored
    original=sum(load(claim/'candidates/quarter.txt'),[])
    if not interval:
        assert labels==[({5:0,0:5}.get(c,c) if side=='A' else c) for c in original]
    else:
        labelsWithFlags=([0]+list(range(21,37)) if side=='A' else list(range(37)))
        for offset,s in enumerate(labelsWithFlags):
            assert ((8248 if side=='A' else 10782)+offset in truth)==(s in labels)
    print(path,'decoded',check(grid))
def run():
    for side,stem in [('A','shade'),('B','holes')]:
        r=claim/'proof'/side
        src=r/(stem+'22.cnf')
        trace=r/(side+'-'+stem+'22-cert.drat')
        for j in [1,2]:
            fresh=Path(f'{side}-{j}.drat')
            out=Path(f'{side}-{j}-solve.log')
            command([claim/'tools/cadical','-q',src,fresh],20,out)
            assert 's UNSATISFIABLE' in out.read_text().splitlines()
            assert fresh.read_bytes()==Path(f'{side}-1.drat').read_bytes()
        print('saved trace byte identical to fresh?',trace.read_bytes()==fresh.read_bytes())
        for j,q in enumerate([trace,Path(f'{side}-1.drat'),fresh]):
            out=Path(f'{side}-{j}-verify.log')
            command([claim/'tools/drat-trim',src,q],0,out)
            assert 's VERIFIED' in out.read_text().splitlines()
        saved=claim/f'jobs/{side}-sat21-ctrl.out'
        for j in [1,2]:
            out=Path(f'{side}-{j}-sat.log')
            command([claim/'tools/cadical','-q','--plain','--forcephase','--no-phase',r/'sat21.cnf'],10,out)
            assert read_model(out)==read_model(saved)
            validate(side,out)
        validate(side,saved)
        validate(side,claim/f'jobs/range-sat-{side}.out',True)
if __name__=='__main__':run()
