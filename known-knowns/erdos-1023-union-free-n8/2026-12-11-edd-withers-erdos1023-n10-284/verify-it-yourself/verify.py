#!/usr/bin/env python3
"""Independent frozenset-based verifier for OEIS A347025 / Erdos #1023 union-free families.
Written from scratch without bitmasks to cross-check the bitmask search and checker.py."""
import hashlib, sys, itertools

def parse_sets(path: str):
    n = None
    sets = []
    with open(path) as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("n="):
                n = int(line.split("=", 1)[1].strip())
                continue
            if not (line.startswith("{") and line.endswith("}")):
                raise ValueError(f"Malformed line: {line}")
            inner = line[1:-1].strip()
            if not inner:
                sets.append(frozenset())
            else:
                elems = [int(x.strip()) for x in inner.split(",")]
                if len(elems) != len(set(elems)):
                    raise ValueError(f"Duplicate element in set: {line}")
                sets.append(frozenset(elems))
    if n is None:
        raise ValueError("Missing n=<int> header")
    return n, sets

def verify_frozenset(n: int, sets: list[frozenset[int]]) -> tuple[bool, str]:
    universe = set(range(1, n + 1))
    seen = set()
    for idx, s in enumerate(sets):
        if len(s) == 0:
            return False, f"Empty set at index {idx}"
        if not s.issubset(universe):
            return False, f"Out-of-range element in {sorted(s)} for n={n}"
        if s in seen:
            return False, f"Duplicate set {sorted(s)} at index {idx}"
        seen.add(s)
    # Literal A347025 check: for each S, union of all proper subsets T in F of S != S
    for s in sets:
        u = set()
        for t in sets:
            if t < s:  # strict subset
                u.update(t)
        if u == s:
            return False, f"Union violation: {sorted(s)} equals union of its proper subsets in family"
    if n == 10 and len(sets) < 284:
        return False, f"Cardinality {len(sets)} < 284"
    return True, f"PASS: {len(sets)} distinct nonempty union-free subsets of {{1..{n}}}"

def self_test():
    # Brute-force verify exact a(1..3)
    for n, expected in [(1, 1), (2, 2), (3, 4)]:
        all_ne = [frozenset(c) for k in range(1, n + 1) for c in itertools.combinations(range(1, n + 1), k)]
        best = 0
        for r in range(len(all_ne) + 1):
            for fam in itertools.combinations(all_ne, r):
                ok, _ = verify_frozenset(n, list(fam))
                if ok and r > best:
                    best = r
        assert best == expected, f"Brute force a({n})={best} != {expected}"
    # Negative controls: 2-union, 3-union, empty, duplicate
    assert not verify_frozenset(4, [frozenset({1}), frozenset({2}), frozenset({1, 2})])[0]
    assert not verify_frozenset(4, [frozenset({1, 2}), frozenset({2, 3}), frozenset({3, 4}), frozenset({1, 2, 3, 4})])[0]
    assert not verify_frozenset(3, [frozenset(), frozenset({1})])[0]
    assert not verify_frozenset(3, [frozenset({1}), frozenset({1})])[0]
    print("INDEPENDENT_SELF_TEST: PASS (brute-force a(1..3)=1,2,4 + 4 negative controls)")

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        sys.exit(0)
    if len(sys.argv) != 2:
        print("Usage: verify.py --self-test | <family_file>")
        sys.exit(2)
    self_test()
    with open(sys.argv[1], "rb") as fb:
        sha = hashlib.sha256(fb.read()).hexdigest()
    n, sets = parse_sets(sys.argv[1])
    ok, msg = verify_frozenset(n, sets)
    if ok:
        print(f"{msg} (sha256={sha})")
    else:
        print(f"FAIL: {msg}")
    sys.exit(0 if ok else 1)
