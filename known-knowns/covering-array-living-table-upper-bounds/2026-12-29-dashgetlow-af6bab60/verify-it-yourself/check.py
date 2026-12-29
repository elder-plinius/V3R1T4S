"""Run from the package root with Python 3.9+, standard library and C11."""
from pathlib import Path
import hashlib,subprocess,sys,tempfile
if not __debug__: raise RuntimeError("Enable assertions")
def verify():
    for line in Path('SHA256SUMS').read_text().splitlines():
        expected,filename=line.split('  ',1)
        assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==expected, filename
    raw=Path('object/array.txt').read_bytes()
    assert len(raw)==3970*147 and raw.endswith(b'\n')
    lines=raw[:-1].split(b'\n')
    assert len(lines)==3970 and all(len(r)==146 and set(r)<=set(b'0123456789A') for r in lines)
    decimal=b''.join(b' '.join(bytes([x]) if x!=65 else b'10' for x in r)+b'\n' for r in lines)
    digest=hashlib.sha256(decimal).hexdigest()
    assert digest=='19829733fe4ee893224a7f42e9c52e7d5d2cda5190cd536c259d840c75e15881'
    print('Original decimal array SHA-256', digest)
    def run(*args,**kw):
        return subprocess.run(args,check=True,stdout=subprocess.PIPE,text=True,**kw).stdout
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        (t/'array.txt').write_bytes(decimal)
        run('cc','-std=c11','-O3','verify-it-yourself/independent.c','-o',t/'verify')
        print(run(t/'verify','claim',t/'array.txt').splitlines()[0])
        run(sys.executable,'-B','how-we-built-it/build.py',t/'rebuilt.txt')
        assert (t/'rebuilt.txt').read_bytes()==decimal
        print('Byte-identical reconstruction')
        words=run(sys.executable,'-B','how-we-built-it/five.py').splitlines()[2:]
        masks=[l.split()[2] for l in words]
        table=Path('THEOREM.md').read_text().split('~~~text')[1].split('~~~')[0].strip().splitlines()
        assert len(masks)==10 and masks==[''.join(row.split()[2:]) for row in table[1:11]]
        print(run(sys.executable,'-B','verify-it-yourself/check_text.py').strip())
if __name__=='__main__': verify()
