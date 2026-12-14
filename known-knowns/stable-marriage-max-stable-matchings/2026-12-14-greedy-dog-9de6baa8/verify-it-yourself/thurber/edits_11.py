"""Trivial edits of published objects that yield an instance of order 11 (PREREG T4 (d)).

  python -I edits_11.py POSTER_DIR restrict12 | restrict13 | transpose | climb SECONDS

restrict12: every restriction to order 11 (one man and one woman deleted) of the available instances of order 12.
restrict13: every restriction to order 11 (two men and two women deleted) of the available instances of order 13.
transpose:  every single transposition of two entries inside one list of each published order-11 instance.
climb:      steepest ascent by such transpositions from each published order-11 instance, until no single
            transposition improves or the time cap per instance is reached (a search, not a proof).
Counts by the rotation counter of tlib (T.count); each reported maximum is recounted by enumeration.
"""
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PDIR, mode = sys.argv[1], sys.argv[2]
OUT = os.path.join(HERE, "built11")
os.makedirs(OUT, exist_ok=True)


def part(name):
    return T.read_prefs(os.path.join(HERE, "parts", name))


def poster(n):
    return T.read_prefs(os.path.join(PDIR, "poster_n%d.prefs" % n))


def delete(inst, men_gone, women_gone):
    n, men, women = inst
    keep_m = [i for i in range(n) if i not in men_gone]
    keep_w = [j for j in range(n) if j not in women_gone]
    wmap = {j: t for t, j in enumerate(keep_w)}
    mmap = {i: t for t, i in enumerate(keep_m)}
    new_men = [[wmap[w] for w in men[i] if w in wmap] for i in keep_m]
    new_women = [[mmap[m] for m in women[j] if m in mmap] for j in keep_w]
    return (len(keep_m), new_men, new_women)


def restrictions(name, inst, d):
    n = inst[0]
    assert n - d == 11
    best, seen, binst = 0, 0, None
    for mg in itertools.combinations(range(n), d):
        for wg in itertools.combinations(range(n), d):
            r = delete(inst, set(mg), set(wg))
            v = T.count(r)
            seen += 1
            if v > best:
                best, binst = v, r
    print("%-52s (%d): %d restrictions to order 11; largest count %d (enumeration recount %d)"
          % (name, T.count(inst), seen, best, T.count_enum(binst)))
    sys.stdout.flush()
    return best


def neighbours(inst):
    n, men, women = inst
    for side in (0, 1):
        lists = men if side == 0 else women
        for i in range(n):
            for a in range(n):
                for b in range(a + 1, n):
                    new = [list(r) for r in lists]
                    new[i][a], new[i][b] = new[i][b], new[i][a]
                    yield (n, new, women) if side == 0 else (n, men, new)


def transpositions(name, inst):
    base = T.count(inst)
    best, seen, binst, better = 0, 0, None, 0
    for nb in neighbours(inst):
        v = T.count(nb)
        seen += 1
        better += v > base
        if v > best:
            best, binst = v, nb
    print("%-40s (%d): %d single transpositions inside one list; largest count %d (enumeration recount %d); "
          "%d of them above %d" % (name, base, seen, best, T.count_enum(binst), better, base))
    sys.stdout.flush()
    return best


def climb(name, inst, secs, tag):
    t_end = time.time() + secs
    cur, cv, steps = inst, T.count(inst), 0
    print("climb from %s: start %d" % (name, cv))
    while time.time() < t_end:
        best, binst = cv, None
        for nb in neighbours(cur):
            v = T.count(nb)
            if v > best:
                best, binst = v, nb
            if time.time() >= t_end:
                break
        if binst is None:
            print("  no single transposition improves %d: local maximum after %d steps" % (cv, steps))
            break
        cur, cv, steps = binst, best, steps + 1
        print("  step %d: %d" % (steps, cv))
        sys.stdout.flush()
    else:
        print("  time cap reached after %d steps at %d" % (steps, cv))
    T.write_prefs(os.path.join(OUT, "climb_%s.prefs" % tag), cur, "steepest ascent by single transpositions from %s: %d"
                  % (name, cv))
    print("climb from %s: end %d (enumeration recount %d), %d steps" % (name, cv, T.count_enum(cur), steps))
    sys.stdout.flush()
    return cv


pc = T.pl_instance
if mode == "restrict12":
    K2 = (2, [[0, 1], [1, 0]], [[1, 0], [0, 1]])
    c6, ds3 = pc(T.cross(6)), pc(T.DtS(1, 3))
    vals = [restrictions("D^2S(3) (Thurber, Table 3 for n = 12)", pc(T.DtS(2, 3)), 1),
            restrictions("DS(3) pf 2", pc(T.puff_pl(T.DtS(1, 3), 1)), 1),
            restrictions("6cross pf 2", pc(T.puff_pl(T.cross(6), 1)), 1),
            restrictions("G(8) x G(4) (A069156, n = 12)", pc(T.compose_pl(T.G(8), T.G(4))), 1),
            restrictions("lexicographic product 6cross[K2]", T.lexprod(c6, K2), 1),
            restrictions("lexicographic product K2[6cross]", T.lexprod(K2, c6), 1),
            restrictions("lexicographic product DS(3)[K2]", T.lexprod(ds3, K2), 1),
            restrictions("lexicographic product K2[DS(3)]", T.lexprod(K2, ds3), 1)]
    print("largest restriction of an order-12 instance to order 11: %d" % max(vals))
elif mode == "restrict13":
    vals = [restrictions("merged 9836", part("merged_n13_9836.prefs"), 2),
            restrictions("poster 8048", poster(13), 2),
            restrictions("merged 7698", part("merged_n13_7698.prefs"), 2),
            restrictions("Ong 7123", part("ong_n13_7123.prefs"), 2),
            restrictions("D^2S(3) x G(1) (Thurber, Table 3 for n = 13)", pc(T.compose_pl(T.DtS(2, 3), T.G(1))), 2),
            restrictions("G(8) x H(5) (A069156, n = 13)", pc(T.compose_pl(T.G(8), T.H5, T.H5_H1)), 2)]
    print("largest restriction of an order-13 instance to order 11: %d" % max(vals))
elif mode == "transpose":
    vals = [transpositions("poster order-11 instance", poster(11)),
            transpositions("Ong et al. order-11 instance", part("ong_n11_1690.prefs")),
            transpositions("6cross x H(5) (Thurber, h(11))", pc(T.compose_pl(T.cross(6), T.H5, T.H5_H1)))]
    print("largest single transposition of a published order-11 instance: %d" % max(vals))
elif mode == "climb":
    secs = float(sys.argv[3])
    vals = [climb("the poster's order-11 instance", poster(11), secs, "poster11"),
            climb("the order-11 instance of Ong et al.", part("ong_n11_1690.prefs"), secs, "ong11")]
    print("largest value reached by a climb from a published order-11 instance: %d" % max(vals))
