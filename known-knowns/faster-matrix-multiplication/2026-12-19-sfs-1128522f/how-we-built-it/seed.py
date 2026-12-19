#!/usr/bin/env python3
"""Regenerate one signed arithmetic circuit from its public seed and V timetable.

Seed: Andrew I. Perminov, FastMatrixMultiplication, 2x6x7 rank 65,
addition_reduced_ZT/2x6x7_m65_cr262_cn778_ZT_reduced.json.
Original seed copyright 2025 Andrew Perminov, MIT. The seed and this
attempt's timetable are local files. Only the Python standard library is used.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


SEED = "4aa740bf42ad564e19f5585ff702bb2c0d99a88c1977b63a928833ddea2e5eca"
TIMETABLE = "d237de6e864559241cf1f15458aa8c9955c823632c2919c0505371abde4f64c8"
WITNESS = "b995f6dae0450b2ce3979ebb48ac0f28c5fabcb065e2b6191ed57ec8ccfd0b02"
WIDTH = (12, 42, 14)
SIDE = (2, 6, 7)
PRODUCTS = 65


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pinned(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f"Unexpected digest for {path.name}")
    return data


def sign(x):
    return 1 if x > 0 else -1


def units(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]


def direction(row):
    last = next((x for x in reversed(row) if x), 0)
    require(last, "Zero vector in a circuit")
    return row if last > 0 else tuple(-x for x in row)


def signed_sum(a, b, sa=1, sb=1):
    return tuple(sa*x + sb*y for x, y in zip(a, b))


def expand(doc):
    """Expand each emitted register, accounting for the output expressions too."""
    stages, costs, naive = [], [], 0
    for key, n, m in (("u",12,65), ("v",42,65), ("w",65,14)):
        vectors = units(n)
        used = set()
        count = 0
        target = []
        for fresh, rows in ((True, doc[key+"_fresh"]), (False, doc[key])):
            for row in rows:
                ids = [e["index"] for e in row]
                require(ids and len(ids) == len(set(ids)), "Invalid arity or repeated operand")
                require(not fresh or len(ids) == 2, "A stored gate is not binary")
                require(all(0 <= j < len(vectors) for j in ids), "A wire is unavailable")
                require(all(abs(e["value"]) == 1 for e in row), "Unexpected scalar")
                value = tuple(sum(e["value"]*vectors[e["index"]][j] for e in row)
                              for j in range(n))
                require(any(value), "Zero intermediate")
                used.update(ids)
                count += len(row)-1
                if fresh:
                    vectors.append(value)
                else:
                    require(all(abs(x) <= 1 for x in value), "Nonternary expanded form")
                    naive += sum(x != 0 for x in value)-1
                    target.append(value)
        require(used == set(range(len(vectors))), "Dead register")
        require(len(target) == m, "Wrong number of outputs")
        stages.append(target if key != "w" else list(zip(*target)))
        costs.append(count)
    return stages, costs, naive


def verify_tensor(stages):
    u, v, w = stages
    for a, b, c in product(range(12), range(42), range(14)):
        expected = int(a//6 == c%2 and a%6 == b//7 and b%7 == c//2)
        actual = sum(x[a]*y[b]*z[c] for x,y,z in zip(u,v,w))
        require(actual == expected, f"Coefficient mismatch at {(a,b,c)}")


def insert(pivots, row):
    while row:
        p = row.bit_length()-1
        if p not in pivots:
            pivots[p] = row
            return True
        row ^= pivots[p]
    return False


def coordinate(t, layer, j):
    return 1 << (t*sum(WIDTH) + sum(WIDTH[:layer]) + j)


def sign_moves(stages):
    """A changed sign subtracts twice a coefficient.

    Consequently, preserving each product coefficient modulo four imposes
    linear parity equations on the sign changes. Remove the directions from
    simultaneous coordinate signs and free pairs of product signs.
    """
    equations = [0]*(12*42*14)
    gauge = [0]*(2*PRODUCTS+sum(SIDE))
    support = 0
    for t, triple in enumerate(zip(*stages)):
        ids = []
        for k, row in enumerate(triple):
            active = [j for j,x in enumerate(row) if x]
            ids.append(active)
            next_side = (k+1)%3
            for j in active:
                bit = coordinate(t,k,j)
                support |= bit
                if k != 1:
                    gauge[2*t] ^= bit
                if k != 0:
                    gauge[2*t+1] ^= bit
                gauge[2*PRODUCTS+sum(SIDE[:k])+j//SIDE[next_side]] ^= bit
                gauge[2*PRODUCTS+sum(SIDE[:next_side])+j%SIDE[next_side]] ^= bit
        for i,j,h in product(*ids):
            equations[(i*42+j)*14+h] ^= coordinate(t,0,i) ^ coordinate(t,1,j) ^ coordinate(t,2,h)
    basis, trivial = {}, {}
    for equation in equations:
        insert(basis, equation)
    for row in gauge:
        insert(trivial, row)
    order = sorted(basis.items())
    complement = []
    for j in range(support.bit_length()):
        if not support >> j & 1 or j in basis:
            continue
        direction_bits = 1 << j
        for pivot, row in order:
            if (direction_bits & row).bit_count() % 2:
                direction_bits |= 1 << pivot
        complement.append(direction_bits)
    reducers = list(trivial.values())
    result = []
    for bits in sorted(complement, key=int.bit_count):
        if not insert(trivial, bits):
            continue
        while True:
            before = bits
            for reducer in reducers:
                if (bits ^ reducer).bit_count() < bits.bit_count():
                    bits ^= reducer
            if bits == before:
                break
        result.append(bits)
    return result


def change_basis(seed):
    moves = sign_moves(seed)
    require([z.bit_count() for z in moves] == [6,62], "Unexpected signing basis")
    choice = moves[-1]
    signed = [[tuple(-x if choice & coordinate(t,k,j) else x for j,x in enumerate(row))
               for t,row in enumerate(layer)] for k,layer in enumerate(seed)]
    verify_tensor(signed)
    # A matched shear in the axis of length seven. W is still in product order.
    u, v, w = [[list(z) for z in layer] for layer in signed]
    for t in range(PRODUCTS):
        for b in range(2):
            w[t][2*3+b] -= w[t][2*4+b]
        for a in range(6):
            v[t][7*a+4] += v[t][7*a+3]
    changed = [[tuple(z) for z in layer] for layer in (u,v,w)]
    require(all(abs(x) <= 1 for layer in changed for row in layer for x in row),
            "The matched change yielded a nonternary entry")
    verify_tensor(changed)
    return changed


class Graph:
    """Wires are signed one-based indices. A stored vector has positive last entry."""
    def __init__(self, n):
        self.n = n
        self.vectors = units(n)
        self.ids = {x: i+1 for i,x in enumerate(self.vectors)}
        self.gates = []
        self.outputs = []

    def wire(self, row):
        y = direction(row)
        return self.ids[y] * (1 if y == row else -1)

    def gate(self, a, b):
        require(abs(a) != abs(b), "Repeated gate input")
        row = signed_sum(self.vectors[abs(a)-1], self.vectors[abs(b)-1], sign(a), sign(b))
        y = direction(row)
        if y not in self.ids:
            orientation = 1 if y == row else -1
            self.gates.append((orientation*a, orientation*b))
            self.vectors.append(y)
            self.ids[y] = len(self.vectors)
        return self.wire(row)

    def combine(self, refs):
        counts = Counter()
        for x in refs:
            counts[abs(x)] += sign(x)
        wires = [sign(s)*x for x,s in counts.items() for _ in range(abs(s))]
        row = tuple(sum(sign(t)*self.vectors[abs(t)-1][i] for t in wires) for i in range(self.n))
        if direction(row) in self.ids:
            return self.wire(row)
        current = wires[0]
        for x in wires[1:]:
            current = self.gate(current,x)
        return current

    def transpose(self):
        """Reverse all dependencies, summing the signed signals from each use."""
        result = Graph(len(self.outputs))
        needs = defaultdict(list)
        for k, wire in enumerate(self.outputs):
            needs[abs(wire)].append(sign(wire)*(k+1))
        for i in range(len(self.gates)-1,-1,-1):
            j = self.n+i+1
            if j in needs:
                signal = result.combine(needs[j])
                for source in self.gates[i]:
                    needs[abs(source)].append(sign(source)*signal)
        result.outputs = [result.combine(needs[i+1]) for i in range(self.n)]
        return result

    def emit(self, doc, key):
        def ref(x):
            return {"index":abs(x)-1, "value":sign(x)}
        doc[key+"_fresh"] = [[ref(x) for x in gate] for gate in self.gates]
        doc[key] = [[ref(x)] for x in self.outputs]


def outer(target):
    """Schedule U or transposed W directly from its mandatory jobs."""
    graph = Graph(len(target[0]))
    vectors = list(dict.fromkeys(graph.vectors + [direction(t) for t in target]))
    position = {x:i for i,x in enumerate(vectors)}
    edges = [[] for _ in vectors]
    for i,y in enumerate(vectors):
        for j,x in enumerate(vectors[:i]):
            for s in (1,-1):
                z = direction(signed_sum(x,y,1,s))
                k = position.get(z,-1)
                if k <= i:
                    continue
                for h in (j,i,k):
                    edges[h].append((j,i,k))
    queue = list(range(graph.n))
    known = set(queue)
    for h in queue:
        for edge in edges[h]:
            ready = [i for i in edge if i in known]
            if len(ready) != 2:
                continue
            missing, = (i for i in edge if i not in known)
            x,y = [vectors[i] for i in ready]
            for a,b in product((1,-1),repeat=2):
                if signed_sum(x,y,a,b) == vectors[missing]:
                    graph.gate(a*graph.ids[x],b*graph.ids[y])
                    break
            else:
                raise ValueError("Bad relation")
            known.add(missing)
            queue.append(missing)
    graph.outputs = [graph.wire(t) for t in target]
    return graph


def middle(target, timetable):
    """Use the selected V order, then force cancellation and target signs."""
    n = len(target[0])
    jobs = [1 << j for j in range(n)]
    forms = {x:{i:0} for i,x in enumerate(jobs)}
    equations = {}
    gates = {}
    for row in timetable:
        require(len(row) in (2,3) and all(0 <= j < len(jobs) for j in row), "Invalid job")
        current = jobs[row[0]]
        for ref in row[1:]:
            other = jobs[ref]
            z = current ^ other
            if z not in forms:
                variable = 1 << (len(gates)+1)
                gates[z] = current, other, variable
                terms = dict(forms[current])
                for i, left in forms[other].items():
                    if i in terms:
                        insert(equations, 1 ^ terms.pop(i) ^ left ^ variable)
                    else:
                        terms[i] = left ^ variable
                forms[z] = terms
            current = z
        jobs.append(current)
    for row in target:
        bits = sum(1 << i for i,x in enumerate(row) if x)
        values = forms[bits]
        anchor = min(values)
        for i,value in values.items():
            insert(equations, int(row[i] != row[anchor]) ^ value ^ values[anchor])
    require(0 not in equations, "No consistent signing for these jobs")
    assignment = 1
    for pivot, row in sorted(equations.items()):
        if (assignment & row).bit_count() % 2:
            assignment |= 1 << pivot
    graph = Graph(n)
    wires = {1<<j:j+1 for j in range(n)}
    for z,(x,y,bit) in gates.items():
        polarity = -1 if assignment & bit else 1
        wires[z] = graph.gate(wires[x], polarity*wires[y])
    graph.outputs = [graph.wire(row) for row in target]
    return graph


def generate(seed, timetable):
    public, costs, naive = expand(seed)
    require(costs == [54,102,106] and naive == 778, "Unexpected starting circuit")
    verify_tensor(public)
    u,v,w = change_basis(public)
    left = outer(u)
    right = middle(v,timetable)
    # The original search wrote and reloaded the W graph before final export.
    # Keep that grouping order so the JSON also matches byte for byte.
    result = outer(w).transpose().transpose().transpose()
    doc = {"n":[2,6,7],"m":65,"z2":False,"complexity":{}}
    left.emit(doc,"u")
    right.emit(doc,"v")
    result.emit(doc,"w")
    emitted, costs, naive = expand(doc)
    require(emitted == [u,v,w], "Emitted forms differ from the intended forms")
    verify_tensor(emitted)
    doc["complexity"] = {"reduced":sum(costs), "naive":naive}
    print("Verified layers", costs, "total", sum(costs), "naive", naive)
    print("Changed product rows in U, V, W", [sum(a != b for a,b in zip(x,y))
                                             for x,y in zip(public,emitted)])
    return (json.dumps(doc,separators=(",",":"))+"\n").encode()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("seed",type=Path)
    parser.add_argument("timetable",type=Path)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--compare",type=Path)
    args = parser.parse_args()
    seed = json.loads(pinned(args.seed, SEED))
    schedule = [list(map(int,r.split())) for r in pinned(args.timetable,TIMETABLE).splitlines()]
    payload = generate(seed,schedule)
    digest = sha256(payload).hexdigest()
    print("Generated SHA-256",digest)
    require(digest == WITNESS, "Reconstruction digest mismatch")
    if args.compare:
        require(args.compare.read_bytes()==payload,"Recorded object differs")
        print("Byte-for-byte comparison passed")
    if args.output:
        if args.output.exists():
            require(args.output.read_bytes()==payload,"Refusing to overwrite a different file")
            print("Existing output matches",args.output.name)
        else:
            with args.output.open("xb") as out:
                out.write(payload)
            print("Wrote",args.output.name)


if __name__ == "__main__":
    main()
