"""Regenerate both encodings and check SAT and UNSAT controls. Run after the geometric check."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,subprocess as sp,sys,hashlib
if not __debug__:raise RuntimeError('Enable Python assertions')
src=Path(__file__).resolve().parent
cad,trim=[str(Path(a).resolve(strict=True)) for a in sys.argv[1:]]
def run(*args,rc=0,output=None):
 v=sp.run(args,stdout=sp.PIPE,stderr=sp.STDOUT,cwd=w)
 if v.returncode!=rc:raise RuntimeError((args,v.returncode,v.stdout[-500:]))
 if output:output.write_bytes(v.stdout)
 return v.stdout
def check(a,k):
 f=w/'proof'/(a+str(k)+'.cnf')
 gen=src/'attempts/sat/code'/(a+'.py')
 if a=='B':
  # Freeze line order only for the numbering of witness variables in the proof.
  order=[(3, -5), (3, -1), (3, -2), (3, 4), (3, 1), (3, 7), (3, 10), (0, 2), (0, 5), (2, 2), (1, 0), (1, 6), (0, 8), (2, 5), (1, 3), (1, 9), (2, 11), (2, 8), (2, 14), (1, 12), (0, 11), (2, 17), (2, 23), (3, -12), (2, 20), (3, -9), (3, -3), (3, -6), (3, 0), (3, 3), (3, 9), (3, 6), (3, 12), (0, 1), (0, 7), (2, 4), (1, 2), (0, 4), (2, 1), (2, 7), (1, 5), (1, 11), (0, 10), (2, 10), (1, 8), (2, 16), (2, 13), (2, 19), (3, -10), (2, 22), (3, -7), (3, -4), (3, 2), (3, 5), (3, 11), (3, 8), (0, 0), (1, 1), (0, 3), (2, 0), (0, 9), (1, 4), (0, 6), (2, 3), (2, 9), (1, 7), (0, 12), (2, 6), (2, 12), (1, 10), (2, 18), (2, 15), (2, 21), (3, -8), (2, 24), (3, -11)]
  assert len(order)==len(set(order))==76
  code=gen.read_text()
  pattern='set(y for p in P for y in lines(*p))'
  assert code.count(pattern)==1
  code=code.replace(pattern,'ordered_lines').replace('L={s:',f'ordered_lines={order!r}\nassert set(ordered_lines)=={pattern}\nL={{s:')
  gen=w/'B-numbered.py'
  gen.write_text(code)
 run(sys.executable,'-B',str(gen),str(k))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==expected[f.name]
 if k==22:
  out=run(cad,'-q','--plain','--forcephase','--no-phase',str(f),rc=10,output=f.with_suffix('.out'))
  assert b's SATISFIABLE' in out.splitlines()
 else:
  proof=f.with_suffix('.drat')
  out=run(cad,'-q',str(f),str(proof),rc=20)
  assert b's UNSATISFIABLE' in out.splitlines()
  for p in (src/'proof'/(a+'.drat'),proof):
   assert b's VERIFIED' in run(trim,str(f),str(p)).splitlines()
  print(a,'23 UNSAT, saved and fresh proofs VERIFIED')
expected={s.split()[1]:s.split()[0] for s in (src/'cnf.sha256').read_text().splitlines()}
with TemporaryDirectory() as tmp:
 w=Path(tmp);(w/'proof').mkdir();(w/'data').mkdir()
 shutil.copyfile(src.parent/'object/board.txt',w/'board.txt')
 for name in ('pivot','suffix'):
  run('c++','-std=c++17','-O3',str(src/'attempts/census/code'/(name+'.cpp')),'-o',str(w/name))
  run(str(w/name),*(['13','7'] if name=='pivot' else []))
 print(run(sys.executable,'-B',str(src/'attempts/census/code/check.py')).decode().strip())
 for a in 'AB':
  for k in (22,23):check(a,k)
 print(run(sys.executable,'-B',str(src/'attempts/sat/code/models.py'),'proof').decode().strip())
print('PASS')
