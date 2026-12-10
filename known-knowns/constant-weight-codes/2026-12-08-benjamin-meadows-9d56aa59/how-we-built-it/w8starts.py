#!/usr/bin/env python3
"""w8starts.py: start codes for A(n,14,8) (weight 8, two words share at most one position).
usage: w8starts.py KIND n seed out
  ag28 : the 72 lines of AG(2,8) on 64 positions, n-64 zero positions appended (n >= 64)
  pg27 : the 57 lines of PG(2,7) on 57 positions, zero positions appended (n >= 57)
  ag29 : the construction for A(72,14,8) >= 89 described on A. E. Brouwer's table page: delete
         the 9 points of line x=0 from AG(2,9); the 81 lines meeting it keep 8 points; from each
         of the 8 lines parallel to it one point is dropped (chosen with random.Random(seed));
         zero positions appended
  pad:FILE : the code in FILE (0/1 words) with zero positions appended
Deterministic given the seed."""
import random, sys, itertools
def gf(p, k, poly):
    el = list(itertools.product(range(p), repeat=k)); idx = {e: i for i, e in enumerate(el)}
    def mul(a, b):
        r = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = r[d]
            if c:
                r[d] = 0
                for t in range(k): r[d - k + t] = (r[d - k + t] - c * poly[t]) % p
        return tuple(r[:k])
    q = p ** k
    A = [[idx[tuple((a + b) % p for a, b in zip(el[i], el[j]))] for j in range(q)] for i in range(q)]
    M = [[idx[mul(el[i], el[j])] for j in range(q)] for i in range(q)]
    return q, A, M
def affine_lines(q, A, M):
    pts = [(x, y) for x in range(q) for y in range(q)]; pid = {p: i for i, p in enumerate(pts)}
    L = []
    for m in range(q):
        for b in range(q): L.append(sorted(pid[(x, A[M[m][x]][b])] for x in range(q)))
    for c in range(q): L.append(sorted(pid[(c, y)] for y in range(q)))
    return L, pid
def words_to_file(words, n, out):
    with open(out, "w") as f:
        for W in words:
            s = ["0"] * n
            for p in W: s[p] = "1"
            f.write("".join(s) + "\n")
def main():
    kind, n, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(seed)
    if kind == "ag28":
        q, A, M = gf(2, 3, [1, 1, 0]); L, _ = affine_lines(q, A, M); words = L
    elif kind == "pg27":
        q = 7; pts = []
        for x in range(q):
            for y in range(q): pts.append((x, y, 1))
        for x in range(q): pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        words = [[i for i, (x, y, z) in enumerate(pts) if (a * x + b * y + c * z) % q == 0] for (a, b, c) in pts]
    elif kind == "ag29":
        q, A, M = gf(3, 2, [1, 0]); L, pid = affine_lines(q, A, M)
        dele = set(pid[(0, y)] for y in range(q))
        keep = [p for p in range(81) if p not in dele]; rel = {p: i for i, p in enumerate(keep)}
        words = []
        for li in L:
            s = set(li)
            if s == dele: continue
            if s & dele: words.append(sorted(rel[p] for p in li if p not in dele))
            else:
                r = sorted(rel[p] for p in li); r.remove(rng.choice(r)); words.append(r)
        assert len(words) == 89 and all(len(w) == 8 for w in words)
    elif kind.startswith("pad:"):
        words = []
        for line in open(kind[4:]):
            line = line.strip()
            if line and line[0] != "#": words.append([i for i, c in enumerate(line) if c == "1"])
    else:
        sys.exit("unknown kind")
    assert max(max(w) for w in words) < n
    words_to_file(words, n, out); print(kind, n, len(words), out)
if __name__ == "__main__": main()
