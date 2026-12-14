"""Check the complete frozen object, then its literal semantics and LRAT."""
import hashlib,re,runpy,sys
from pathlib import Path,PurePosixPath
if not __debug__:
    raise RuntimeError("verification requires assertions; do not use -O")
def main():
    obj=Path(__file__).resolve().parents[1]/'object'
    listed=set()
    for line in (obj/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        relative=PurePosixPath(name)
        assert re.fullmatch('[0-9a-f]{64}',digest) and not relative.is_absolute() and '..' not in relative.parts and '\\' not in name
        assert name not in listed and str(relative)==name
        file=obj.joinpath(*relative.parts)
        assert file.is_file() and hashlib.sha256(file.read_bytes()).hexdigest()==digest,'frozen object integrity mismatch: '+name
        listed.add(name)
    assert listed=={p.relative_to(obj).as_posix() for p in obj.rglob('*') if p.is_file() and p!=obj/'SHA256SUMS'}
    program=obj/'run_checks.py'
    sys.argv=[str(program),*sys.argv[1:]]
    runpy.run_path(str(program),run_name='__main__')

if __name__=='__main__':
    try:main()
    except (AssertionError,ValueError,KeyError,EOFError) as error:
        print('REJECT: '+(str(error) or type(error).__name__))
        print('FAIL')
        raise SystemExit(1)
