#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Standalone checker for the orientable-sequence records in object/kary_records.jsonl.

Written from the definition only, standard library only, no dependency on the
code that produced the records.

Definition (arXiv:2507.02526, Definition 1.2): a cyclic sequence S of period p
over the alphabet {0..k-1} is an orientable sequence of order n iff its p
cyclic length-n windows w_i = S[i..i+n-1] (indices mod p) are pairwise distinct
and no window equals the reversal of any window (this also excludes
palindromes, since a palindrome equals its own reversal).

Exit 0 and last line PASS iff every record verifies and all controls behave.
"""
import json, os, sys


def windows(s, n):
    p = len(s)
    return [tuple(s[(i + j) % p] for j in range(n)) for i in range(p)]


def verify_sequence(s, k, n, p):
    """Returns None if s is a valid OS_k(n) of period p, else a reason."""
    if len(s) != p:
        return f'len(s)={len(s)} != declared period {p}'
    bad = sorted({c for c in s if not ('0' <= c <= chr(ord("0") + k - 1))})
    if bad:
        return f'symbols outside alphabet 0..{k-1}: {bad}'
    W = windows(s, n)
    if len(set(W)) != p:
        return f'only {len(set(W))} distinct windows, expected {p}'
    Ws = set(W)
    for w in Ws:
        if w[::-1] in Ws:
            return f'window {w} equals reversal of a window'
    return None


def in_interval(rec):
    return rec['best_known'] < rec['period'] <= rec['upper_bound']


def de_bruijn(k, n):
    """Classic de Bruijn sequence (Fredricksen-Maiorana style recursion)."""
    a = [0] * (k * n)
    out = []

    def db(t, p_):
        if t > n:
            if n % p_ == 0:
                out.extend(a[1:p_ + 1])
        else:
            a[t] = a[t - p_]
            db(t + 1, p_)
            for j in range(a[t - p_] + 1, k):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return ''.join(str(x) for x in out)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    pkg = os.path.dirname(here)
    obj = os.path.join(pkg, 'object', 'kary_records.jsonl')
    recs = [json.loads(l) for l in open(obj) if l.strip()]
    print(f'loaded {len(recs)} records from object/kary_records.jsonl')
    problems = []

    for rec in recs:
        why = verify_sequence(rec['sequence'], rec['k'], rec['n'], rec['period'])
        tag = 'OK' if why is None and in_interval(rec) else (why or 'period outside success interval')
        print(f"({rec['k']},{rec['n']}) period {rec['period']}: {tag}")
        if why is not None or not in_interval(rec):
            problems.append((rec['k'], rec['n'], tag))

    # positive control: the published OS_4(3) of period 20 quoted in the text of
    # arXiv:2507.02526 ("00112012230130231233", found by Gabrić and Sawada)
    pc = '00112012230130231233'
    why = verify_sequence(pc, 4, 3, 20)
    print(f'positive control OS_4(3) period 20: {"OK" if why is None else why}')
    if why is not None:
        problems.append(('ctrl', 'pos', why))

    # negative control 1: a de Bruijn sequence of order 4 over 4 symbols must FAIL
    db = de_bruijn(4, 4)
    why = verify_sequence(db, 4, 4, len(db))
    print(f'negative control de Bruijn (4,4): {"REJECTED" if why else "ACCEPTED (BUG!)"}')
    if why is None:
        problems.append(('ctrl', 'db', 'de Bruijn sequence accepted'))

    # negative control 2: a single-letter mutation of each record must FAIL
    for rec in recs:
        s = rec['sequence']
        m = s[:len(s) // 2] + str((int(s[len(s) // 2]) + 1) % rec['k']) + s[len(s) // 2 + 1:]
        why = verify_sequence(m, rec['k'], rec['n'], rec['period'])
        if why is None:
            problems.append((rec['k'], rec['n'], 'mutated sequence accepted'))
    print(f'negative control mutations: all {len(recs)} rejected'
          if not any(p[1] != 'ctrl' and p[2] == 'mutated sequence accepted' for p in problems)
          else 'negative control mutations: AT LEAST ONE ACCEPTED (BUG)')

    if problems:
        print('PROBLEMS:', problems)
        print('FAIL')
        sys.exit(1)
    print('PASS')


if __name__ == '__main__':
    main()
