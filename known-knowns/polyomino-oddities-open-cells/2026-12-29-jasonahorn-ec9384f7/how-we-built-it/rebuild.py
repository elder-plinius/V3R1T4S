"""Exact single-item replay of the historical queue. Not a request to continue the queue."""
import hashlib,json,subprocess,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent;src=here/'core.cpp'
def sha(raw):return hashlib.sha256(raw).hexdigest()
print('core.cpp',sha(src.read_bytes()))
mask='#../###/.#./##.'
with tempfile.TemporaryDirectory() as d:
    exe=str(Path(d)/'core')
    print(subprocess.check_output(['g++','--version'],text=True).splitlines()[0])
    subprocess.run(['g++','-std=c++17','-march=native','-O3','-Wall','-Wextra','-Wpedantic','-o',exe,str(src)],check=True)
    lines=subprocess.check_output([exe,mask,'17','17','41','80000000','1'],text=True).splitlines()
print(lines[0]);tiles=[]
for line in lines[1:]:
    v=list(map(int,line.split()));assert len(v)==14;tiles.append([list(p) for p in zip(v[::2],v[1::2])])
raw=(json.dumps(dict(mask=mask,centre=[0,0],figure=sorted(sum(tiles,[])),k=len(tiles),tiles=tiles))+'\n').encode()
print(len(raw),sha(raw))
if sha(raw)!='ec9384f7a6c6cf15347ff07790043b54dc31ef0a64052e23284f9a6160d74157' or raw!=Path(sys.argv[1]).read_bytes():raise SystemExit('different endpoint')
if len(sys.argv)>2:
    with open(sys.argv[2],'xb') as f:f.write(raw)
print('PASS')
