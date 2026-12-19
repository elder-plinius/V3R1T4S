"""Strict corruption tests and separate direct arithmetic replay, with no tensor flattening."""
from copy import deepcopy
from pathlib import Path
from random import Random
import sys
from exact import check, load, require, as_dict

def evaluate(doc, family, values):
    def total(row):
        return sum(values[e['index']]*e['value'] for e in row)
    for row in doc[family+'_fresh']:
        values.append(total(row))
    return list(map(total, doc[family]))

def trials(doc, n=400):
    generator = Random(87)
    for _ in range(n):
        a = [[generator.randint(-100,100) for j in range(6)] for i in range(2)]
        b = [[generator.randint(-100,100) for k in range(7)] for j in range(6)]
        x = evaluate(doc,'u',sum(a,[]))
        y = evaluate(doc,'v',sum(b,[]))
        c = evaluate(doc,'w',[l*r for l,r in zip(x,y)])
        for k, col in enumerate(zip(*b)):
            for i,row in enumerate(a):
                require(c[2*k+i] == sum(l*r for l,r in zip(row,col)), 'numeric mismatch')

def reject(label, f):
    try:
        f()
    except ValueError as e:
        print('REJECT', label, '-', e)
        return
    raise AssertionError('accepted '+label)

def challenge(doc):
    count = check(doc)['reduced']
    tests = [
      ('false-addition-count', lambda z: z['complexity'].update(reduced=count-1)),
      ('non-integral-metadata', lambda z: z.update(m=65.0)),
      ('ring', lambda z: z.update(z2=True)),
      ('rank', lambda z: z.update(m=64)),
      ('extra-op', lambda z: z.update(transform=[])),
      ('out-of-range', lambda z: z['w'][0][0].update(index=65+len(z['w_fresh']))),
      ('reference-to-self', lambda z: z['u_fresh'][0][0].update(index=12)),
      ('negative-index', lambda z: z['v'][0][0].update(index=-1)),
      ('numeric-sign', lambda z: z['v'][0][0].update(value=1.0)),
      ('boolean-sign', lambda z: z['u'][0][0].update(value=True)),
      ('scalar', lambda z: z['v'][0][0].update(value=2)),
      ('repeat-term', lambda z: z['w'][0].append(z['w'][0][0])),
      ('dead-node', lambda z: z['v_fresh'].append([dict(index=i,value=1) for i in (0,1)])),
      ('output-count', lambda z: z['w'].pop()),
      ('wrong-entry', lambda z: z['w'].reverse()),
      ('wrong-sign', lambda z: z['u'][0][0].update(value=-z['u'][0][0]['value'])),
      ('missing-term', lambda z: z['w'][0].pop()),
    ]
    for name, fn in tests:
        bad = deepcopy(doc)
        fn(bad)
        reject(name, lambda: check(bad))
    reject('duplicate-json-key',lambda: as_dict([('u',1),('u',2)]))
    reject('tied-count', lambda: check(doc,bar=count))
    altered = deepcopy(doc)
    for k in 'uv':
        for entry in altered[k][0]:
            entry['value'] *= -1
    check(altered,expected=count)
    for k in 'uv':
        altered[k].reverse()
    for k in ('w','w_fresh'):
        for row in altered[k]:
            for t in row:
                if t['index']<65:
                    t['index']=64-t['index']
    check(altered,expected=count)
    trials(doc)
    print('PASS',len(tests)+2,'rejections, paired negation, reverse permutation and 400 exact integer replays')

if __name__ == '__main__':
    for file in sys.argv[1:]:
        print(Path(file).name,check(load(file)))
        challenge(load(file))
