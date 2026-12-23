"""Counts behind the choice of group: for a code on n = 25 or 26 coordinates (0/1 rows, character i = coordinate i;
'#' lines skipped), how many code words lie in full orbits of each map or group, and how the per-block shifts fare.

Coordinates: with n = 26 coordinate 0 is fixed and point (g, j) is coordinate 1 + 5g + j; with n = 25 point (g, j) is
coordinate 5g + j (g = block 0..4, j = place 0..4, both mod 5). Maps: T (g, j) -> (g, j + 1), L (g, j) -> (g, j + g),
Q (g, j) -> (g, j + g^2), B (g, j) -> (g + 1, j). A word counts for a group when every image of it under the group
is a code word. Shifts: (g, j) -> (g, j + s_g) for all 3125 vectors s; the count is the number of code words whose
image is a code word; s is quadratic when s_g = a + b g + c g^2 (mod 5) for some a, b, c.
usage: python3 structure.py codefile n
Python 3 standard library only."""
import itertools
import sys

src, n = sys.argv[1], int(sys.argv[2])
off = n - 25
assert off in (0, 1)
rows = [l.strip() for l in open(src) if l.strip() and not l.startswith('#')]
code = set(sum(1 << i for i, ch in enumerate(r) if ch == '1') for r in rows)


def pt(g, j):
    return off + 5 * g + j


def perm(f):
    p = list(range(n))
    for g in range(5):
        for j in range(5):
            gg, jj = f(g, j)
            p[pt(g, j)] = pt(gg % 5, jj % 5)
    return tuple(p)


GEN = {'T': perm(lambda g, j: (g, j + 1)), 'L': perm(lambda g, j: (g, j + g)),
       'Q': perm(lambda g, j: (g, j + g * g)), 'B': perm(lambda g, j: (g + 1, j))}


def closure(gens):
    e = tuple(range(n))
    G, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for s in gens:
            y = tuple(s[x[i]] for i in range(n))
            if y not in G:
                G.add(y)
                todo.append(y)
    return G


def image(x, p):
    y = 0
    while x:
        b = x & -x
        y |= 1 << p[b.bit_length() - 1]
        x ^= b
    return y


print('code %s: %d words, n = %d' % (src.split('/')[-1], len(code), n))
for name in ('T', 'L', 'Q', 'B', 'T,L', 'T,L,Q', 'T,B,L', 'T,L,Q,B'):
    G = closure([GEN[x] for x in name.split(',')])
    full = sum(1 for w in code if all(image(w, p) in code for p in G))
    print('<%s>\torder %d\twords in full orbits %d' % (name, len(G), full))
quad = {tuple((a + b * g + c * g * g) % 5 for g in range(5)) for a in range(5) for b in range(5) for c in range(5)}
# rot[s][c]: the 5 bits c of one block with place j moved to place j + s
rot = [[sum(1 << ((j + s) % 5) for j in range(5) if c >> j & 1) for c in range(32)] for s in range(5)]
split = [(w & 1 if off else 0, [(w >> (off + 5 * g)) & 31 for g in range(5)]) for w in code]
res = []
for s in itertools.product(range(5), repeat=5):
    rs = [rot[s[g]] for g in range(5)]
    k = 0
    for f, ch in split:
        y = f
        for g in range(5):
            y |= rs[g][ch[g]] << (off + 5 * g)
        if y in code:
            k += 1
    res.append((k, s, s in quad))
nontriv = [r for r in res if any(r[1])]
q = [r[0] for r in nontriv if r[2]]
o = [r[0] for r in nontriv if not r[2]]
print('non-trivial quadratic shifts: %d, keeping %d to %d words' % (len(q), min(q), max(q)))
print('other shifts: %d, keeping at most %d words' % (len(o), max(o)))
