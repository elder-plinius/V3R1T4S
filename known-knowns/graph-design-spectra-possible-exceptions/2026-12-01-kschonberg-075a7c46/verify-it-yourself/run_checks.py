"""Portable complete semantic/LRAT audit; downloads only pinned public data."""
import gzip,hashlib,json,os,runpy,shutil,subprocess,sys,tempfile
from pathlib import Path
def main():
 if os.name=='posix':
  import resource
  if hasattr(os,'sched_getaffinity'):
   allowed=os.sched_getaffinity(0);os.sched_setaffinity(0,{min(allowed)})
  os.nice(10)
  cap=512*1024*1024
  resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
  resource.setrlimit(resource.RLIMIT_CPU,(120,120))
  resource.setrlimit(resource.RLIMIT_FSIZE,(128*1024*1024,128*1024*1024))
 package=Path(__file__).resolve().parents[1]
 # Integrity is a first check; all mathematical verification is still executed.
 for line in (package/'SHA256SUMS').read_text().splitlines():
  expected,name=line.split('  ',1)
  if hashlib.sha256((package/name).read_bytes()).hexdigest()!=expected:raise ValueError('Package file integrity mismatch: '+name)
 with tempfile.TemporaryDirectory(prefix='check-',dir=package) as directory:
  temp=Path(directory);(temp/'object').mkdir();(temp/'sources').mkdir()
  shutil.copy2(package/'how-we-built-it/rebuild.py',temp/'rebuild.py')
  builder=runpy.run_path(str(temp/'rebuild.py'));source=builder['fetch_source']();models=builder['rebuild_models'](source)
  (temp/'sources/cub12.g6').write_bytes(source)
  (temp/'sources/cubic-source-record.json').write_text(json.dumps({'url':builder['SOURCE_URL'],'sha256':builder['SOURCE_HASH'],'http_status':200})+'\n')
  (temp/'object/cubic-models.json').write_text(json.dumps(models)+'\n')
  for name in ['cases.jsonl','tree.jsonl']:(temp/'object'/name).write_bytes(gzip.decompress((package/'object'/(name+'.gz')).read_bytes()))
  for name in ['n10-tree.cnf','n10-tree.lrat']:shutil.copy2(package/'object'/name,temp/'object'/name)
  shutil.copy2(package/'verify-it-yourself/independent_check.py',temp/'independent_check.py')
  result=subprocess.run([sys.executable,str(temp/'independent_check.py'),str(temp)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
  print(result.stdout,end='')
  if result.returncode:raise ValueError('Independent semantic/LRAT check failed')
 print('PASS')
if __name__=='__main__':
 try:main()
 except Exception as error:print(str(error));print('FAIL');raise SystemExit(1)
