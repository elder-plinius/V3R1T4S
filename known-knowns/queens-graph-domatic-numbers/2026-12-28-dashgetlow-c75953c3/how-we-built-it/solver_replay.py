"""Rebuild both inputs. Test the positive controls and both fresh and saved negative proofs."""
import hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path

if not __debug__:
    raise SystemExit('Enable Python assertions')
base=Path(__file__).resolve().parent
solver,trim=(str(Path(f).resolve()) for f in sys.argv[1:])
def run(command,expected=0):
    proc=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=240)
    assert proc.returncode==expected,(command,proc.returncode,proc.stdout[-400:])
    return proc.stdout
def verified(formula,trace):
    assert b's VERIFIED' in run([trim,formula,trace]).splitlines()
def generate(script,*args):
    return run([sys.executable,'-B',script,*args])
def compare(name):
    name=Path(name)
    assert hashlib.sha256(name.read_bytes()).hexdigest()==hashes[name.as_posix()],name

hashes={line.split()[1]:line.split()[0] for line in (base/'proof.sha256').read_text().splitlines()}
with tempfile.TemporaryDirectory() as tmp:
    for sub in ['proof','candidates']:
        shutil.copytree(base/sub,Path(tmp)/sub)
    for name in ['literal.py','lines.py']:shutil.copyfile(base/name,Path(tmp)/name)
    os.chdir(tmp)
    for a,encoder,tag,sign,swap in [('A','generate','shade','phase','5'),('B','lines','holes','sign','20')]:
        p=Path('proof')/a
        for k in ['21','22']:
            generate(p/(encoder+'.py'),k)
            generate(p/(tag+'.py'),k)
            for prefix in ['',tag]: compare(p/(prefix+k+'.cnf'))
        generate(p/(sign+'.py'),'candidates/quarter.txt',swap)
        compare(p/'sat21.cnf')
        pos=run([solver,'-q','--plain','--forcephase','--no-phase',p/'sat21.cnf'],10)
        (p/'sat.out').write_bytes(pos)
        generate('proof/model.py',a,'sat21',p/'sat.out')
        print(a,'SAT 21. Signed and original clauses verified and decoded grid checked.',flush=True)
        cnf=p/(tag+'22.cnf')
        trace=p/(a+'-'+tag+'22-cert.drat')
        compare(trace)
        verified(cnf,trace)
        assert b's UNSATISFIABLE' in run([solver,'-q',cnf,p/'new.drat'],20).splitlines()
        verified(cnf,p/'new.drat')
        print(a,'UNSAT 22. Supplied and regenerated DRAT proofs verified.',flush=True)
print('PASS')
