"""Check the literal covering property and the identity of the archived witness."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import subprocess, sys

def check():
    base=Path(__file__).resolve().parent.parent
    raw=(base/'object/array.txt').read_bytes()
    rows=[r.split() for r in raw.splitlines()]
    if len(rows)!=339 or any(len(r)!=37 or set(r)-set(b'0 1 2 3 4'.split()) for r in rows):
        raise ValueError('Expected 339 rows and 37 entries from 0 to 4')
    columns=list(zip(*rows))
    triples=0
    for i,j,k in combinations(range(37),3):
        if len(set(zip(columns[i],columns[j],columns[k])))!=125:
            raise ValueError(f'Incomplete on zero-based columns {i},{j},{k}')
        triples+=1
    print('Column triples',triples,'interactions covered',triples*125)
    digest=sha256(raw).hexdigest()
    if digest!='2c0df7519abe239845a9327d32334f66e219bf43fd5c9c4a7a9219e576cd5f51':
        raise ValueError('Wrong array digest')
    print('SHA-256',digest)
    rebuilt=subprocess.check_output([sys.executable,'-B',str(base/'how-we-built-it/rebuild339.py')],timeout=20)
    if rebuilt!=raw: raise ValueError('Reconstruction differs')
    print('Rebuilt byte for byte')

if __name__=='__main__':
    try: check()
    except Exception as exc:
        print(exc)
        print('FAIL')
        sys.exit(1)
    print('PASS')
