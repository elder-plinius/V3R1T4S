#!/usr/bin/env python3
"""Calibration of the two counters of this run (enum_count.py, rotation_count.py) before anything is scored.

  calibrate.py ONG_FILE MERGED_DIR OUT_DIR

1. The five instances of the file linked from OEIS A357271 (Ong, Ang, Ho, Eilers, Marks, Buzi): the comment
   blocks "order N example with K SM" hold ranking tables whose entry "a,b" in row i, column j means that
   man i ranks woman j as his a-th choice and she ranks him as her b-th choice (the explanation in the file).
   They are converted to preference lists, written to OUT_DIR, cross-checked against the MiniZinc arrays of
   the same file, and counted by both counters. The published values are 81, 365, 1690, 7123, 27059.
2. The four instances merged in the record repository (7698, 9836, 27510, 30362).
3. Small exact values: the order-4 Latin-square instance (10) and the order-2 instance (2).
4. Random instances of orders 2..8: both counters, plus a naive count over all n! perfect matchings for
   orders up to 6, must agree on every one.
Prints one line per check and a final line CALIBRATION PASS or CALIBRATION FAIL.
"""
import itertools
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import enum_count          # noqa: E402
import rotation_count      # noqa: E402

bad = 0


def say(ok, text):
    global bad
    if not ok:
        bad += 1
    print(("ok   " if ok else "FAIL ") + text)


def write_prefs(path, comment, men, women):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# " + comment + "\n")
        for row in list(men) + list(women):
            f.write(" ".join(str(x) for x in row) + "\n")


def both(path):
    n, men, women = enum_count.load(path)
    a = enum_count.count(n, men, women)
    n2, r, b = rotation_count.count_file(path)
    return n, a, b


def naive(n, men, women):
    mr = [{w: i for i, w in enumerate(row)} for row in men]
    wr = [{m: i for i, m in enumerate(row)} for row in women]
    total = 0
    for perm in itertools.permutations(range(n)):
        inv = [0] * n
        for m, w in enumerate(perm):
            inv[w] = m
        stable = True
        for m in range(n):
            for w in range(n):
                if mr[m][w + 1] < mr[m][perm[m] + 1] and wr[w][m + 1] < wr[w][inv[w] + 1]:
                    stable = False
                    break
            if not stable:
                break
        total += stable
    return total


def ong_instances(text):
    out = []
    for m in re.finditer(r"/\*\s*[Oo]rder (\d+) example with (\d+) SM\s*\n(.*?)\*/", text, re.S):
        n, k = int(m.group(1)), int(m.group(2))
        # an entry is "a,b"; the order-15 table of the file writes it with blanks ("a, b")
        rows = [re.findall(r"(\d+)\s*,\s*(\d+)", ln) for ln in m.group(3).strip().splitlines() if ln.strip()]
        assert len(rows) == n and all(len(r) == n for r in rows), "table shape for order %d" % n
        mrank = [[int(c[0]) for c in r] for r in rows]          # man i ranks woman j
        wrank = [[int(rows[i][j][1]) for i in range(n)] for j in range(n)]   # woman j ranks man i
        men = [[j + 1 for j in sorted(range(n), key=lambda j: mrank[i][j])] for i in range(n)]
        women = [[i + 1 for i in sorted(range(n), key=lambda i: wrank[j][i])] for j in range(n)]
        out.append((n, k, men, women, mrank, wrank))
    return out


def minizinc_arrays(text):
    """{n: (rankWomen, rankMen)} as lists of rows, from the MiniZinc assignments in the file."""
    res = {}
    for m in re.finditer(r"n\s*=\s*(\d+)\s*;\s*rankWomen\s*=\s*\[(.*?)\]\s*;\s*rankMen\s*=\s*\[(.*?)\]\s*;", text, re.S):
        n = int(m.group(1))
        arrs = []
        for body in (m.group(2), m.group(3)):
            nums = [int(x) for x in re.findall(r"\d+", body)]
            assert len(nums) == n * n, "array size for order %d" % n
            arrs.append([nums[i * n:(i + 1) * n] for i in range(n)])
        res[n] = tuple(arrs)
    return res


