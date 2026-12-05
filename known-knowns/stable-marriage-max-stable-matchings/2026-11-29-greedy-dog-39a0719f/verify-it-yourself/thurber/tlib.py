"""Thurber (2002) constructions, written from the paper, plus helpers.

Conventions
-----------
An instance is (n, men, women): men[i] = list of women (0-based), most preferred first; women[j] likewise.
A pseudo-Latin matrix P (list of rows) is read as in Definition 1 of the paper: man i ranks the women by
INCREASING entry of row i, woman j ranks the men by DECREASING entry of column j.
A "key pair" (KM, KW) is the general form used for compositions of arbitrary instances:
KM[i][j] orders man i's list (smaller = better), KW[i][j] orders woman j's list (smaller = better).
For a pseudo-Latin matrix, KM = P and KW = -P.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rotation_count  # noqa: E402  (copied from the checker of the run, unchanged)
import enum_count      # noqa: E402

# ---------------------------------------------------------------- basic objects


def g_val(n):
    """g(n) for n a power of two, recurrence (1) of the paper."""
    memo = {1: 1, 2: 2}

    def g(x):
        if x not in memo:
            memo[x] = 3 * g(x // 2) ** 2 - 2 * g(x // 4) ** 4
        return memo[x]
    return g(n)


def ghat(x):
    """Definition 3: product of g(2^e) over the binary digits of x (empty product 1)."""
    v, e = 1, 0
    while x:
        if x & 1:
            v *= g_val(1 << e)
        x >>= 1
        e += 1
    return v


def G(size):
    """G(1) = (1); G(2^(m+1)) = [[G, G + 2^m], [G + 2^m, G]] (section 3)."""
    g = [[1]]
    m = 1
    while m < size:
        g = [row + [v + m for v in row] for row in g] + [[v + m for v in row] + row for row in g]
        m *= 2
    assert m == size
    return g


def S(m):
    """S(m): addition table of the cyclic group of order m with one added to each element (section 10)."""
    return [[(i + j) % m + 1 for j in range(m)] for i in range(m)]


def D(L):
    """One step of the DS method (section 10): each element k -> 2k-1 gives the upper-left and lower-right
    quadrants; the other two quadrants hold numbers that, added to their symmetric counterpart about the
    vertical centre axis, sum to 2N+1 (N = order of L)."""
    N = len(L)
    A = [[2 * x - 1 for x in row] for row in L]
    mirror = [[2 * N + 1 - A[i][N - 1 - j] for j in range(N)] for i in range(N)]
    return [A[i] + mirror[i] for i in range(N)] + [mirror[i] + A[i] for i in range(N)]


def DtS(t, m):
    M = S(m)
    for _ in range(t):
        M = D(M)
    return M


def cross(n):
    """n-cross as the paper defines 6cross: 1..n in increasing order in row 1; the odd numbers proceed
    diagonally to the right down the matrix (wrapping to column 1), the even numbers diagonally to the left
    (wrapping to the right-most column)."""
    M = [[0] * n for _ in range(n)]
    for c in range(n):
        v = c + 1
        for r in range(n):
            col = (c + r) % n if v % 2 == 1 else (c - r) % n
            M[r][col] = v
    return M


# Appendix B / Fig. 8 (H(5) read off Fig. 8 and Fig. 11; H(7) from Appendix B)
H5 = [[5, 3, 1, 4, 10],
      [2, 1, 9, 11, 3],
      [1, 2, 8, 10, 9],
      [6, 8, 7, 1, 2],
      [7, 4, 3, 2, 1]]
H7 = [[1, 2, 3, 4, 5, 6, 7],
      [5, 3, 2, 1, 8, 7, 6],
      [2, 1, 4, 3, 6, 5, 8],
      [3, 8, 5, 7, 2, 4, 1],
      [4, 5, 7, 6, 1, 3, 2],
      [6, 7, 1, 2, 3, 8, 4],
      [7, 6, 8, 5, 4, 1, 3]]
SIXCROSS_APPENDIX = [[1, 2, 3, 4, 5, 6],
                     [2, 1, 4, 3, 6, 5],
                     [5, 4, 1, 6, 3, 2],
                     [4, 5, 6, 1, 2, 3],
                     [3, 6, 5, 2, 1, 4],
                     [6, 3, 2, 5, 4, 1]]
S3_H1 = [[1, 2, 3], [3, 1, 2], [2, 3, 1]]   # Appendix B, the matrix from which H1 and H2 are derived for k = 3


def permute_columns(M, order):
    """New column c = old column order[c] (order 0-based)."""
    return [[row[order[c]] for c in range(len(order))] for row in M]


H5_H1 = permute_columns(H5, [2, 1, 0, 3, 4])            # "permute columns 1 and 3"
# Appendix B: "column permutation (1,4,2,7,5,3,6)". Read as "old line i goes to position p_i" and applied to the
# ROWS this gives Thurber's h(15) = 25011 (h15_perms.py: the only one of the 5040 row permutations that does;
# no column permutation does). Applied to the columns as a new column order it gives 24926.
H7_H1 = [H7[r] for r in [0, 2, 5, 1, 4, 6, 3]]
H7_H1_COLREADING = permute_columns(H7, [0, 3, 1, 6, 4, 2, 5])

# ---------------------------------------------------------------- conversions


def pl_keys(P):
    return [list(r) for r in P], [[-x for x in r] for r in P]


def keys_to_instance(KM, KW):
    n = len(KM)
    for i in range(n):
        assert len(set(KM[i])) == n, "row %d of the man keys is not strict" % i
    for j in range(n):
        assert len(set(KW[i][j] for i in range(n))) == n, "column %d of the woman keys is not strict" % j
    men = [sorted(range(n), key=lambda j: KM[i][j]) for i in range(n)]
    women = [sorted(range(n), key=lambda i: KW[i][j]) for j in range(n)]
    return n, men, women


def pl_instance(P):
    return keys_to_instance(*pl_keys(P))


def instance_keys(inst):
    n, men, women = inst
    KM = [[0] * n for _ in range(n)]
    KW = [[0] * n for _ in range(n)]
    for i in range(n):
        for r, j in enumerate(men[i]):
            KM[i][j] = r
    for j in range(n):
        for r, i in enumerate(women[j]):
            KW[i][j] = r
    return KM, KW


def read_prefs(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        rows.append([int(x) for x in s.split()])
    if len(rows[0]) == 1 and len(rows) % 2 == 1:
        rows = rows[1:]
    n = len(rows) // 2
    assert len(rows) == 2 * n and all(sorted(r) == list(range(1, n + 1)) for r in rows), path
    return n, [[w - 1 for w in r] for r in rows[:n]], [[m - 1 for m in r] for r in rows[n:]]


def write_prefs(path, inst, comment):
    n, men, women = inst
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for c in comment.splitlines():
            f.write("# " + c + "\n")
        for r in men + women:
            f.write(" ".join(str(x + 1) for x in r) + "\n")


def write_matrix(path, P, comment):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for c in comment.splitlines():
            f.write("# " + c + "\n")
        for r in P:
            f.write(" ".join(str(x) for x in r) + "\n")


# ---------------------------------------------------------------- counting


def count(inst):
    n, men, women = inst
    mpref = {m + 1: [w + 1 for w in men[m]] for m in range(n)}
    wpref = {w + 1: [m + 1 for m in women[w]] for w in range(n)}
    rots, before = rotation_count.rotations_and_poset(mpref, wpref)
    down, up = rotation_count.closure(before)
    return rotation_count.count_downsets(down, up)


def count_enum(inst, collect=None):
    n, men, women = inst
    return enum_count.count(n, men, women, collect=collect)


def count_pl(P):
    return count(pl_instance(P))


# ---------------------------------------------------------------- section 7 composition X x H(k)


def compose_pl(X, Hk, H1=None, H2=None):
    """X x H(k) exactly as section 7 / Fig. 7 / Fig. 8 describe it, on pseudo-Latin matrices.
    X upper left, H(k) lower right. H1 (= H2 unless given) is H(k) with rows/columns permuted (the caller
    passes the permuted matrix), plus c0 = max(max(X), max(H(k))). Bottom border, left to right: H1, H1 + M,
    H1 + 2M, ... (M = max(H(k))); right border, bottom to top: H2, H2 + M, ...; when k does not divide N the
    last, partial, copy holds the first k' columns (bottom border) / first k' rows (right border, at the
    top) with the constant a full copy would have had."""
    N, k = len(X), len(Hk)
    if H1 is None:
        H1 = Hk
    if H2 is None:
        H2 = H1
    c0 = max(max(map(max, X)), max(map(max, Hk)))
    M = max(map(max, Hk))
    n = N + k
    P = [[None] * n for _ in range(n)]
    for i in range(N):
        for j in range(N):
            P[i][j] = X[i][j]
    for r in range(k):
        for c in range(k):
            P[N + r][N + c] = Hk[r][c]
    for r in range(k):                       # bottom border
        for j in range(N):
            q, c = divmod(j, k)
            P[N + r][j] = H1[r][c] + c0 + q * M
    full = N // k
    for q in range(full):                    # right border, full copies from the bottom up
        top = N - (q + 1) * k
        for r in range(k):
            for c in range(k):
                P[top + r][N + c] = H2[r][c] + c0 + q * M
    for r in range(N - full * k):            # partial copy at the top: first k' rows
        for c in range(k):
            P[r][N + c] = H2[r][c] + c0 + full * M
    return P


def compose_keys(X, Hk, H1=None, H2=None):
    """Same layout for arbitrary instances given as key pairs (only orders inside rows/columns matter, so
    this is the order-theoretic content of compose_pl; checked equal to it on pseudo-Latin inputs)."""
    (XM, XW), (HM, HW) = X, Hk
    if H1 is None:
        H1 = Hk
    if H2 is None:
        H2 = H1
    H1M, H1W = H1
    H2M, H2W = H2
    N, k = len(XM), len(HM)
    n = N + k
    span = 1 + max(max(abs(v) for r in A for v in r) for A in (XM, XW, HM, HW, H1M, H1W, H2M, H2W))
    BIG = 4 * span
    KM = [[None] * n for _ in range(n)]
    KW = [[None] * n for _ in range(n)]
    for i in range(N):
        for j in range(N):
            KM[i][j], KW[i][j] = XM[i][j], XW[i][j]
    for r in range(k):
        for c in range(k):
            KM[N + r][N + c], KW[N + r][N + c] = HM[r][c], HW[r][c]
    for r in range(k):
        for j in range(N):
            q, c = divmod(j, k)
            KM[N + r][j] = BIG * (q + 1) + H1M[r][c]        # after the corner, copies left to right
            KW[N + r][j] = -BIG + H1W[r][c]                  # border men before the men of X
    full = N // k
    for i in range(N):
        t = N - 1 - i
        q = t // k
        if q < full:
            r = (k - 1) - (t % k)
        else:
            q, r = full, i
        for c in range(k):
            KM[i][N + c] = BIG + H2M[r][c]                   # after the women of X
            KW[i][N + c] = -BIG * (q + 1) + H2W[r][c]        # higher copies first, corner men last
    return KM, KW


# ---------------------------------------------------------------- section 11 puffing up


def puff_pl(P, t):
    """X pf 2^t: each entry k replaced by G(2^t) + (k-1) 2^t."""
    s = 1 << t
    g = G(s)
    n = len(P)
    return [[g[a][b] + (P[i][j] - 1) * s for j in range(n) for b in range(s)] for i in range(n) for a in range(s)]


def lexprod(h1, h2):
    """Lexicographic product h1[h2] of instances (man (x,i) ranks (y,j) by x's list, then i's list)."""
    a, m1, w1 = h1
    b, m2, w2 = h2
    men = [[y * b + j for y in m1[x] for j in m2[i]] for x in range(a) for i in range(b)]
    women = [[y * b + j for y in w1[x] for j in w2[i]] for x in range(a) for i in range(b)]
    return a * b, men, women


# ---------------------------------------------------------------- Theorem 2 (Fig. 6)


def theorem2(A, B):
    """Fig. 6: A of size n (upper left, women's rankings raised by k), B of size k <= n.
    Entries are (man's rank, woman's rank) pairs: A1 = (h, l + k); B1 (lower right) = (h', l' + n);
    bottom border, left to right: (h' + k, l'), (h' + 2k, l'), ...; right border, bottom to top:
    (h' + n, l' + n - k), (h' + n, l' + n - 2k), .... A partial copy (k not dividing n) takes the first
    columns (bottom) / first rows (right border, at the top) with the next shift; ranks are then
    compressed preserving order, as the proof says."""
    n, k = A[0], B[0]
    AM, AW = instance_keys(A)
    BM, BW = instance_keys(B)
    # keys are 0-based ranks; h = key + 1
    N = n + k
    KM = [[None] * N for _ in range(N)]
    KW = [[None] * N for _ in range(N)]
    for i in range(n):
        for j in range(n):
            KM[i][j], KW[i][j] = AM[i][j] + 1, AW[i][j] + 1 + k
    for r in range(k):
        for c in range(k):
            KM[n + r][n + c], KW[n + r][n + c] = BM[r][c] + 1, BW[r][c] + 1 + n
    for r in range(k):
        for j in range(n):
            q, c = divmod(j, k)
            KM[n + r][j] = BM[r][c] + 1 + (q + 1) * k
            KW[n + r][j] = BW[r][c] + 1
    full = n // k
    for i in range(n):
        t = n - 1 - i
        q = t // k
        if q < full:
            r = (k - 1) - (t % k)
        else:
            q, r = full, i
        for c in range(k):
            KM[i][n + c] = BM[r][c] + 1 + n
            KW[i][n + c] = BW[r][c] + 1 + n - (q + 1) * k
    return keys_to_instance(KM, KW)


# ---------------------------------------------------------------- representability (task E)


def pl_representable(inst, cells=None):
    """Is there a pseudo-Latin matrix whose reading gives these lists (restricted to `cells`, a set of
    (man, woman) pairs, if given)? Relation: (i,j) < (i,j') if man i prefers j to j'; (i,j) < (i',j) if
    woman j prefers i' to i. Returns (acyclic, matrix or None, cycle or None)."""
    n, men, women = inst
    if cells is None:
        cells = {(i, j) for i in range(n) for j in range(n)}
    succ = {c: [] for c in cells}
    for i in range(n):
        lst = [j for j in men[i] if (i, j) in cells]
        for a, b in zip(lst, lst[1:]):
            succ[(i, a)].append((i, b))
    for j in range(n):
        lst = [i for i in women[j] if (i, j) in cells]          # most preferred first
        for a, b in zip(lst, lst[1:]):
            succ[(b, j)].append((a, j))                          # less preferred man's cell gets a smaller entry
    indeg = {c: 0 for c in cells}
    for c in cells:
        for d in succ[c]:
            indeg[d] += 1
    order = []
    stack = sorted([c for c in cells if indeg[c] == 0])
    while stack:
        c = stack.pop()
        order.append(c)
        for d in succ[c]:
            indeg[d] -= 1
            if indeg[d] == 0:
                stack.append(d)
    if len(order) == len(cells):
        val = {c: t + 1 for t, c in enumerate(order)}
        P = [[val.get((i, j)) for j in range(n)] for i in range(n)]
        return True, P, None
    # find a cycle among the remaining cells
    # every unprocessed cell has an unprocessed predecessor: walk backwards until a cell repeats
    rem = {c for c in cells if indeg[c] > 0}
    pred = {c: [] for c in rem}
    for c in rem:
        for d in succ[c]:
            if d in rem:
                pred[d].append(c)
    seen = {}
    path = []
    c = min(rem)
    while c not in seen:
        seen[c] = len(path)
        path.append(c)
        c = pred[c][0]
    cyc = path[seen[c]:]
    cyc.reverse()                     # forward direction: each cell must get a smaller entry than the next
    return False, None, cyc


def stable_pairs(inst):
    found = []
    c = count_enum(inst, collect=found)
    pairs = set()
    for mt in found:
        for m, w in enumerate(mt):
            pairs.add((m, w))
    return c, pairs
