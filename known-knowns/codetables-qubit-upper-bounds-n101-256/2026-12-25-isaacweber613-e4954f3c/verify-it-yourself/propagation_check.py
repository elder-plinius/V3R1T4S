#!/usr/bin/env python3
"""Self-contained exact check of the [[102,4]] propagation / novelty comparison.
Run from the claim or package folder (the parent of verify-it-yourself/).

If data/parsed_live.json exists (claim folder), recomputes the propagation closure from the
saved live table snapshot and the 68 known-knowns claimed values. Otherwise (published
package, which does not copy the third-party table) validates the recorded extracted values
in the-record-we-beat/table_extract.json and the arithmetic of the propagation chain.
Also confirms that object/cert_102_4_34_sh.json and object/cert_102_4_35_sh.json exist with
the right (n,k,d) and that 33 = 34-1 is strictly below the closure 34."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    return json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))


def closure(U, claimed=None):
    C = dict(U)
    if claimed:
        for key, v in claimed.items():
            nk = tuple(map(int, key.split(",")))
            if nk in C and v < C[nk]:
                C[nk] = v
    changed = True
    while changed:
        changed = False
        for (n, k) in sorted(C):
            cands = []
            if k >= 2 and (n, k - 1) in C:
                cands.append(C[(n, k - 1)])
            if (n + 1, k) in C:
                cands.append(C[(n + 1, k)])
            if (n - 1, k + 1) in C:
                cands.append(C[(n - 1, k + 1)] + 1)
            for v in cands:
                if v < C[(n, k)]:
                    C[(n, k)] = v
                    changed = True
    return C


def main():
    ok = True
    c34 = load("object/cert_102_4_34_sh.json")
    c35 = load("object/cert_102_4_35_sh.json")
    for cert, want_d in ((c34, 34), (c35, 35)):
        if (int(cert["n"]), int(cert["k"]), int(cert["d"]), bool(cert["shadow"])) != (102, 4, want_d, True):
            print("FAIL: certificate header mismatch for expected d=%d" % want_d)
            ok = False
    new_upper = 34 - 1
    if os.path.isfile(os.path.join(ROOT, "data", "parsed_live.json")):
        T = load("data/parsed_live.json")
        K = load("data/closure_known.json")
        U = {(int(n), int(k)): v[1] for n, row in T.items() for k, v in row.items() if int(k) >= 1}
        L = {(int(n), int(k)): v[0] for n, row in T.items() for k, v in row.items() if int(k) >= 1}
        live_l, live_u = L[(102, 4)], U[(102, 4)]
        Cl = closure(U)
        Ck = closure(U, K["claimed"])
        cl, ck = Cl[(102, 4)], Ck[(102, 4)]
        print("live [[102,4]]: lower %d upper %d" % (live_l, live_u))
        print("live-only propagation closure at (102,4): %d" % cl)
        print("live+68 known-knowns closure at (102,4): %d" % ck)
        if (live_l, live_u, cl, ck) != (20, 35, 34, 34):
            print("FAIL: unexpected live or closure values")
            ok = False
        if not (new_upper < cl and new_upper < ck and new_upper > live_l):
            print("FAIL: new upper %d not strictly below closure and above lower" % new_upper)
            ok = False
        chain = [(100, 5, U[(100, 5)]), (101, 4, U[(101, 4)]), (102, 3, U[(102, 3)]), (102, 4, U[(102, 4)])]
    else:
        E = load("the-record-we-beat/table_extract.json")
        cell = E["cell"]
        live_l, live_u = cell["live_lower"], cell["live_upper"]
        cl, ck = cell["closure_live"], cell["closure_known"]
        chain = [tuple(x) for x in E["chain"]]
        print("recorded live [[102,4]]: lower %d upper %d" % (live_l, live_u))
        print("recorded closure (live-only): %d; (live+known-knowns): %d" % (cl, ck))
        if (live_l, live_u, cl, ck) != (20, 35, 34, 34):
            print("FAIL: unexpected recorded values")
            ok = False
        if not (new_upper < cl and new_upper < ck and new_upper > live_l):
            print("FAIL: new upper %d not strictly below closure and above lower" % new_upper)
            ok = False
    vals = {(n, k): u for n, k, u in chain}
    # R3: U(101,4) <= U(100,5)+1; R3: U(102,3) <= U(101,4)+1; R1: U(102,4) <= U(102,3)
    d1 = vals[(100, 5)] + 1
    d2 = min(vals[(101, 4)], d1) + 1
    d3 = min(vals[(102, 3)], d2)
    print("chain: (100,5) upper %d -> R3 (101,4) <= %d -> R3 (102,3) <= %d -> R1 (102,4) <= %d" % (
        vals[(100, 5)], d1, d2, d3))
    if not (d1 <= vals[(101, 4)] and d2 <= vals[(102, 3)] and d3 <= vals[(102, 4)] and d3 == 34):
        print("FAIL: propagation chain arithmetic mismatch")
        ok = False
    print("certified new upper bound %d = 34 - 1; strictly below closure 34: %s" % (new_upper, new_upper < 34))
    if ok:
        print("PROPAGATION CHECK PASS")
        return 0
    print("PROPAGATION CHECK FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
