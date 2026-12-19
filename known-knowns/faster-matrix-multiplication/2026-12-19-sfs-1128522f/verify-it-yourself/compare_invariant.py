#!/usr/bin/env python3
"""Local structural comparison for 2x6x7 rank-65 integer decompositions.

Accepts the reduced and dense JSON layouts of Andrew I. Perminov's
FastMatrixMultiplication and the candidate. This is a comparison of the
supplied objects only. It makes no claim about other publications or schedules.
"""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def linear(doc, stage, n):
    wires = [[int(i==j) for j in range(n)] for i in range(n)]

    def resolve(row):
        out = [0]*n
        for ref in row:
            k, s = ref["index"], ref["value"]
            require(type(k) is int and 0 <= k < len(wires), "Bad register")
            require(type(s) is int and s in (-1,1), "Bad sign")
            for j, val in enumerate(wires[k]):
                out[j] += val*s
        return out

    for row in doc[stage+"_fresh"]:
        wires.append(resolve(row))
    return [resolve(row) for row in doc[stage]]


def factors(doc):
    require(doc["n"] == [2,6,7] and doc["m"] == 65 and doc["z2"] is False,
            "Expected an integer rank-65 scheme of shape [2,6,7]")
    if "u_fresh" in doc:
        layers = (linear(doc,"u",12), linear(doc,"v",42),
                  list(zip(*linear(doc,"w",65))))
    else:
        layers = (doc["u"],doc["v"],doc["w"])
    for layer, width in zip(layers,(12,42,14)):
        require(len(layer) == 65 and all(len(row) == width for row in layer),
                "Wrong factor size")
        require(all(any(row) and all(type(x) is int and abs(x) <= 1 for x in row)
                    for row in layer), "Bad expanded factor")
    return layers


def reshape(v,width):
    return [v[i:i+width] for i in range(0,len(v),width)]


def multiply(a,b):
    bt = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]


def trace_of_product(a,b):
    matrix = multiply(a,b)
    return sum(row[i] for i,row in enumerate(matrix))


def cyclic_squares(triple):
    u,v,w = [reshape(row,m) for row,m in zip(triple,(6,7,2))]
    return (multiply(u,multiply(v,w)),
            multiply(v,multiply(w,u)),
            multiply(w,multiply(u,v)))


def repeated(layers):
    groups = defaultdict(list)
    for k, layer in enumerate(layers):
        for t, row in enumerate(layer):
            first = next(x for x in row if x)
            groups[k,tuple(first*x for x in row)].append(t)
    return [(k,v) for (k,_),v in groups.items() if len(v)>1]


def pair_span(layer,i,j):
    a,b = layer[i],layer[j]
    for x,y in combinations(range(len(a)),2):
        det = a[x]*b[y]-a[y]*b[x]
        if det:
            break
    else:
        raise ValueError("The paired vectors are linearly dependent")
    other = []
    for h,c in enumerate(layer):
        if h in (i,j):
            continue
        alpha = c[x]*b[y]-c[y]*b[x]
        beta = a[x]*c[y]-a[y]*c[x]
        if all(det*t == alpha*p+beta*q for p,q,t in zip(a,b,c)):
            other.append(h)
    return other


def compare(path):
    payload = path.read_bytes()
    layers = factors(json.loads(payload))
    print("input",path.name,"sha256",sha256(payload).hexdigest())
    print("nonzeros", [sum(bool(v) for row in layer for v in row) for layer in layers])
    squares = [cyclic_squares(x) for x in zip(*layers)]
    pairs = list(combinations(range(len(squares)),2))
    zero = [(i,j) for i,j in pairs if all(trace_of_product(a,b) == 0
                                          for a,b in zip(squares[i],squares[j]))]
    print("simultaneous zero trace pairs",len(zero),"of",len(pairs))
    same = repeated(layers)
    print("projectively repeated factor groups",same)
    if len(same)==1 and len(same[0][1])==2:
        axis, (i,j) = same[0]
        for k in range(3):
            if k != axis:
                print("other indices in the paired span on", "UVW"[k], pair_span(layers[k],i,j))
        keep = set(range(len(squares)))-{i,j}
        zeros = sum(a in keep and b in keep for a,b in zero)
        count = sum(a in keep and b in keep for a,b in pairs)
        print("zero pairs outside the repeated slots",zeros,"of",count)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("schemes",nargs="+",type=Path)
    for path in parser.parse_args().schemes:
        compare(path)


if __name__ == "__main__":
    main()
