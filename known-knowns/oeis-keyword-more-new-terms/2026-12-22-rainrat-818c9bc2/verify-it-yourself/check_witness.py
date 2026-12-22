#!/usr/bin/env python3
"""Standalone literal checker for OEIS A399997 lower-bound witness a(18) >= 133.

Definition (OEIS A399997):
  a(n) is the maximum number of distinct positive differences of an n-element
  subset of {0, 1, ..., n*(n-1)/2}.

Zero external dependencies (Python 3 standard library only).
"""
import json
import sys
from pathlib import Path


def distinct_positive_diffs(S):
    n = len(S)
    diffs = set()
    for i in range(n):
        for j in range(i + 1, n):
            d = S[j] - S[i]
            if d > 0:
                diffs.add(d)
    return diffs


def check_subset(n, S):
    if not isinstance(S, list) or len(S) != n:
        return False, f"expected {n} elements, got {len(S) if isinstance(S, list) else type(S)}"
    if any(not isinstance(x, int) or isinstance(x, bool) for x in S):
        return False, "all elements must be integers"
    m = n * (n - 1) // 2
    if S != sorted(S) or len(set(S)) != n:
        return False, "elements must be strictly increasing"
    if S[0] < 0 or S[-1] > m:
        return False, f"elements out of range [0, {m}]: [{S[0]}, {S[-1]}]"
    diffs = distinct_positive_diffs(S)
    return True, len(diffs)


def run_self_tests():
    # Published OEIS A399997 examples
    oeis_examples = [
        (3, 3, [0, 1, 3]),
        (5, 9, [0, 1, 2, 6, 9]),
        (9, 32, [0, 1, 2, 3, 14, 21, 26, 30, 36]),
        (15, 91, [0, 1, 2, 3, 24, 29, 34, 39, 44, 79, 87, 91, 95, 98, 104]),
        (16, 103, [0, 2, 3, 8, 12, 18, 37, 50, 63, 76, 89, 96, 103, 117, 119, 120]),
        (17, 117, [0, 1, 2, 17, 22, 38, 46, 51, 63, 69, 94, 103, 122, 126, 129, 133, 136]),
    ]
    for n, expected_d, S in oeis_examples:
        ok, res = check_subset(n, S)
        if not ok or res != expected_d:
            return False, f"OEIS example a({n})={expected_d} failed: ok={ok}, res={res}"

    # Negative controls
    ok1, _ = check_subset(3, [0, 1, 4])      # out of range m=3
    ok2, _ = check_subset(3, [0, 1, 1])      # duplicate
    ok3, _ = check_subset(3, [0, 1])         # wrong cardinality
    if ok1 or ok2 or ok3:
        return False, "negative control unexpectedly passed"
    return True, f"verified {len(oeis_examples)} OEIS examples and 3 negative controls"


def verify_object(path: Path):
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return False, f"JSON parse error: {exc}"

    expected_keys = {"sequence", "n", "m", "claimed_D", "span", "pegg_lb", "S"}
    if not isinstance(obj, dict) or set(obj.keys()) != expected_keys:
        return False, f"unexpected keys: {sorted(obj.keys()) if isinstance(obj, dict) else type(obj)}"

    if obj["sequence"] != "A399997":
        return False, f"unexpected sequence: {obj['sequence']}"
    if obj["n"] != 18:
        return False, f"unexpected n: {obj['n']}"
    if obj["m"] != 153 or obj["m"] != obj["n"] * (obj["n"] - 1) // 2:
        return False, f"unexpected m: {obj['m']}"
    if obj["pegg_lb"] != 129:
        return False, f"unexpected pegg_lb: {obj['pegg_lb']}"
    if obj["claimed_D"] != 133:
        return False, f"unexpected claimed_D: {obj['claimed_D']}"

    S = obj["S"]
    ok, res = check_subset(obj["n"], S)
    if not ok:
        return False, f"subset invalid: {res}"
    if S[0] != 0 or (S[-1] - S[0]) != obj["span"] or obj["span"] != 152:
        return False, f"span mismatch: S[0]={S[0]}, S[-1]={S[-1]}, declared span={obj['span']}"
    if res != obj["claimed_D"]:
        return False, f"distinct difference count {res} != claimed_D {obj['claimed_D']}"
    if res <= obj["pegg_lb"]:
        return False, f"distinct difference count {res} does not beat pegg_lb {obj['pegg_lb']}"

    return True, (
        f"A399997 n={obj['n']} m={obj['m']} span={obj['span']} "
        f"D={res} > pegg_lb={obj['pegg_lb']} (+{res - obj['pegg_lb']})"
    )


def main():
    if len(sys.argv) != 2:
        print("Usage: check_witness.py <path-to-witness.json>", file=sys.stderr)
        print("FAIL")
        sys.exit(1)

    ok_st, msg_st = run_self_tests()
    print(f"self_test: {msg_st}")
    if not ok_st:
        print("FAIL")
        sys.exit(1)

    ok_obj, msg_obj = verify_object(Path(sys.argv[1]))
    print(f"witness: {msg_obj}")
    if not ok_obj:
        print("FAIL")
        sys.exit(1)

    print("PASS")


if __name__ == "__main__":
    main()
