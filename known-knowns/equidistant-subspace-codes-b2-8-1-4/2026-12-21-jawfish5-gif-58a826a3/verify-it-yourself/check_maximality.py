#!/usr/bin/env python3
"""Maximality check for object/best_record_57.json: enumerate all 4-subspaces of F_2^8 in RREF and
count those outside the code that meet every code member in dimension exactly 1.
Also checks the C_7 orbit decomposition stated in README.md is not needed here; pure enumeration.
Run from the package folder. Prints MAXIMALITY PASS if the count is 0."""
import json, sys

def rref(rows):
    rows = list(rows); r = 0
    for col in range(7, -1, -1):
        piv = next((i for i in range(r, len(rows)) if (rows[i] >> col) & 1), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and (rows[i] >> col) & 1:
                rows[i] ^= rows[r]
        r += 1
    return tuple(rows[:r])

def rank(rows):
    piv = {}
    for x in rows:
        while x:
            b = x.bit_length() - 1
            if b not in piv:
                piv[b] = x; break
            x ^= piv[b]
    return len(piv)

def to_rows(cw):
    return [int("".join(map(str, row)), 2) for row in cw]

def all_4_subspaces():
    out = []
    for p0 in range(7, 2, -1):
        for p1 in range(p0 - 1, 1, -1):
            for p2 in range(p1 - 1, 0, -1):
                for p3 in range(p2 - 1, -1, -1):
                    piv = [p0, p1, p2, p3]
                    free = [[c for c in range(pv - 1, -1, -1) if c not in piv] for pv in piv]
                    import itertools
                    for vals in itertools.product(*[range(1 << len(f)) for f in free]):
                        rows = []
                        for i in range(4):
                            v = 1 << piv[i]
                            for b, c in enumerate(free[i]):
                                if (vals[i] >> b) & 1:
                                    v |= 1 << c
                            rows.append(v)
                        out.append(tuple(rows))
    return out

def main():
    code = [rref(to_rows(cw)) for cw in json.load(open("object/best_record_57.json"))["codewords"]]
    codeset = set(code)
    assert len(codeset) == 57, len(codeset)
    allsp = all_4_subspaces()
    print("enumerated 4-subspaces of F_2^8:", len(allsp))
    assert len(allsp) == 200787, len(allsp)
    addable = 0
    for s in allsp:
        if s in codeset:
            continue
        if all(8 - rank(list(s) + list(u)) == 1 for u in code):
            addable += 1
    print("4-subspaces outside the code compatible with all 57 members:", addable)
    ok = addable == 0
    print("MAXIMALITY PASS" if ok else "MAXIMALITY FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