def main(argv):
    ong_file, merged_dir, out_dir = argv[1], argv[2], argv[3]
    os.makedirs(out_dir, exist_ok=True)
    text = open(ong_file, encoding="utf-8").read().replace("\r\n", "\n")
    inst = ong_instances(text)
    mz = minizinc_arrays(text)
    say(len(inst) == 5, "instance file: %d ranking tables found (5 expected)" % len(inst))
    for n, k, men, women, mrank, wrank in inst:
        p = os.path.join(out_dir, "ong_n%d_%d.prefs" % (n, k))
        write_prefs(p, "order %d instance of the file linked from OEIS A357271 (Ong et al.), published value %d; "
                       "converted from its ranking table" % (n, k), men, women)
        if n in mz:
            # one of the two arrays must be the table of ranks given by the men, the other by the women
            a, b = mz[n]
            same = (a == wrank and b == mrank) or (a == mrank and b == wrank)
            say(same, "order %d: the MiniZinc arrays of the file agree with its ranking table" % n)
        else:
            say(False, "order %d: MiniZinc arrays not found" % n)
        nn, c1, c2 = both(p)
        say(nn == n and c1 == k and c2 == k,
            "order %d published %d: enumeration %d, rotation poset %d" % (n, k, c1, c2))
    merged = [("2026-10-14-r-nikhil-ec9b2daf/object/instance_n13.txt", 7698),
              ("2026-10-15-r-nikhil-30437fed/object/object.prefs", 9836),
              ("2026-10-14-r-nikhil-3a7359d3/object/instance_n15.txt", 27510),
              ("2026-10-15-r-nikhil-ed514711/object/instance_n15.txt", 30362)]
    for relp, k in merged:
        nn, c1, c2 = both(os.path.join(merged_dir, relp))
        say(c1 == k and c2 == k, "merged %s, value %d: enumeration %d, rotation poset %d" % (relp, k, c1, c2))
    small = [("cases/pos_knuth_order4.prefs", 10)]
    for relp, k in small:
        nn, c1, c2 = both(os.path.join(HERE, relp))
        say(c1 == k and c2 == k, "small %s, value %d: enumeration %d, rotation poset %d" % (relp, k, c1, c2))
    p2 = os.path.join(out_dir, "order2_two.prefs")
    write_prefs(p2, "order 2, 2 stable matchings", [[1, 2], [2, 1]], [[2, 1], [1, 2]])
    nn, c1, c2 = both(p2)
    say(c1 == 2 and c2 == 2, "order 2 instance: enumeration %d, rotation poset %d (2 expected)" % (c1, c2))
    rng = random.Random(20261128)
    trials = mism = naive_checked = 0
    tmp = os.path.join(out_dir, "_random.prefs")
    biggest = 0
    for n in range(2, 9):
        for _ in range(400):
            men = [rng.sample(range(1, n + 1), n) for _ in range(n)]
            women = [rng.sample(range(1, n + 1), n) for _ in range(n)]
            write_prefs(tmp, "random", men, women)
            nn, c1, c2 = both(tmp)
            trials += 1
            biggest = max(biggest, c1)
            if c1 != c2:
                mism += 1
            if n <= 6:
                naive_checked += 1
                if naive(n, men, women) != c1:
                    mism += 1
    os.remove(tmp)
    say(mism == 0, "random instances of orders 2..8: %d trials, %d also against a pass over all n! matchings "
                   "(orders 2..6), %d disagreements, largest count seen %d" % (trials, naive_checked, mism, biggest))
    print("CALIBRATION PASS" if bad == 0 else "CALIBRATION FAIL (%d)" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
