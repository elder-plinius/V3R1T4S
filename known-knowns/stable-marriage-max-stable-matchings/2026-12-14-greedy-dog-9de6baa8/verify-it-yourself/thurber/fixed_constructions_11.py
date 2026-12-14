"""Every Thurber-type construction of order 11 with Thurber's parts and with today's parts, exact counts;
formula values of Theorem 2 and direct sums with today's values.

  python -I fixed_constructions_11.py POSTER_DIR [noperm]
POSTER_DIR holds poster_n5.prefs, poster_n7.prefs, poster_n9.prefs written by poster_instances.py.
For each composition X x H(k) it also reports the best count over all row permutations and over all column
permutations of H1 = H2 (Thurber's rule permutes rows or columns of H(k)); skipped with 'noperm'.
Written for the cell n = 11 on the pattern of fixed_constructions.py (cells 10 and 15); same library (tlib).
Counts by the rotation counter of tlib (T.count); the largest ones are recounted by enumeration at the end.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PDIR = sys.argv[1]
do_perm = not (len(sys.argv) > 2 and sys.argv[2] == "noperm")
OUT = os.path.join(HERE, "built11")
os.makedirs(OUT, exist_ok=True)


def part(name):
    return T.read_prefs(os.path.join(HERE, "parts", name))


def poster(n):
    return T.read_prefs(os.path.join(PDIR, "poster_n%d.prefs" % n))


PL = T.pl_keys
IK = T.instance_keys

G1, G2, G4, G8 = T.G(1), T.G(2), T.G(4), T.G(8)
S3, C6, C10 = T.S(3), T.cross(6), T.cross(10)
DS3, DS5 = T.DtS(1, 3), T.DtS(1, 5)
H9 = T.compose_pl(T.H5, G4)
H5pf2 = T.puff_pl(T.H5, 1)

rows = []          # (construction, parts, value, exact?, instance or None)


def report(name, parts, value, note="", exact=True, inst=None):
    rows.append((name, parts, value, exact, inst))
    print("%-34s | %-62s | %s %s" % (name, parts, value, note))
    sys.stdout.flush()


def perm_scan(XK, CK):
    CM, CW = CK
    k = len(CM)
    best = (0, None)
    for kind in ("rows", "cols"):
        for p in itertools.permutations(range(k)):
            if kind == "rows":
                H1 = ([CM[p[r]] for r in range(k)], [CW[p[r]] for r in range(k)])
            else:
                H1 = ([[row[p[c]] for c in range(k)] for row in CM], [[row[p[c]] for c in range(k)] for row in CW])
            v = T.count(T.keys_to_instance(*T.compose_keys(XK, CK, H1)))
            if v > best[0]:
                best = (v, (kind, p), T.keys_to_instance(*T.compose_keys(XK, CK, H1)))
    return best


def comp(name, parts, XK, CK, H1K, save=None, scan=True):
    inst = T.keys_to_instance(*T.compose_keys(XK, CK, H1K))
    assert inst[0] == 11, name
    v = T.count(inst)
    if save:
        T.write_prefs(os.path.join(OUT, save), inst, "%s; parts: %s; %d stable matchings" % (name, parts, v))
    note = ""
    if do_perm and scan and len(CK[0]) > 1:
        b, how, binst = perm_scan(XK, CK)
        note = "(best over all row / all column permutations of H1: %d, %s %s)" % (b, how[0], list(how[1]))
        rows.append((name + " [best H1 permutation]", parts, b, True, binst))
    report(name, parts, v, note, inst=inst)
    return v


def thm2(name, parts, A, B, save=None):
    inst = T.theorem2(A, B)
    assert inst[0] == 11, name
    v = T.count(inst)
    if save:
        T.write_prefs(os.path.join(OUT, save), inst, "%s; parts: %s; %d stable matchings" % (name, parts, v))
    report(name, parts, v, "(formula f(k)(f(n)+1) with these parts: %d)" % (T.count(B) * (T.count(A) + 1)), inst=inst)


def direct_sum(A, B):
    """A (+) B: everybody ranks the own block first (in the block's order), then the other block in index order."""
    a, am, aw = A
    b, bm, bw = B
    men = [am[i] + list(range(a, a + b)) for i in range(a)] + [[a + w for w in bm[i]] + list(range(a)) for i in range(b)]
    women = [aw[j] + list(range(a, a + b)) for j in range(a)] + [[a + m for m in bw[j]] + list(range(a)) for j in range(b)]
    return a + b, men, women


pc = T.pl_instance
P5, P7, P9 = poster(5), poster(7), poster(9)
jo, ong7, ong9 = part("jo_n7_85.prefs"), part("ong_n7_81.prefs"), part("ong_n9_365.prefs")
c1008 = part("candidate_n10_1008.prefs")
print("parts read: poster order 5: %d, order 7: %d, order 9: %d; Jo order 7: %d; Ong order 7: %d, order 9: %d; "
      "order-10 instance of draft pull request 1288: %d"
      % (T.count(P5), T.count(P7), T.count(P9), T.count(jo), T.count(ong7), T.count(ong9), T.count(c1008)))

print("== (a) Thurber's own parts")
comp("6cross x H(5)", "6cross (48), H(5) (16), H1 = cols 1,3 swapped: Table 3, h(11)", PL(C6), PL(T.H5), PL(T.H5_H1),
     "C6xH5.prefs")
comp("DS(3) x H(5)", "DS(3) (48), H(5) (16), H1 = cols 1,3 swapped", PL(DS3), PL(T.H5), PL(T.H5_H1), "DS3xH5.prefs")
comp("10cross x G(1)", "10cross (1000), G(1)", PL(C10), PL(G1), PL(G1), "C10xG1.prefs")
comp("DS(5) x G(1)", "DS(5) (1000), G(1)", PL(DS5), PL(G1), PL(G1), "DS5xG1.prefs")
comp("H(9) x G(2)", "H(5)xG(4) (330), G(2)", PL(H9), PL(G2), PL(G2), "H9xG2.prefs")
comp("G(8) x S(3)", "G(8) (268), S(3), H1 per App. B", PL(G8), PL(S3), PL(T.S3_H1), "G8xS3.prefs")
comp("H(7) x G(4)", "Thurber H(7) (71), G(4)", PL(T.H7), PL(G4), PL(G4), "H7xG4.prefs")
comp("H5pf2 x G(1)", "H(5) puffed by G(2) (920), G(1)", PL(H5pf2), PL(G1), PL(G1), "H5pf2xG1.prefs")
comp("(G(8) x G(2)) x G(1)", "G(8)xG(2) (656), G(1)", PL(T.compose_pl(G8, G2)), PL(G1), PL(G1))
comp("(6cross x G(4)) x G(1)", "6cross x G(4) (798), G(1)", PL(T.compose_pl(C6, G4)), PL(G1), PL(G1))
print("== Theorem 2 constructions (Fig. 6), Thurber's best part of each order")
tparts = {1: G1, 2: G2, 3: S3, 4: G4, 5: T.H5, 6: C6, 7: T.H7, 8: G8, 9: H9, 10: C10}
for k in range(1, 6):
    n = 11 - k
    thm2("Theorem 2, n=%d, k=%d" % (n, k), "Thurber parts %d and %d" % (T.count_pl(tparts[n]), T.count_pl(tparts[k])),
         pc(tparts[n]), pc(tparts[k]))
thm2("Theorem 2, n=10, k=1", "DS(5) (1000) and G(1)", pc(DS5), pc(G1))

print("== (b) today's parts")
comp("H(7) x G(4)", "Jo 85 (general), G(4)", IK(jo), PL(G4), PL(G4), "Jo85xG4.prefs")
comp("H(7) x G(4)", "Ong 81 (general), G(4)", IK(ong7), PL(G4), PL(G4), "Ong81xG4.prefs")
comp("H(7) x G(4)", "poster 81 (general), G(4)", IK(P7), PL(G4), PL(G4), "Poster81xG4.prefs")
comp("H(9) x G(2)", "Ong 365 (general), G(2)", IK(ong9), PL(G2), PL(G2), "Ong365xG2.prefs")
comp("H(9) x G(2)", "poster 388 (general), G(2)", IK(P9), PL(G2), PL(G2), "Poster388xG2.prefs")
comp("6cross x H(5)", "6cross, poster order-5 instance (16, general), H1 = that instance", PL(C6), IK(P5), IK(P5),
     "C6xPoster5.prefs")
comp("DS(3) x H(5)", "DS(3), poster order-5 instance (16, general), H1 = that instance", PL(DS3), IK(P5), IK(P5))
comp("H(10) x G(1)", "order-10 instance of draft PR 1288 (1008, general; unmerged), G(1)", IK(c1008), PL(G1), PL(G1),
     "Cand1008xG1.prefs")
print("== Theorem 2 constructions with today's instances")
for nm, A, B in (("n=10, k=1", c1008, pc(G1)), ("n=9, k=2", P9, pc(G2)), ("n=9, k=2", ong9, pc(G2)),
                 ("n=8, k=3", pc(G8), pc(S3)), ("n=7, k=4", jo, pc(G4)), ("n=7, k=4", ong7, pc(G4)),
                 ("n=7, k=4", P7, pc(G4)), ("n=6, k=5", pc(C6), P5), ("n=6, k=5", pc(DS3), pc(T.H5))):
    thm2("Theorem 2, " + nm, "today's parts %d and %d" % (T.count(A), T.count(B)), A, B)
print("== direct sums (exact counts of the instances; equal to the products)")
for nm, A, B in (("10cross (+) G(1)", pc(C10), pc(G1)), ("PR 1288 instance (+) G(1)", c1008, pc(G1)),
                 ("poster 388 (+) G(2)", P9, pc(G2)), ("G(8) (+) S(3)", pc(G8), pc(S3)), ("Jo 85 (+) G(4)", jo, pc(G4)),
                 ("6cross (+) H(5)", pc(C6), pc(T.H5))):
    inst = direct_sum(A, B)
    report("direct sum " + nm, "%d * %d" % (T.count(A), T.count(B)), T.count(inst), inst=inst)

print("== formula values with today's best published values (not counts of instances)")
best = {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 85, 8: 268, 9: 388, 10: 1000}
for k in range(1, 6):
    n = 11 - k
    report("Theorem 2 formula n=%d, k=%d" % (n, k), "f(k)(f(n)+1) = %d*(%d+1)" % (best[k], best[n]),
           best[k] * (best[n] + 1), exact=False)
report("Theorem 2 formula n=10, k=1", "with the unmerged 1008: 1*(1008+1)", 1009, exact=False)
report("Hwang direct sums", "max over splits of f(a)f(b), published values", max(best[a] * best[11 - a] for a in range(1, 6)),
       exact=False)
report("Hwang direct sums", "same with the unmerged 1008 for order 10", 1008, exact=False)

exact = [r for r in rows if r[3]]
top = max(r[2] for r in exact)
print("largest exact count among the constructions above: %d" % top)
print("enumeration recount of the five largest:")
for name, parts, v, _, inst in sorted(exact, key=lambda r: -r[2])[:5]:
    print("  %-40s rotation counter %d, enumeration %d" % (name, v, T.count_enum(inst)))
