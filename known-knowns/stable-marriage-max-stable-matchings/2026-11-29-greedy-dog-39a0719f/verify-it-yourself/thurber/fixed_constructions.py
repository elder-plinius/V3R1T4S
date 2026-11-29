"""Tasks C and D (fixed parts): every Thurber-type construction of order 15 or 10 with Thurber's parts and
with today's parts, exact counts; formula values of Theorem 2 / Theorem 6 / section 10 with today's values.

  python -I fixed_constructions.py 15|10 [noperm]
For each composition X x H(k) it also reports the best count over all row permutations and over all column
permutations of H1 = H2 (Thurber's rule permutes rows or columns of H(k)); skipped with 'noperm'.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
order = int(sys.argv[1])
do_perm = not (len(sys.argv) > 2 and sys.argv[2] == "noperm")
OUT = os.path.join(HERE, "built%d" % order)
os.makedirs(OUT, exist_ok=True)


def part(name):
    return T.read_prefs(os.path.join(HERE, "parts", name))


PL = lambda P: T.pl_keys(P)                        # noqa: E731
IK = lambda inst: T.instance_keys(inst)            # noqa: E731
K2 = (2, [[0, 1], [1, 0]], [[1, 0], [0, 1]])

# Thurber's parts (pseudo-Latin matrices) with their H1
G1, G2, G4, G8 = T.G(1), T.G(2), T.G(4), T.G(8)
S3, C6, C10 = T.S(3), T.cross(6), T.cross(10)
H9 = T.compose_pl(T.H5, G4)
H11 = T.compose_pl(C6, T.H5, T.H5_H1)
H12 = T.compose_pl(G8, G4)
H13 = T.compose_pl(G8, T.H5, T.H5_H1)
H14 = T.compose_pl(G8, C6)
D2S3 = T.DtS(2, 3)
D2S3G1 = T.compose_pl(D2S3, G1)
H7pf2 = T.puff_pl(T.H7, 1)
CORNER = {1: (G1, G1), 2: (G2, G2), 3: (S3, T.S3_H1), 4: (G4, G4), 5: (T.H5, T.H5_H1), 6: (C6, C6),
          7: (T.H7, T.H7_H1)}

rows = []          # (construction, parts, count or formula, note)


def report(name, parts, value, note=""):
    rows.append((name, parts, value, note))
    print("%-34s | %-58s | %s %s" % (name, parts, value, note))
    sys.stdout.flush()


def perm_scan(XK, CK):
    """best count over all row permutations and over all column permutations of H1 = H2 (from the corner)."""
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
                best = (v, (kind, p))
    return best


def comp(name, parts, XK, CK, H1K, save=None, scan=True):
    inst = T.keys_to_instance(*T.compose_keys(XK, CK, H1K))
    v = T.count(inst)
    if save:
        T.write_prefs(os.path.join(OUT, save), inst, "%s; parts: %s; %d stable matchings" % (name, parts, v))
    note = ""
    if do_perm and scan and len(CK[0]) > 1:
        b, how = perm_scan(XK, CK)
        note = "(best over all row / all column permutations of H1: %d, %s %s)" % (b, how[0], list(how[1]))
    report(name, parts, v, note)
    return v


def thm2(name, parts, A, B, save=None):
    inst = T.theorem2(A, B)
    v = T.count(inst)
    if save:
        T.write_prefs(os.path.join(OUT, save), inst, "%s; parts: %s; %d stable matchings" % (name, parts, v))
    report(name, parts, v, "(formula f(k)(f(n)+1) with these parts: %d)" % (T.count(B) * (T.count(A) + 1)))


def pc(P):
    return T.pl_instance(P)


if order == 15:
    print("== (a) Thurber's own parts")
    comp("G(8) x H(7)", "G(8), Thurber H(7) (71), H1 per App. B", PL(G8), PL(T.H7), PL(T.H7_H1), "G8xH7_thurber.prefs")
    comp("10cross x H(5)", "10cross (1000), H(5) (16), H1 = cols 1,3 swapped", PL(C10), PL(T.H5), PL(T.H5_H1),
         "10crossxH5.prefs")
    comp("D^2S(3) x H(3)", "D^2S(3) (6472), S(3), H1 per App. B", PL(D2S3), PL(S3), PL(T.S3_H1), "D2S3xS3.prefs")
    comp("H7pf2 x G(1)", "H7pf2 (20176), G(1)", PL(H7pf2), PL(G1), PL(G1), "H7pf2xG1.prefs")
    comp("H(9) x H(6)", "H(5)xG(4) (330), 6cross (48)", PL(H9), PL(C6), PL(C6), "H9xH6.prefs")
    comp("H(11) x H(4)", "6cross x H(5) (1231), G(4)", PL(H11), PL(G4), PL(G4), "H11xG4.prefs")
    comp("H(12) x H(3)", "G(8)xG(4) (4360), S(3)", PL(H12), PL(S3), PL(T.S3_H1), "H12xS3.prefs")
    comp("H(13) x H(2)", "G(8)xH(5) (5560), G(2)", PL(H13), PL(G2), PL(G2), "H13xG2.prefs")
    comp("D^2S(3)xG(1) x H(2)", "D^2S(3)xG(1) (6720), G(2)", PL(D2S3G1), PL(G2), PL(G2), "D2S3G1xG2.prefs")
    comp("H(14) x G(1)", "G(8)xH(6) (19724), G(1)", PL(H14), PL(G1), PL(G1), "H14xG1.prefs")
    print("== Theorem 2 constructions (Fig. 6), Thurber's best part of each order")
    tparts = {1: G1, 2: G2, 3: S3, 4: G4, 5: T.H5, 6: C6, 7: T.H7, 8: G8, 9: H9, 10: C10, 11: H11, 12: D2S3,
              13: D2S3G1, 14: H7pf2}
    for k in range(1, 8):
        n = 15 - k
        thm2("Theorem 2, n=%d, k=%d" % (n, k), "Thurber parts %d and %d" % (T.count_pl(tparts[n]),
                                                                          T.count_pl(tparts[k])),
             pc(tparts[n]), pc(tparts[k]))
    print("== (b) today's parts")
    jo, ong7 = part("jo_n7_85.prefs"), part("ong_n7_81.prefs")
    comp("G(8) x H(7)", "G(8), Jo 85 (general instance), H1 = H(7)", PL(G8), IK(jo), IK(jo), "G8xJo85.prefs")
    comp("G(8) x H(7)", "G(8), Ong 81 (general instance), H1 = H(7)", PL(G8), IK(ong7), IK(ong7), "G8xOng81.prefs")
    comp("H(9) x H(6)", "Ong 365 (general), 6cross", IK(part("ong_n9_365.prefs")), PL(C6), PL(C6), "Ong365xC6.prefs")
    comp("H(11) x H(4)", "Ong 1690 (general), G(4)", IK(part("ong_n11_1690.prefs")), PL(G4), PL(G4),
         "Ong1690xG4.prefs")
    comp("H(13) x H(2)", "merged 9836 (general), G(2)", IK(part("merged_n13_9836.prefs")), PL(G2), PL(G2),
         "M9836xG2.prefs")
    comp("H(13) x H(2)", "Ong 7123 (general), G(2)", IK(part("ong_n13_7123.prefs")), PL(G2), PL(G2),
         "Ong7123xG2.prefs")
    comp("H(14) x G(1)", "Jo[K2] 24992 (general), G(1)", IK(part("jo7_x_K2_n14.prefs")), PL(G1), PL(G1),
         "JoK2xG1.prefs")
    comp("H7pf2-type x G(1)", "Jo[G(2)] (= Jo pf 2, general), G(1)", IK(T.lexprod(jo, pc(G2))), PL(G1), PL(G1))
    print("== Theorem 2 constructions with today's instances that are available")
    today = {1: pc(G1), 2: pc(G2), 3: pc(S3), 4: pc(G4), 5: pc(T.H5), 6: pc(C6), 7: jo, 8: pc(G8),
             9: part("ong_n9_365.prefs"), 10: pc(C10), 11: part("ong_n11_1690.prefs"), 12: pc(D2S3),
             13: part("merged_n13_9836.prefs"), 14: part("jo7_x_K2_n14.prefs")}
    for k in range(1, 8):
        n = 15 - k
        thm2("Theorem 2, n=%d, k=%d" % (n, k), "today's available parts %d and %d" % (T.count(today[n]),
                                                                                    T.count(today[k])),
             today[n], today[k], "thm2_n%d_k%d.prefs" % (n, k))
    print("== formula values with today's best published values")
    best = {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 85, 8: 268, 9: 388, 10: 1000, 11: 1790, 12: 6472,
            13: 9836, 14: 24992}
    for k in range(1, 8):
        n = 15 - k
        report("Theorem 2 formula n=%d, k=%d" % (n, k), "f(k)(f(n)+1) = %d*(%d+1)" % (best[k], best[n]),
               best[k] * (best[n] + 1))
    report("Theorem 6 formula 15 = 8 + 7", "g(8)h(7) + h(7)^2 ghat(1), h(7) = 85", 268 * 85 + 85 ** 2 * T.ghat(1))
    report("Theorem 6 formula 15 = 8 + 7", "same, h(7) = 71", 268 * 71 + 71 ** 2 * T.ghat(1))
    report("section 9 formula h(8+7)", "71 g(8) + 5983 (Thurber's excess, H(7) = 71)", 71 * 268 + 5983)
    report("section 10 bound D^2S(3) x H(3)", "x h(k) + h(k) = 6472*3 + 3", 6472 * 3 + 3)
    report("Hwang direct sums", "max over splits of f(a)f(b)", max(best[a] * best[15 - a] for a in range(1, 8)))
else:
    print("== (a) Thurber's own parts")
    report("10cross", "cross pattern (section 7 rule) of order 10", T.count_pl(C10))
    report("DS(5)", "DS method, m = 5", T.count_pl(T.DtS(1, 5)))
    comp("G(8) x G(2)", "G(8), G(2)", PL(G8), PL(G2), PL(G2), "G8xG2.prefs")
    comp("6cross x G(4)", "6cross (48), G(4)", PL(C6), PL(G4), PL(G4), "C6xG4.prefs")
    comp("DS(3) x G(4)", "DS(3) (48), G(4)", PL(T.DtS(1, 3)), PL(G4), PL(G4))
    comp("H(7) x S(3)", "Thurber H(7) (71), S(3), H1 per App. B", PL(T.H7), PL(S3), PL(T.S3_H1), "H7xS3.prefs")
    comp("H(9) x G(1)", "H(5)xG(4) (330), G(1)", PL(H9), PL(G1), PL(G1), "H9xG1.prefs")
    comp("G(8) x G(1) x G(1)", "(G(8)xG(1)) x G(1)", PL(T.compose_pl(G8, G1)), PL(G1), PL(G1))
    report("H5pf2", "H(5) (16) puffed by G(2)", T.count_pl(T.puff_pl(T.H5, 1)))
    report("H(5) x H(5) (k = N, outside the rule k < N)", "H(5), H(5), H1 cols 1,3", T.count_pl(
        T.compose_pl(T.H5, T.H5, T.H5_H1)))
    print("== Theorem 2 constructions (Fig. 6), Thurber's parts")
    tparts = {1: G1, 2: G2, 3: S3, 4: G4, 5: T.H5, 6: C6, 7: T.H7, 8: G8, 9: H9}
    for k in range(1, 6):
        n = 10 - k
        thm2("Theorem 2, n=%d, k=%d" % (n, k), "Thurber parts %d and %d" % (T.count_pl(tparts[n]),
                                                                          T.count_pl(tparts[k])),
             pc(tparts[n]), pc(tparts[k]))
    print("== (b) today's parts")
    jo, ong7 = part("jo_n7_85.prefs"), part("ong_n7_81.prefs")
    comp("H(7) x S(3)", "Jo 85 (general), S(3)", IK(jo), PL(S3), PL(T.S3_H1), "Jo85xS3.prefs")
    comp("H(7) x S(3)", "Ong 81 (general), S(3)", IK(ong7), PL(S3), PL(T.S3_H1), "Ong81xS3.prefs")
    comp("H(9) x G(1)", "Ong 365 (general), G(1)", IK(part("ong_n9_365.prefs")), PL(G1), PL(G1), "Ong365xG1.prefs")
    report("Jo pf 2", "Jo 85 [G(2)] (general instance; order 14, listed for reference only)",
           T.count(T.lexprod(jo, pc(G2))))
    print("== Theorem 2 constructions with today's available instances")
    today = {1: pc(G1), 2: pc(G2), 3: pc(S3), 4: pc(G4), 5: pc(T.H5), 6: pc(C6), 7: jo, 8: pc(G8),
             9: part("ong_n9_365.prefs")}
    for k in range(1, 6):
        n = 10 - k
        thm2("Theorem 2, n=%d, k=%d" % (n, k), "today's available parts %d and %d" % (T.count(today[n]),
                                                                                    T.count(today[k])),
             today[n], today[k], "thm2_n%d_k%d.prefs" % (n, k))
    print("== formula values with today's best published values")
    best = {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 85, 8: 268, 9: 388}
    for k in range(1, 6):
        n = 10 - k
        report("Theorem 2 formula n=%d, k=%d" % (n, k), "f(k)(f(n)+1) = %d*(%d+1)" % (best[k], best[n]),
               best[k] * (best[n] + 1))
    report("Theorem 9 (10 = 8 + 2)", "g(8)g(2) + (g(4) - g(2)^2) ghat(6)", 268 * 2 + (10 - 4) * T.ghat(6))
    report("section 11 bound H5pf2", "h(5) g(2)^5", 16 * 2 ** 5)
    report("Hwang direct sums", "max over splits of f(a)f(b)", max(best[a] * best[10 - a] for a in range(1, 6)))
    report("D S(3)pf2 check (order 12, conjecture of section 11)", "DS(3) puffed by G(2)",
           T.count_pl(T.puff_pl(T.DtS(1, 3), 1)))
print("largest exact count among the constructions above: %d"
      % max(r[2] for r in rows if not r[0].startswith(("Theorem 2 formula", "Theorem 6", "section", "Hwang",
                                                         "Theorem 9", "D S(3)pf2", "Jo pf 2"))))
