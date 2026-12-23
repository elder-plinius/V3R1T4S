"""Counts behind the choice of group, for a code on n = 25 coordinates (0/1 rows, character i = coordinate i;
'#' lines skipped).

Point (g, j) is coordinate 5g + j (g = block 0..4, j = place 0..4, both mod 5). Maps: T (g, j) -> (g, j + 1) and
B (g, j) -> (g + 1, j); they generate the group of the 25 translations (g, j) -> (g + a, j + b). For comparison:
L (g, j) -> (g, j + g), Q (g, j) -> (g, j + g^2), M2 (g, j) -> (g, 2j), Rj (g, j) -> (g, -j) and the reversal
i -> 24 - i. For a map p the script prints how many code words w have p(w) in the code ("keep"); for a group, how many
code words have their whole orbit in the code ("words in full orbits"); and the same "keep" count for each of the 24
non-trivial translations.
usage: python3 structure.py codefile
Python 3 standard library only."""
import sys

src = sys.argv[1]
n = 25
rows = [l.strip() for l in open(src) if l.strip() and not l.startswith('#')]
assert all(len(r) == n for r in rows)
code = set(sum(1 << i for i, ch in enumerate(r) if ch == '1') for r in rows)


def perm(f):
    p = [0] * n
    for g in range(5):
        for j in range(5):
            gg, jj = f(g, j)
            p[5 * g + j] = 5 * (gg % 5) + jj % 5
    return tuple(p)


def image(x, p):
    y = 0
    while x:
        b = x & -x
        y |= 1 << p[b.bit_length() - 1]
        x ^= b
    return y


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


MAPS = {'T': perm(lambda g, j: (g, j + 1)), 'B': perm(lambda g, j: (g + 1, j)),
        'L': perm(lambda g, j: (g, j + g)), 'Q': perm(lambda g, j: (g, j + g * g)),
        'M2': perm(lambda g, j: (g, 2 * j)), 'Rj': perm(lambda g, j: (g, -j)),
        'reversal': tuple(n - 1 - i for i in range(n))}
print('code %s: %d words, n = %d' % (src.split('/')[-1], len(code), n))
for name, p in MAPS.items():
    print('%s\tkeep %d' % (name, sum(1 for w in code if image(w, p) in code)))
for name in ('T', 'B', 'T,B'):
    G = closure([MAPS[x] for x in name.split(',')])
    full = sum(1 for w in code if all(image(w, p) in code for p in G))
    print('<%s>\torder %d\twords in full orbits %d' % (name, len(G), full))
ks = []
for a in range(5):
    for b in range(5):
        if a or b:
            p = perm(lambda g, j: (g + a, j + b))
            ks.append(sum(1 for w in code if image(w, p) in code))
print('non-trivial translations: %d, keeping %d to %d words' % (len(ks), min(ks), max(ks)))
