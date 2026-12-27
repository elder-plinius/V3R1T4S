"""Exhaustive closed-neighborhood check by walking all eight directions."""
from itertools import product

BOARD = set(product(range(12),repeat=2))

def rays(square):
    for dr,dc in product((-1,0,1),repeat=2):
        if dr or dc:
            r,c = square
            while True:
                r += dr
                c += dc
                if (r,c) not in BOARD:
                    break
                yield (r,c)

def check(parts):
    if len(parts) != 19:
        raise ValueError("class count")
    owner = {}
    for k,part in enumerate(parts):
        if not part:
            raise ValueError("empty class")
        for square in part:
            if len(square)!=2 or any(type(v) is not int for v in square) or square not in BOARD:
                raise ValueError("invalid square")
            if square in owner:
                raise ValueError("duplicate square")
            owner[square] = k
    if set(owner) != BOARD:
        raise ValueError("uncovered square")
    failures = []
    total,edges = 0,0
    for square in sorted(BOARD):
        neighbors = list(rays(square))
        if len(set(neighbors)) != len(neighbors) or square in neighbors:
            raise RuntimeError("ray enumeration")
        edges += len(neighbors)
        for k in range(19):
            witnesses = [other for other in neighbors if owner[other]==k]
            if k == owner[square] and witnesses:
                failures.append(("independence",square,k,witnesses))
            if k != owner[square] and not witnesses:
                failures.append(("domination",square,k))
            total += 1
    if failures:
        raise ValueError(failures)
    return dict(squares=len(owner),classes=len(parts),sizes=list(map(len,parts)),
                edges=edges//2,tests=total,attacks_required=total-len(owner))

from pathlib import Path
from hashlib import sha256
import re

def parse(blob):
    rows = blob.decode("ascii").splitlines()
    if len(rows)!=12 or any(len(row.split())!=12 for row in rows):
        raise ValueError("shape")
    groups = [[] for _ in range(19)]
    for r,line in enumerate(rows):
        for c,token in enumerate(line.split()):
            if not re.fullmatch("0|[1-9]|1[0-8]",token):
                raise ValueError("label")
            groups[int(token)].append((r,c))
    return groups

def reject(f, expected):
    try:
        f()
    except ValueError as e:
        info = e.args[0]
        got = {x[0] for x in info} if isinstance(info,list) else {info}
        if got == expected:
            print('rejected:',', '.join(sorted(got)))
            return
        raise
    raise RuntimeError("unexpected acceptance")

def audit_tables(parts):
    full = (1<<144)-1
    attack = [sum(1<<(12*r+c) for r,c in rays(divmod(x,12))) for x in range(144)]
    for k in [7,8]:
        blob = Path(f'data/n12-k{k}.bin').read_bytes()
        wanted = {bytes(12*r+c for r,c in p) for p in parts if len(p)==k}
        prev = b''
        for offset in range(0,len(blob),k):
            row = blob[offset:offset+k]
            if len(row)!=k or row<=prev or sorted(set(row))!=list(row):
                raise ValueError('table ordering or shape')
            prev = row
            covered = 0
            for x in row:
                if (1<<x)&covered:
                    raise ValueError('attack in table')
                covered |= attack[x]|(1<<x)
            if covered!=full:
                raise ValueError('miss in table')
            wanted.discard(row)
        if wanted:
            raise ValueError('witness class missing')
        print('valid size', k,'records',len(blob)//k)

if __name__ == '__main__':
    blob = Path('candidates/half19.txt').read_bytes()
    print(sha256(blob).hexdigest())
    parts = parse(blob)
    print(check(parts))
    reject(lambda: parse(blob[:-5]), {'shape'})
    reject(lambda: parse(b'0'+blob), {'label'})
    reject(lambda: parse(b'19'+blob[1:]), {'label'})
    reject(lambda: check(parts[:-1]), {'class count'})
    reject(lambda: check([[]]+parts[1:]), {'empty class'})
    reject(lambda: check([parts[0][1:]]+parts[1:]), {'uncovered square'})
    reject(lambda: check([parts[0]+parts[1][:1]]+parts[1:]), {'duplicate square'})
    reject(lambda: check(parse(b'1'+blob[1:])), {'independence','domination'})
    audit_tables(parts)
    for i in (1,2):
        data = (Path(__file__).parent/f'regenerated{i}.txt').read_bytes()
        if data!=blob:
            raise ValueError('seed replay')
        print('replay',i,check(parse(data)))
