#!/usr/bin/env python3
"""Count stable matchings through the rotation poset (Irving and Leather 1986; Gusfield and Irving 1989).

Shares no code with enum_count.py (own parser, own data layout, no enumeration of matchings).

1. Gale-Shapley with the men proposing gives the man-optimal stable matching.
2. From the current matching, s(m) is the first woman after the partner of m on his list who prefers m to
   her partner; next(m) is the partner of that woman. A cycle of next() is an exposed rotation. Eliminating
   exposed rotations one at a time until none is left visits every rotation exactly once.
3. Precedence between rotations (the two rules of Gusfield and Irving, section 3.2):
   rule 1: if (m, w) is a pair of rotation R and rotation Q is the one that gave w to m, then Q precedes R;
   rule 2: if R moves m from x to y and w lies strictly between x and y on the list of m, and Q is the
           rotation that moved w from below m to above m on her list, then Q precedes R.
   The rotation poset is the transitive closure.
4. Stable matchings correspond one-to-one to the closed subsets (down-sets) of the poset; they are counted
   by c(S) = c(S minus up(r)) + c(S minus down(r)), with a split into connected components and a memo.

Usage: rotation_count.py FILE [EXPECTED] -> "order <n>: <r> rotations, <count> down-sets"; exit 1 on a
malformed instance or a mismatch with EXPECTED. Python standard library only.
"""
import sys
from functools import lru_cache


def read_instance(name):
    lines = []
    for raw in open(name, encoding="utf-8").read().splitlines():
        raw = raw.strip()
        if raw == "" or raw[0] == "#":
            continue
        lines.append(tuple(int(tok) for tok in raw.split()))
    if len(lines) >= 3 and len(lines[0]) == 1 and len(lines) == 2 * lines[0][0] + 1:
        lines.pop(0)
    size, odd = divmod(len(lines), 2)
    if odd or size == 0:
        raise SystemExit("MALFORMED: need an even, positive number of list lines, got %d" % len(lines))
    want = set(range(1, size + 1))
    for k, row in enumerate(lines, 1):
        if len(row) != size or set(row) != want:
            raise SystemExit("MALFORMED: list line %d is not a permutation of 1..%d" % (k, size))
    mpref = {m: list(lines[m - 1]) for m in range(1, size + 1)}
    wpref = {w: list(lines[size + w - 1]) for w in range(1, size + 1)}
    return size, mpref, wpref


def man_optimal(mpref, wpos):
    partner_of_w = {}
    nxt = {m: 0 for m in mpref}
    free = list(mpref)
    while free:
        m = free.pop()
        w = mpref[m][nxt[m]]
        nxt[m] += 1
        cur = partner_of_w.get(w)
        if cur is None:
            partner_of_w[w] = m
        elif wpos[w][m] < wpos[w][cur]:
            partner_of_w[w] = m
            free.append(cur)
        else:
            free.append(m)
    return {m: w for w, m in partner_of_w.items()}


def find_cycle(succ, husband):
    """One cycle of the map m -> husband[succ[m]] (defined where succ is), or None."""
    done = set()
    for start in sorted(succ):
        if start in done:
            continue
        seen_at = {}
        path = []
        m = start
        while m in succ and m not in done and m not in seen_at:
            seen_at[m] = len(path)
            path.append(m)
            m = husband[succ[m]]
        if m in seen_at:
            return path[seen_at[m]:]
        done.update(path)
    return None


def rotations_and_poset(mpref, wpref):
    mpos = {m: {w: i for i, w in enumerate(mpref[m])} for m in mpref}
    wpos = {w: {m: i for i, m in enumerate(wpref[w])} for w in wpref}
    wife = man_optimal(mpref, wpos)
    husband = {w: m for m, w in wife.items()}
    gave = {}      # (m, w) -> index of the rotation that gave w to m
    lifted = {}    # (w, m) -> index of the rotation that moved w from below m to above m
    rots = []
    before = []    # before[r] = set of rotations that precede r directly
    while True:
        succ = {}
        for m in mpref:
            for w in mpref[m][mpos[m][wife[m]] + 1:]:
                if wpos[w][m] < wpos[w][husband[w]]:
                    succ[m] = w
                    break
        cycle = find_cycle(succ, husband)
        if cycle is None:
            break
        idx = len(rots)
        pred = set()
        moves = []
        for m in cycle:
            old, new = wife[m], succ[m]
            if (m, old) in gave:
                pred.add(gave[(m, old)])                       # rule 1
            for w in mpref[m][mpos[m][old] + 1: mpos[m][new]]:
                if (w, m) in lifted:
                    pred.add(lifted[(w, m)])                   # rule 2
            moves.append((m, old, new))
        for m, old, new in moves:
            # woman `new` leaves her partner for m: she moves above every man after m up to that partner
            lo, hi = wpos[new][m], wpos[new][husband[new]]
            for x in wpref[new][lo + 1: hi + 1]:
                lifted[(new, x)] = idx
            gave[(m, new)] = idx
        for m, old, new in moves:
            wife[m] = new
        husband = {w: m for m, w in wife.items()}
        rots.append(tuple((m, old) for m, old, new in moves))
        before.append(pred)
    return rots, before


def closure(before):
    r = len(before)
    down = [0] * r
    for i in range(r):          # rotations are found in an order that extends the poset
        bits = 0
        for j in before[i]:
            if j >= i:
                raise SystemExit("INTERNAL: a rotation precedes an earlier one")
            bits |= down[j] | (1 << j)
        down[i] = bits
    up = [0] * r
    for i in range(r):
        d = down[i]
        j = 0
        while d:
            if d & 1:
                up[j] |= 1 << i
            d >>= 1
            j += 1
    return down, up


def count_downsets(down, up):
    r = len(down)
    nbr = [down[i] | up[i] for i in range(r)]

    def components(mask):
        parts = []
        while mask:
            seed = mask & -mask
            comp, frontier = 0, seed
            while frontier:
                comp |= frontier
                grow = 0
                f = frontier
                while f:
                    low = f & -f
                    grow |= nbr[low.bit_length() - 1]
                    f ^= low
                frontier = grow & mask & ~comp
            parts.append(comp)
            mask &= ~comp
        return parts

    @lru_cache(maxsize=None)
    def conn(mask):
        # pivot: the element with the most relatives inside mask
        best, bestdeg = None, -1
        f = mask
        while f:
            low = f & -f
            i = low.bit_length() - 1
            deg = bin(nbr[i] & mask).count("1")
            if deg > bestdeg:
                best, bestdeg = i, deg
            f ^= low
        bit = 1 << best
        without = mask & ~(bit | up[best])      # down-sets that do not contain the pivot
        with_it = mask & ~(bit | down[best])    # down-sets that contain it
        return total(without) + total(with_it)

    def total(mask):
        prod = 1
        for comp in components(mask):
            prod *= conn(comp)
        return prod

    sys.setrecursionlimit(100000)
    return total((1 << r) - 1)


def count_file(name):
    size, mpref, wpref = read_instance(name)
    rots, before = rotations_and_poset(mpref, wpref)
    down, up = closure(before)
    return size, len(rots), count_downsets(down, up)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    size, r, c = count_file(sys.argv[1])
    print("order %d: %d rotations, %d down-sets" % (size, r, c))
    if len(sys.argv) > 2 and int(sys.argv[2]) != c:
        print("MISMATCH: expected %s" % sys.argv[2])
        sys.exit(1)
