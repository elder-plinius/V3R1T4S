"""Follow-up to the CRITERION skeptic's finding (H2 chosen independently of H1 raises 6cross x H(5) from 1253 to
1328): how far does the freedom in (H1, H2) go at order 11? Written by the main session after the panel files
had been read; not part of what the panel saw.

  python -I h1h2_11.py POSTER_DIR joint4 BASE          exhaustive: every pair (H1, H2), each a row x column
                                                        permutation of G(4): 576 x 576 compositions
  python -I h1h2_11.py POSTER_DIR ascent5 BASE CORNER SECONDS SEED
                                                        search: alternating exhaustive scans of H1 (H2 fixed) and
                                                        of H2 (H1 fixed), each over all 14400 row x column
                                                        permutations of the order-5 corner, from random starts,
                                                        until no scan improves or the time cap is reached
BASE: jo85 | ong81 | poster81 | H7 (joint4);  cross6 | DS3 (ascent5).  CORNER: H5 | poster5.
Counts by the rotation counter of tlib; each reported maximum is recounted by enumeration.
"""
import itertools
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PDIR, mode, base = sys.argv[1], sys.argv[2], sys.argv[3]
PL, IK = T.pl_keys, T.instance_keys


def part(name):
    return T.read_prefs(os.path.join(HERE, "parts", name))


def poster(n):
    return T.read_prefs(os.path.join(PDIR, "poster_n%d.prefs" % n))


def perm_keys(K, rp, cp):
    M, W = K
    k = len(rp)
    return ([[M[rp[r]][cp[c]] for c in range(k)] for r in range(k)],
            [[W[rp[r]][cp[c]] for c in range(k)] for r in range(k)])


def value(XK, HK, a, b):
    return T.count(T.keys_to_instance(*T.compose_keys(XK, HK, perm_keys(HK, *a), perm_keys(HK, *b))))


if mode == "joint4":
    XK = {"jo85": lambda: IK(part("jo_n7_85.prefs")), "ong81": lambda: IK(part("ong_n7_81.prefs")),
          "poster81": lambda: IK(poster(7)), "H7": lambda: PL(T.H7)}[base]()
    HK = PL(T.G(4))
    perms = [(rp, cp) for rp in itertools.permutations(range(4)) for cp in itertools.permutations(range(4))]
    t0 = time.time()
    best, arg, seen = 0, None, 0
    for a in perms:
        H1 = perm_keys(HK, *a)
        for b in perms:
            v = T.count(T.keys_to_instance(*T.compose_keys(XK, HK, H1, perm_keys(HK, *b))))
            seen += 1
            if v > best:
                best, arg = v, (a, b)
    inst = T.keys_to_instance(*T.compose_keys(XK, HK, perm_keys(HK, *arg[0]), perm_keys(HK, *arg[1])))
    print("%s x G(4): all %d pairs (H1, H2) of row x column permutations of G(4): largest count %d at H1 %s, H2 %s "
          "(enumeration recount %d; %.0f s)" % (base, seen, best, arg[0], arg[1], T.count_enum(inst), time.time() - t0))
elif mode == "ascent5":
    corner, secs, seed = sys.argv[4], float(sys.argv[5]), int(sys.argv[6])
    XK = {"cross6": lambda: PL(T.cross(6)), "DS3": lambda: PL(T.DtS(1, 3))}[base]()
    HK = {"H5": lambda: PL(T.H5), "poster5": lambda: IK(poster(5))}[corner]()
    rng = random.Random(seed)
    perms = [(rp, cp) for rp in itertools.permutations(range(5)) for cp in itertools.permutations(range(5))]
    t_end = time.time() + secs
    best, arg, starts, scans = 0, None, 0, 0
    while time.time() < t_end:
        a, b = rng.choice(perms), rng.choice(perms)
        cur = value(XK, HK, a, b)
        starts += 1
        improved = True
        while improved and time.time() < t_end:
            improved = False
            for which in (1, 0):
                top, targ = cur, None
                for p in perms:
                    v = value(XK, HK, a, p) if which else value(XK, HK, p, b)
                    if v > top:
                        top, targ = v, p
                scans += 1
                if targ is not None:
                    cur, improved = top, True
                    if which:
                        b = targ
                    else:
                        a = targ
                if time.time() >= t_end:
                    break
        if cur > best:
            best, arg = cur, (a, b)
            print("  start %d: local maximum %d at H1 %s, H2 %s" % (starts, cur, a, b))
            sys.stdout.flush()
    inst = T.keys_to_instance(*T.compose_keys(XK, HK, perm_keys(HK, *arg[0]), perm_keys(HK, *arg[1])))
    print("%s x %s: alternating scans of H1 and H2 from %d random starts (%d scans of 14400, seed %d, %.0f s cap): "
          "largest count %d at H1 %s, H2 %s (enumeration recount %d). A search, not a proof."
          % (base, corner, starts, scans, seed, secs, best, arg[0], arg[1], T.count_enum(inst)))
