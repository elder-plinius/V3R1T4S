#!/usr/bin/env python3
"""Exact standard-basis 2x6 by 6x7 product and explicit reduced-addition count.
Python standard library. No evaluator supplied by the source is used.
"""
from collections import Counter
from pathlib import Path
import argparse, json, sys, hashlib

def require(condition, message):
    if not condition:
        raise ValueError(message)

def as_dict(items):
    out = dict(items)
    require(len(out) == len(items), 'repeated JSON key')
    return out

def load(path):
    return json.loads(Path(path).read_bytes(), object_pairs_hook=as_dict)

def array(obj, size, where):
    require(type(obj) is list and len(obj) == size, where+' length')

def fields(obj, keys, where):
    require(type(obj) is dict and set(obj) == set(keys), where+' fields')

def combine(row, available, where):
    require(type(row) is list and 0 < len(row) <= len(available), where+' arity')
    seen = set()
    acc = Counter()
    for term in row:
        fields(term, ('index','value'), where)
        i, s = term['index'], term['value']
        require(type(i) is int and 0 <= i < len(available) and i not in seen, where+' index')
        require(type(s) is int and s in (-1,1), where+' sign')
        seen.add(i)
        for index, value in available[i].items():
            acc[index] += s * value
    vec = {i:v for i,v in acc.items() if v}
    require(bool(vec), where+' zero')
    return vec, seen

def stage(z, k, inputs, outputs):
    fresh, final = z[k+'_fresh'], z[k]
    require(type(fresh) is list, k+' intermediates')
    array(final, outputs, k)
    available = [{i:1} for i in range(inputs)]
    uses, cost = set(), 0
    for j, row in enumerate(fresh):
        v, seen = combine(row, available, k+' fresh '+str(j))
        require(len(row) == 2, k+' fresh must be binary')
        uses.update(seen)
        available.append(v)
        cost += len(row)-1
    forms = []
    for j, row in enumerate(final):
        v, seen = combine(row, available, k+' final '+str(j))
        uses.update(seen)
        cost += len(row)-1
        require(all(c in (-1,1) for c in v.values()), k+' expanded coefficients')
        forms.append(v)
    # This catches dead end nodes too, by taking the last unused node in a dead subgraph.
    require(uses == set(range(len(available))), k+' unused register')
    return forms, cost, sum(len(f)-1 for f in forms)

def parse(z):
    fields(z, ['n','m','z2','complexity','u','v','w','u_fresh','v_fresh','w_fresh'], 'scheme')
    array(z['n'], 3, 'format')
    require(all(type(i) is int for i in z['n']) and z['n']==[2,6,7], 'shape')
    require(type(z['m']) is int and z['m']==65 and z['z2'] is False, 'rank or ring')
    c = z['complexity']
    fields(c, ['reduced','naive'], 'metadata')
    require(all(type(v) is int for v in c.values()), 'cost type')
    return tuple(stage(z, k, x, y) for k,x,y in [('u',12,65), ('v',42,65), ('w',65,14)])

def product(u,v,w):
    outputs = []
    for out in w:
        p = Counter()
        for t, sign in out.items():
            for a, x in u[t].items():
                for b, y in v[t].items():
                    p[a,b] += sign*x*y
        outputs.append({i:c for i,c in p.items() if c})
    return outputs

def target(i,k):
    return {(6*i+j,7*j+k):1 for j in range(6)}

def check(z, expected=None, bar=None):
    stages = parse(z)
    u, v, w = (t[0] for t in stages)
    actual = product(u,v,w)
    for i in range(2):
        for k in range(7):
            require(actual[2*k+i] == target(i,k), 'wrong output C[%d,%d]' % (i,k))
    costs = [s[1] for s in stages]
    measured = {'naive':sum(s[2] for s in stages), 'reduced':sum(costs)}
    require(z['complexity'] == measured, 'metadata mismatch '+str(measured))
    if expected is not None:
        require(sum(costs) == expected, 'wrong addition count')
    if bar is not None:
        require(sum(costs) < bar, 'not strictly below '+str(bar))
    return {'format':z['n'], 'products':len(u), 'layers':costs, **measured,
            'coefficients':len(w)*12*42, 'ones':sum(len(p) for p in actual)}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--expect', type=int)
    ap.add_argument('--below', type=int)
    args = ap.parse_args()
    try:
        doc = load(args.file)
        result = check(doc, args.expect, args.below)
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as err:
        print('FAIL',err, file=sys.stderr)
        sys.exit(1)
    print('PASS',json.dumps(result, sort_keys=True),
          'sha256='+hashlib.sha256(Path(args.file).read_bytes()).hexdigest())
