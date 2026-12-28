"""Optional reconstruction. Compare bytes, not sorted or normalized lines. Run from the package root."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def run(args, cwd):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE).stdout


def main():
    src = Path('how-we-built-it').resolve()
    obj = Path('object/lines.txt').read_bytes()
    mode = sys.argv[1:]
    if mode not in (['compact'], ['cover'], ['from-seed']):
        sys.exit('usage: python3 -B how-we-built-it/rebuild.py compact|cover|from-seed')
    python = [sys.executable, '-B']
    with tempfile.TemporaryDirectory(prefix='pent-build.', dir='.') as d:
        work = Path(d).resolve()
        if mode == ['compact']:
            rebuilt = run(python + [src/'expand.py', src/'bases.txt'], work)
        else:
            core = src/'core.txt'
            if mode == ['from-seed']:
                (work/'attempts/backwards').mkdir(parents=True)
                run(python + [src/'boundary.py'], work)
                run(python + [src/'core.py', 'attempts/backwards/core.json', 'core.txt'], work)
                if (work/'core.txt').read_bytes() != core.read_bytes():
                    sys.exit('Core mismatch: check Python shuffle version or use cover mode.')
                core = work/'core.txt'
            exe = work/'cover'
            run(['g++', '-std=c++17', '-O2', src/'cover.cpp', '-o', exe], work)
            log = run([exe, '41233', '41234', '0', '30000000', '1000000', 'result', core], work)
            if b'CANDIDATE result seed=41233' not in log:
                sys.exit('No candidate found.')
            rebuilt = (work/'result.lines').read_bytes()
        if rebuilt != obj:
            sys.exit('Certificate mismatch.')
        print('MATCH', mode[0], 'bytes', len(obj), 'sha256', hashlib.sha256(obj).hexdigest())


if __name__ == '__main__':
    main()
