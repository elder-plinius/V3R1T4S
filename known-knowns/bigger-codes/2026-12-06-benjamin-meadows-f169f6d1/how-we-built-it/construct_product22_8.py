#!/usr/bin/env python3
"""Build the 16527-word partition product for A(22,4,8) (length 22 = 10 + 12) from Brouwer's partition files.

usage: PARTITIONS_DIR=DIR python3 construct_product22_8.py OUT
DIR holds part10.4/a.pk, part10.4/d.pk, part12.4/ag.pk, part12.4/ap.pk, part12.6/j.pk
(https://aeb.win.tue.nl/codes/partitions/). A .pk file gives the class of each weight-w word of length n as one
character, words in increasing order of their value as a binary number (bit i = position i).

Terms (left weight w1 on 10 coordinates, right weight 8 - w1 on 12 coordinates):
  0 + 8  the empty word          x complements of part12.4/ag.pk
  2 + 6  1-factorization of K10  x part12.6/j.pk
  4 + 4  part10.4/a.pk           x part12.4/ap.pk
  6 + 2  complements of part10.4/d.pk x 1-factorization of K12
  8 + 0  complements of the 1-factorization of K10 x the empty word
In each term the classes of both sides are sorted (largest first, ties by smallest word), and class k on the left is
joined with class k on the right.
"""
import os
import sys

D = os.environ.get('PARTITIONS_DIR', 'partitions')


def masks(n, w):
    return [x for x in range(1 << n) if bin(x).count('1') == w]


def pk(n, w, name):
    s = ''.join(open(os.path.join(D, 'part%d.%d' % (n, w), name + '.pk')).read().split())
    ms = masks(n, w)
    assert len(s) == len(ms), name
    by = {}
    for ch, m in zip(s, ms):
        by.setdefault(ch, []).append(m)
    return list(by.values())


def one_factorization(n):
    # round robin: class r holds the edge {r, n-1} and the edges {r+k, r-k} mod n-1
    m = n - 1
    return [[(1 << r) | (1 << m)] + [(1 << ((r + k) % m)) | (1 << ((r - k) % m)) for k in range(1, (m - 1) // 2 + 1)]
            for r in range(m)]


def comp(n, classes):
    full = (1 << n) - 1
    return [[full ^ x for x in g] for g in classes]


def norm(classes):
    c = [sorted(g) for g in classes if g]
    c.sort(key=lambda g: (-len(g), g[0]))
    return c


TERMS = [  # (w1, w2, label1, label2, left classes, right classes)
    (0, 8, 'zero', 'ag', lambda: [[0]], lambda: comp(12, pk(12, 4, 'ag'))),
    (2, 6, 'edge', 'j', lambda: one_factorization(10), lambda: pk(12, 6, 'j')),
    (4, 4, 'UP_a', 'UP_ap', lambda: pk(10, 4, 'a'), lambda: pk(12, 4, 'ap')),
    (6, 2, 'UP_d', 'edge', lambda: comp(10, pk(10, 4, 'd')), lambda: one_factorization(12)),
    (8, 0, 'edge', 'zero', lambda: comp(10, one_factorization(10)), lambda: [[0]]),
]


def main(out):
    n1, n = 10, 22
    words, reports = [], []
    for w1, w2, l1, l2, f1, f2 in TERMS:
        c1, c2 = norm(f1()), norm(f2())
        cnt = 0
        for k in range(min(len(c1), len(c2))):
            for u in c1[k]:
                for z in c2[k]:
                    words.append(u | (z << n1))
                    cnt += 1
        reports.append((w1, w2, l1, l2, cnt))
    assert len(words) == len(set(words))
    with open(out, 'w') as f:
        f.write('# scan_alllib product n=%d w=8 split=10+12 eps=0 size=%d\n' % (n, len(words)))
        for r in reports:
            f.write('# term %s\n' % (r,))
        for x in words:
            f.write(''.join('1' if x >> i & 1 else '0' for i in range(n)) + '\n')
    print(out, len(words), reports)


if __name__ == '__main__':
    main(sys.argv[1])
