"""Second independent verifier for orientable sequences.

Different formulation from orientable_checker.py, provably equivalent:
  s is a valid OS_k(n) of period p  iff
    windows(s) and windows(reverse(s)) are disjoint sets,
  where windows(x) = {p cyclic length-n windows of x}.
(If w in windows(s) and w = v^R for some window v of s, then w is a window of
reverse(s); palindromes likewise.) Works on integer tuples, not strings.

Exit 0 + VALID, exit 1 + reason.
"""
import sys


def windows_int(s, n):
    p = len(s)
    # repeat s enough times so every cyclic window is complete
    # (panel 3: with p < n-1 the old s + s[:n-1] truncated silently)
    reps = (n - 1) // p + 2
    ext = (list(s) * reps)
    return [tuple(ext[i:i + n]) for i in range(p)]


def check2(symbols, n, expected_period=None, alphabet_size=None):
    p = len(symbols)
    if p == 0:
        return False, 'empty'
    if alphabet_size is not None and any(not (0 <= c < alphabet_size) for c in symbols):
        return False, 'symbol out of alphabet'
    if expected_period is not None and p != expected_period:
        return False, f'period {p} != expected {expected_period}'
    Wf = windows_int(symbols, n)
    Wr = windows_int(symbols[::-1], n)
    if len(set(Wf)) != p:
        return False, f'windows not distinct: {p - len(set(Wf))} collisions'
    inter = set(Wf) & set(Wr)
    if inter:
        return False, f'window/reversal collision: {sorted(inter)[:3]}'
    return True, f'VALID period={p}'


def to_ints(seq_str, k):
    m = {chr(ord('0') + i): i for i in range(min(k, 10))}
    return [m[c] for c in seq_str]


if __name__ == '__main__':
    s = sys.argv[1]
    n = int(sys.argv[2])
    exp = int(sys.argv[3]) if len(sys.argv) > 3 else None
    ok, msg = check2(to_ints(s, 9), n, exp)
    print(msg)
    sys.exit(0 if ok else 1)
