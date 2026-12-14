"""The instances of Zenodo record 24671970 (T. Atashbar: order 9 with 420, order 10 with 1008, order 11 with 1854)
as parts of compositions of order 11 and as objects of trivial edits (PREREG T4 (e), (f), (g)).

  python -I zenodo_11.py compose      compositions with the order-9 and order-10 instances
  python -I zenodo_11.py lists        edits of the lists of the 1854 instance: every single transposition
                                      inside one list, and every second one after each equal-valued first one
  python -I zenodo_11.py word WORD_1854 [WORD_OBJECT]
                                      edits of the published word of the 1854 instance: every replacement of
                                      one exchange, every deletion, every insertion, every swap of two adjacent
                                      events; rebuilt by the rule printed in the Zenodo package

Reads parts/atashbar_n9_420.prefs, parts/atashbar_n10_1008.prefs, parts/atashbar_n11_1854.prefs (converted from the
Zenodo files by convert_zenodo.py) and parts/candidate_n10_1008.prefs, parts/candidate_n11_1883.prefs.
Counts by the rotation counter of tlib (T.count); each reported maximum is recounted by enumeration.
"""
import itertools
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
mode = sys.argv[1]
PL, IK = T.pl_keys, T.instance_keys
pc = T.pl_instance


def part(name):
    return T.read_prefs(os.path.join(HERE, "parts", name))


def perm_keys(K, rp, cp):
    M, W = K
    k = len(rp)
    return ([[M[rp[r]][cp[c]] for c in range(k)] for r in range(k)],
            [[W[rp[r]][cp[c]] for c in range(k)] for r in range(k)])


def direct_sum(A, B):
    a, am, aw = A
    b, bm, bw = B
    men = [am[i] + list(range(a, a + b)) for i in range(a)] + [[a + w for w in bm[i]] + list(range(a)) for i in range(b)]
    women = [aw[j] + list(range(a, a + b)) for j in range(a)] + [[a + m for m in bw[j]] + list(range(a)) for j in range(b)]
    return a + b, men, women


def neighbours(inst):
    n, men, women = inst
    for side in (0, 1):
        lists = men if side == 0 else women
        for i in range(n):
            for a in range(n):
                for b in range(a + 1, n):
                    new = [list(r) for r in lists]
                    new[i][a], new[i][b] = new[i][b], new[i][a]
                    yield (side, i, a, b), ((n, new, women) if side == 0 else (n, men, new))


def build(n, word):
    """The rule printed in tools/rebuild_from_word.py of the Zenodo package: man i holds woman i; an event
    (a, b, ...) passes the women cyclically (a receives the woman held by b, ...); an event is carried out only
    if no man receives a woman he has held before; every man ranks the women in the order in which he held
    them, every woman the men who held her in reverse order; agents never met come last, by number.
    Returns (instance, number of events carried out)."""
    p = list(range(n))
    mh = [[i] for i in range(n)]
    wh = [[i] for i in range(n)]
    done = 0
    for ev in word:
        r = len(ev)
        new = [p[ev[(t + 1) % r]] for t in range(r)]
        if len(set(ev)) != r or any(new[t] in mh[ev[t]] for t in range(r)):
            continue
        for t in range(r):
            p[ev[t]] = new[t]
            mh[ev[t]].append(new[t])
            wh[new[t]].append(ev[t])
        done += 1
    men = [h + [w for w in range(n) if w not in h] for h in mh]
    women = [h[::-1] + [m for m in range(n) if m not in h] for h in wh]
    return (n, men, women), done


def read_word(path):
    line = [ln for ln in open(path, encoding="utf-8") if "(" in ln][-1]
    return [tuple(int(x) for x in g.split(",")) for g in re.findall(r"\(([\d,]+)\)", line)]


