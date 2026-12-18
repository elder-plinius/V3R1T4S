#!/usr/bin/env python3
"""Rebuild the odd-order instances of the 2025 poster of Haselman, Rockwell, Eilers and Marks from the rules
printed on it, and check them against its formula #SM(n) = 2*A065982(k) - A001791(k), n = 2k+1.

Rules as printed on the poster (read from the screenshots):
  men's table:   "Alternate rows between 1..n and n..1. Rotate rows with wraparound such that first column is
                 1..n."            example n = 5:  12345 / 21543 / 34512 / 43215 / 51234
  women's table: "First row is n..1 strictly decreasing. Odd columns decrement by 2 beginning in Row 2,
                 repeating each odd twice, with wraparound. Even columns increment by 2 beginning in Row 3,
                 repeating each even twice, with wraparound."
                                   example n = 5:  54321 / 34125 / 32145 / 12543 / 14523
The poster does not say on the screenshot whether a table row is a preference list or a row of ranks, nor
whether the women's table is indexed by woman or by man (the related OEIS files use rank tables indexed by
man). All readings are tried; a reading counts only if it reproduces the formula values for every odd order
from 5 to 15 (16, 81, 388, 1790, 8048, 35525).

Usage: poster_instances.py OUT_DIR   (writes poster_n<N>.prefs for the reading that reproduces the formula)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rotation_count  # noqa: E402
import enum_count      # noqa: E402

FORMULA = {5: 16, 7: 81, 9: 388, 11: 1790, 13: 8048, 15: 35525, 17: 154684, 19: 666498}


def men_table(n):
    rows = []
    for i in range(1, n + 1):
        seq = list(range(1, n + 1)) if i % 2 else list(range(n, 0, -1))
        j = seq.index(i)
        rows.append(seq[j:] + seq[:j])
    return rows


def women_table(n):
    odds = list(range(n, 0, -2))            # n, n-2, ..., 1  (n odd)
    evens = list(range(2, n, 2))            # 2, 4, ..., n-1
    t = [[0] * n for _ in range(n)]
    t[0] = list(range(n, 0, -1))
    for c in range(n):
        v = t[0][c]
        if v % 2:                           # odd column value: decrement by 2 from row 2, each twice
            p = odds.index(v)
            for r in range(1, n):
                t[r][c] = odds[(p + 1 + (r - 1) // 2) % len(odds)]
        else:                               # even: increment by 2 from row 3, each twice
            p = evens.index(v)
            t[1][c] = v
            for r in range(2, n):
                t[r][c] = evens[(p + 1 + (r - 2) // 2) % len(evens)]
    return t


def ranks_to_lists(rows):
    """Row i holds ranks: entry j = rank given to j+1. Returns preference lists."""
    return [[j + 1 for j in sorted(range(len(r)), key=lambda j: r[j])] for r in rows]


def transpose(t):
    return [list(c) for c in zip(*t)]


def is_perm_table(t):
    n = len(t)
    return all(sorted(r) == list(range(1, n + 1)) for r in t)


def count(men, women):
    n = len(men)
    mpref = {m: list(men[m - 1]) for m in range(1, n + 1)}
    wpref = {w: list(women[w - 1]) for w in range(1, n + 1)}
    rots, before = rotation_count.rotations_and_poset(mpref, wpref)
    down, up = rotation_count.closure(before)
    return rotation_count.count_downsets(down, up)


def readings(n):
    m, w = men_table(n), women_table(n)
    out = {}
    for mname, mt in (("men rows = lists", m), ("men rows = ranks", ranks_to_lists(m))):
        for wname, wt in (("women rows = lists, row per woman", w),
                          ("women rows = ranks, row per woman", ranks_to_lists(w)),
                          ("women table indexed by man, entries = rank the woman gives him",
                           ranks_to_lists(transpose(w)) if is_perm_table(transpose(w)) else None),
                          ("women table indexed by man, columns = lists", transpose(w) if is_perm_table(transpose(w)) else None)):
            if wt is None or not is_perm_table(wt) or not is_perm_table(mt):
                continue
            out[mname + " | " + wname] = (mt, wt)
    return out


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    print("men's table n = 5:", men_table(5))
    print("women's table n = 5:", women_table(5))
    good = None
    for name in readings(5):
        vals = []
        for n in (5, 7, 9, 11, 13, 15):
            mt, wt = readings(n)[name]
            vals.append(count(mt, wt))
        ok = vals == [FORMULA[n] for n in (5, 7, 9, 11, 13, 15)]
        print("reading [%s]: counts for n = 5..15: %s -> %s" % (name, vals, "REPRODUCES THE FORMULA" if ok else "no"))
        if ok and good is None:
            good = name
    if good is None:
        print("no reading reproduces the formula; the poster's instances are NOT rebuilt")
        return 1
    for n in (5, 7, 9, 11, 13, 15, 17, 19):
        mt, wt = readings(n)[good]
        c = count(mt, wt)
        path = os.path.join(out, "poster_n%d.prefs" % n)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write("# order %d instance rebuilt from the rules on the 2025 poster of Haselman, Rockwell, Eilers, Marks; "
                    "reading: %s; %d stable matchings\n" % (n, good, c))
            for r in mt + wt:
                f.write(" ".join(str(x) for x in r) + "\n")
        extra = ""
        if n <= 15:
            nn, men, women = enum_count.load(path)
            extra = "; enumeration recount %d" % enum_count.count(nn, men, women)
        print("order %d: %d (formula %d)%s -> %s" % (n, c, FORMULA[n], extra, os.path.basename(path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
