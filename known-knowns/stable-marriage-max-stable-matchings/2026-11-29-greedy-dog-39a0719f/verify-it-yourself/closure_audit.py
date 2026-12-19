#!/usr/bin/env python3
"""Composition closure audit for the cell n = 10 (PREREG.md, threshold T5).

  closure_audit.py ORDER5_RESTART_FILE WORKDIR_FOR_FILES

1. Direct sums: the largest product of best known values over all partitions of 10 into at least two parts.
   Best known values used for orders 1..9 (sources in scout.md): 1, 2, 3, 10, 16, 48, 85, 268, 365.
2. Products with the order-2 instance: for every order-5 word in ORDER5_RESTART_FILE (lines
   "RESTART n=5 count=16 ... : word" printed by the search program), build the instance with ops2inst.py,
   count it with both counters of this run, then build H[K2] (the doubling) and K2[H] with lexprod.py and
   count both products with both counters. Reports the largest product count seen.
3. Pattern validation: every H[K2] must show pattern B2a of blocks_and_lists.py and every K2[H] pattern B2b
   (validation of those tests on known positives). The stable pairs are taken from an explicit enumeration.
Prints a summary line "CLOSURE AUDIT: largest composition value evaluated = <v>".
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "checker"))   # layout of the run folder
sys.path.insert(0, HERE)                                   # flat layout (all programs in one folder)
OPS2INST = [p for p in (os.path.join(HERE, "code", "ops2inst.py"), os.path.join(HERE, "ops2inst.py"),
                        os.path.join(HERE, "..", "how-built", "ops2inst.py")) if os.path.isfile(p)][0]
import enum_count        # noqa: E402
import rotation_count    # noqa: E402
import lexprod           # noqa: E402
import blocks_and_lists  # noqa: E402

BEST = {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 85, 8: 268, 9: 365}


def partitions(n, largest=None):
    largest = largest or n
    if n == 0:
        yield []
        return
    for k in range(min(n, largest), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def write(path, rows, comment):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# " + comment + "\n")
        for r in rows:
            f.write(" ".join(str(v) for v in r) + "\n")


def both(path):
    n, men, women = enum_count.load(path)
    found = []
    a = enum_count.count(n, men, women, collect=found)
    _, r, b = rotation_count.count_file(path)
    return n, a, b, found


def main():
    restart_file, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    # 1. direct sums
    best_sum, best_parts = 0, None
    for p in partitions(10):
        if len(p) < 2:
            continue
        v = 1
        for k in p:
            v *= BEST[k]
        if v > best_sum:
            best_sum, best_parts = v, p
    print("1. direct sums: largest product of best known values over partitions of 10 = %d (parts %s)"
          % (best_sum, best_parts))
    # 2. products
    k2 = os.path.join(out, "k2.prefs")
    write(k2, [[1, 2], [2, 1], [2, 1], [1, 2]], "order-2 instance with 2 stable matchings")
    n2, c2a, c2b, _ = both(k2)
    print("   order-2 instance: enumeration %d, rotation poset %d" % (c2a, c2b))
    words = []
    for line in open(restart_file, encoding="utf-8"):
        if line.startswith("RESTART") and "count=16" in line:
            w = line.split(":", 1)[1].strip()
            if w not in words:
                words.append(w)
    print("2. order-5 words with 16 in %s: %d distinct" % (os.path.basename(restart_file), len(words)))
    largest = 0
    seen_instances = set()
    mismatch = 0
    twin_fail = 0
    for i, w in enumerate(words, 1):
        txt = subprocess.run([sys.executable, "-I", OPS2INST, w, "5"],
                             capture_output=True, text=True, check=True).stdout
        rows = [[int(x) for x in ln.split()] for ln in txt.splitlines()[1:] if ln.strip()]
        h = os.path.join(out, "order5_%02d.prefs" % i)
        write(h, rows, "order-5 instance from word %d: %s" % (i, w))
        seen_instances.add(tuple(tuple(r) for r in rows))
        n, a, b, _ = both(h)
        line = "   word %2d: order-5 instance %d / %d" % (i, a, b)
        for label, first, second in (("H[K2]", h, k2), ("K2[H]", k2, h)):
            prod_rows = lexprod.product(lexprod.read(first), lexprod.read(second))
            pth = os.path.join(out, "order5_%02d_%s.prefs" % (i, label.replace("[", "_").replace("]", "")))
            write(pth, prod_rows, "%s for order-5 word %d" % (label, i))
            pn, pa, pb, found = both(pth)
            if pa != pb:
                mismatch += 1
            largest = max(largest, pa, pb)
            matchings = [[x + 1 for x in mt] for mt in found]
            pn2, pmen, pwomen = blocks_and_lists.read_instance(pth)
            res = blocks_and_lists.patterns(pn2, pmen, pwomen, matchings, quiet=True)
            lonely = res["lonely_men"] + res["lonely_women"]
            want = "b2a" if label == "H[K2]" else "b2b"
            if lonely or not res[want]:
                twin_fail += 1
            line += " | %s: %d / %d, B2w twins %s, B2a %s, B2b %s" % (
                label, pa, pb, "all" if not lonely else "MISSING",
                "present" if res["b2a"] else "absent", "present" if res["b2b"] else "absent")
        print(line)
    print("   distinct order-5 preference tables among them: %d" % len(seen_instances))
    print("   counter disagreements on products: %d; products that fail the pattern they must show (H[K2]: B2a, K2[H]: B2b): %d" % (mismatch, twin_fail))
    print("CLOSURE AUDIT: largest composition value evaluated = %d" % max(largest, best_sum))


if __name__ == "__main__":
    main()