if mode == "compose":
    A9, A10, A11 = part("atashbar_n9_420.prefs"), part("atashbar_n10_1008.prefs"), part("atashbar_n11_1854.prefs")
    c10 = part("candidate_n10_1008.prefs")
    print("parts read (rotation counter / enumeration): order 9: %d / %d; order 10: %d / %d; order 11: %d / %d"
          % (T.count(A9), T.count_enum(A9), T.count(A10), T.count_enum(A10), T.count(A11), T.count_enum(A11)))
    print("the published order-10 instance and the order-10 instance of pull request 1288 have the same lists: %s"
          % (A10 == c10))
    G1, G2 = T.G(1), T.G(2)
    HK = PL(G2)
    perms = [(rp, cp) for rp in itertools.permutations(range(2)) for cp in itertools.permutations(range(2))]
    best, arg, seen, binst = 0, None, 0, None
    for a in perms:
        for b in perms:
            inst = T.keys_to_instance(*T.compose_keys(IK(A9), HK, perm_keys(HK, *a), perm_keys(HK, *b)))
            v = T.count(inst)
            seen += 1
            if v > best:
                best, arg, binst = v, (a, b), inst
    plain = T.count(T.keys_to_instance(*T.compose_keys(IK(A9), HK, HK)))
    print("H(9) x G(2), Zenodo 420 instance: %d as the paper reads (H1 = H2 = G(2)); all %d pairs (H1, H2) of row x column "
          "permutations of G(2): largest %d (enumeration recount %d)" % (plain, seen, best, T.count_enum(binst)))
    v = T.theorem2(A9, pc(G2))
    print("Theorem 2, n=9, k=2, Zenodo 420 instance and G(2): %d (formula f(k)(f(n)+1): %d; enumeration recount %d)"
          % (T.count(v), 2 * 421, T.count_enum(v)))
    for nm, X in (("Zenodo 1008 instance", A10), ("1008 instance of pull request 1288", c10)):
        v = T.keys_to_instance(*T.compose_keys(IK(X), PL(G1), PL(G1)))
        w = T.theorem2(X, pc(G1))
        print("H(10) x G(1), %s: %d; Theorem 2 layout: %d (formula 1009; enumeration recounts %d, %d)"
              % (nm, T.count(v), T.count(w), T.count_enum(v), T.count_enum(w)))
    print("direct sums: Zenodo 420 (+) G(2): %d; Zenodo 1008 (+) G(1): %d"
          % (T.count(direct_sum(A9, pc(G2))), T.count(direct_sum(A10, pc(G1)))))
    print("formula values with the values published today: Theorem 2 with 9 + 2: 2*(420+1) = 842; with 10 + 1: 1*(1008+1) = 1009; "
          "direct sums at most 1008")
elif mode == "lists":
    A11 = part("atashbar_n11_1854.prefs")
    base = T.count(A11)
    t0 = time.time()
    best, seen, binst, neutral = 0, 0, None, []
    for key, nb in neighbours(A11):
        v = T.count(nb)
        seen += 1
        if v > best:
            best, binst = v, nb
        if v == base:
            neutral.append((key, nb))
    print("the 1854 instance (%d): %d single transpositions inside one list; largest count %d (enumeration recount %d); "
          "%d keep %d, 0 exceed it: %s" % (base, seen, best, T.count_enum(binst), len(neutral), base, best <= base))
    sys.stdout.flush()
    best2, seen2, b2 = 0, 0, None
    for key, nb in neutral:
        for key2, nb2 in neighbours(nb):
            v = T.count(nb2)
            seen2 += 1
            if v > best2:
                best2, b2 = v, nb2
    print("two moves (each of the %d equal-valued transpositions, then every single transposition): %d edits; largest "
          "count %d (enumeration recount %d) (%.0f s)" % (len(neutral), seen2, best2, T.count_enum(b2), time.time() - t0))
    print("largest value reached by an edit of the lists of the 1854 instance: %d" % max(best, best2))
elif mode == "word":
    A11 = part("atashbar_n11_1854.prefs")
    word = read_word(sys.argv[2])
    n = 11
    inst, done = build(n, word)
    print("published word: %d events, %d carried out; rebuilt lists equal to the published lists: %s; count %d"
          % (len(word), done, inst == A11, T.count(inst)))
    assert inst == A11
    if len(sys.argv) > 3:
        cand = part("candidate_n11_1883.prefs")
        w2 = read_word(sys.argv[3])
        i2, d2 = build(n, w2)
        print("self-test of the builder on the word of the object: %d events, %d carried out; rebuilt lists equal to "
              "object.prefs: %s; count %d" % (len(w2), d2, i2 == cand, T.count(i2)))
        assert i2 == cand
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    results = {}
    t0 = time.time()

    def scan(name, words):
        best, binst, seen, hist = 0, None, 0, {}
        for w in words:
            inst, _ = build(n, w)
            v = T.count(inst)
            seen += 1
            hist[v] = hist.get(v, 0) + 1
            if v > best:
                best, binst = v, inst
        top = ", ".join("%d (x%d)" % (v, hist[v]) for v in sorted(hist, reverse=True)[:5])
        print("%-46s %6d words; largest count %d (enumeration recount %d); five largest values: %s"
              % (name + ":", seen, best, T.count_enum(binst), top))
        sys.stdout.flush()
        results[name] = best

    scan("replace one exchange by another pair",
         (word[:i] + [p] + word[i + 1:] for i in range(len(word)) for p in pairs if set(p) != set(word[i])))
    scan("delete one exchange", (word[:i] + word[i + 1:] for i in range(len(word))))
    scan("insert one exchange at any position",
         (word[:i] + [p] + word[i:] for i in range(len(word) + 1) for p in pairs))
    scan("swap two adjacent events",
         (word[:i] + [word[i + 1], word[i]] + word[i + 2:] for i in range(len(word) - 1)))
    print("largest value reached by a single-event edit of the published word: %d (%.0f s)"
          % (max(results.values()), time.time() - t0))
