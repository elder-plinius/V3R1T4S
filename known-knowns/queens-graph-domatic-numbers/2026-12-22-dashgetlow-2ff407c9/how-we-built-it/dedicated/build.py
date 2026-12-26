import hashlib, pathlib, subprocess, tarfile, os
from pathlib import Path as P
os.chdir(P(__file__).resolve().parent)
tool=P('../2026-12-19-q12-adjudication/tools')
archive=tool/'cadical.tar.gz'
if hashlib.sha256(archive.read_bytes()).hexdigest()!='abfe890aa4ccda7b8449c7ad41acb113cfb8e7e8fbf5e49369075f9b00d70465':
    raise RuntimeError('source checksum mismatch')
src=tool/'cadical-rel-2.1.3/src'
with tarfile.open(archive,'r:gz') as f:
    for p in sorted(src.iterdir()):
        if p.is_file() and p.suffix in ['.cpp','.h','.hpp','.c']:
            if f.extractfile('cadical-rel-2.1.3/src/'+p.name).read()!=p.read_bytes():raise RuntimeError(str(p))
b=P('obj')
b.mkdir(exist_ok=True)
obj=[]
for p in sorted(src.glob('*.cpp')):
    if p.name in ('cadical.cpp','mobical.cpp'):continue
    o=b/(p.stem+'.o')
    print(p.name,flush=True)
    subprocess.run(['clang++','-std=c++17','-O3','-DNDEBUG','-DNBUILD','-DNCLOSEFROM','-c',str(p),'-o',str(o)],check=True,timeout=90)
    obj.append(str(o))
subprocess.run(['ar','rcs','libcadical.a',*obj],check=True)
print('built unchanged CaDiCaL 2.1.3 library',len(obj))
