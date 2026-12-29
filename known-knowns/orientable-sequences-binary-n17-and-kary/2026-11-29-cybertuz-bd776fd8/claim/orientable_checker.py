"""Independent verifier for orientable sequences — implements the bank's
verification method VERBATIM (runs/2026-11-27-1739/target.md):

  Read the period as a string s of length p. Form the p cyclic windows
  w_i = s[i..i+n-1] (mod p), put in a set W, check |W| = p.
  Check reverse(w) not in W for every w in W (also excludes palindromes).

Deliberately shares NO code with orientable_solver.py.
Exit 0 + 'VALID' if the sequence passes; exit 1 + reason otherwise.
"""
import sys


def check(s, n, expected_period=None):
    p = len(s)
    if p == 0:
        return False, 'empty sequence'
    if expected_period is not None and p != expected_period:
        return False, f'period {p} != expected {expected_period}'
    W = set()
    for i in range(p):
        w = ''.join(s[(i + j) % p] for j in range(n))
        W.add(w)
    if len(W) != p:
        return False, f'distinct windows |W|={len(W)} != p={p}'
    for w in W:
        if w[::-1] in W:
            return False, f'window {w} has its reversal {w[::-1]} in W'
    return True, f'VALID period={p}'


if __name__ == '__main__':
    s = sys.argv[1]
    n = int(sys.argv[2])
    exp = int(sys.argv[3]) if len(sys.argv) > 3 else None
    k = int(sys.argv[4]) if len(sys.argv) > 4 else None
    if k is not None:
        bad = sorted(set(s) - {str(d) for d in range(k)})
        if bad:
            print(f'symbol(s) outside alphabet {{0..{k-1}}}: {bad}')
            sys.exit(1)
    ok, msg = check(s, n, exp)
    print(msg)
    sys.exit(0 if ok else 1)
