"""Task B: rebuild Thurber's matrices and compare with his Table 3 (Appendix C).

  python -I validate_B.py [maxorder]
Writes the matrices to built/ and prints one line per value.
"""
import os
import sys
import time

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import tlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "built")
os.makedirs(OUT, exist_ok=True)
maxorder = int(sys.argv[1]) if len(sys.argv) > 1 else 23

# ---- figure checks (transcribed from the figure images of the paper)
FIG11 = [[5, 3, 1, 4, 10, 16, 17, 18, 19],
         [2, 1, 9, 11, 3, 12, 13, 14, 15],
         [1, 2, 8, 10, 9, 13, 12, 15, 14],
         [6, 8, 7, 1, 2, 14, 15, 12, 13],
         [7, 4, 3, 2, 1, 15, 14, 13, 12],
         [12, 13, 14, 15, 16, 1, 2, 3, 4],
         [13, 12, 15, 14, 17, 2, 1, 4, 3],
         [14, 15, 12, 13, 18, 3, 4, 1, 2],
         [15, 14, 13, 12, 19, 4, 3, 2, 1]]
FIG8_ROWS = {0: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 50, 52, 54, 53, 59],
             11: [12, 11, 10, 9, 16, 15, 14, 13, 4, 3, 2, 1, 8, 7, 6, 5, 17, 19, 21, 20, 26],
             16: [17, 19, 21, 20, 26, 28, 30, 32, 31, 37, 39, 41, 43, 42, 48, 50, 5, 3, 1, 4, 10],
             20: [19, 20, 23, 18, 17, 30, 31, 34, 29, 28, 41, 42, 45, 40, 39, 52, 7, 4, 3, 2, 1]}
FIG8_COL16 = [50, 39, 47, 46, 45, 41, 28, 36, 35, 34, 30, 17, 25, 24, 23, 19, 5, 2, 1, 6, 7]

H9 = T.compose_pl(T.H5, T.G(4), T.G(4))
print("Fig. 11 (H(5) x G(4)) rebuilt entry for entry: %s" % (H9 == FIG11))
H21 = T.compose_pl(T.G(16), T.H5, T.H5_H1)
ok8 = all(H21[r] == v for r, v in FIG8_ROWS.items()) and [H21[i][16] for i in range(21)] == FIG8_COL16
print("Fig. 8 (G(16) x H(5)): rows 1, 12, 17, 21 and column 17 rebuilt entry for entry: %s" % ok8)
print("6cross rule of section 7 equals the 6cross matrix printed in Appendix B: %s"
      % (T.cross(6) == T.SIXCROSS_APPENDIX))
print("H7_H1 main diagonal (Appendix B permutation (1,4,2,7,5,3,6), old line i to position p_i, applied to rows): %s"
      % [T.H7_H1[i][i] for i in range(7)])
print("  same permutation read as a new column order: G(8) x H(7) has %d" % T.count_pl(T.compose_pl(T.G(8), T.H7, T.H7_H1_COLREADING)))
print("H5_H1 main diagonal (columns 1 and 3 permuted): %s" % [T.H5_H1[i][i] for i in range(5)])
print("G(4) of the paper: %s" % (T.G(4) == [[1, 2, 3, 4], [2, 1, 4, 3], [3, 4, 1, 2], [4, 3, 2, 1]]))

# ---- parts of Appendix B
H = {1: (T.G(1), T.G(1)), 2: (T.G(2), T.G(2)), 3: (T.S(3), T.S3_H1), 4: (T.G(4), T.G(4)),
     5: (T.H5, T.H5_H1), 6: (T.cross(6), T.cross(6)), 7: (T.H7, T.H7_H1), 8: (T.G(8), T.G(8))}
H[9] = (H9, H9)
TENCROSS = T.cross(10)
H[10] = (TENCROSS, TENCROSS)
H11 = T.compose_pl(T.cross(6), T.H5, T.H5_H1)
H[11] = (H11, H11)

checks_eq = []


def comp(X, k):
    Hk, H1 = H[k]
    P = T.compose_pl(X, Hk, H1)
    # the order-theoretic version must give the same instance
    KX = T.pl_keys(X)
    inst2 = T.keys_to_instance(*T.compose_keys(KX, T.pl_keys(Hk), T.pl_keys(H1)))
    checks_eq.append(T.pl_instance(P) == inst2)
    return P


TABLE_H = {1: 1, 2: 2, 3: 3, 4: 10, 5: 16, 6: 48, 7: 71, 8: 268, 9: 330, 10: 1000, 11: 1231, 12: 4360,
           13: 5560, 14: 19724, 15: 25011, 16: 195472, 17: 200832, 18: 423104, 19: 637336, 20: 2404960,
           21: 3468448, 22: 11221136, 23: 15481956}
NAME = {1: "G(1)", 2: "G(2)", 3: "S(3)", 4: "G(4)", 5: "H(5)", 6: "6cross", 7: "H(7)", 8: "G(8)",
        9: "H(5) x G(4)", 10: "10cross", 11: "6cross x H(5)", 16: "G(16)"}
mats = {}
for n in range(1, maxorder + 1):
    if n in (1, 2, 4, 8, 16):
        mats[n] = T.G(n)
    elif n <= 11:
        mats[n] = H[n][0]
    else:
        base = 8 if n < 16 else 16
        mats[n] = comp(T.G(base), n - base)
        NAME[n] = "G(%d) x H(%d)" % (base, n - base)

results = []
for n in range(1, maxorder + 1):
    t0 = time.time()
    c = T.count_pl(mats[n])
    T.write_matrix(os.path.join(OUT, "H%d.txt" % n), mats[n],
                   "H(%d) = %s, pseudo-Latin ranking matrix rebuilt from Thurber (2002); %d stable matchings"
                   % (n, NAME[n], c))
    same = c == TABLE_H[n]
    results.append(same)
    print("h(%2d) %-16s Thurber %9d  mine %9d  %s  (%.1fs)" % (n, NAME[n], TABLE_H[n], c,
                                                              "reproduced" if same else "NOT REPRODUCED",
                                                              time.time() - t0))
    sys.stdout.flush()

print("10cross read as DS(5) (section 10 DS method): %d stable matchings" % T.count_pl(T.DtS(1, 5)))
print("6cross vs DS(3): counts %d and %d" % (T.count_pl(T.cross(6)), T.count_pl(T.DtS(1, 3))))

# ---- the other columns
other = []
D2S3 = T.DtS(2, 3)
other.append(("D^2 S(3)", D2S3, 6472))
other.append(("D^2 S(3) x G(1)", T.compose_pl(D2S3, T.G(1)), 6720))
H7pf2 = T.puff_pl(T.H7, 1)
other.append(("H7pf2", H7pf2, 20176))
other.append(("10cross x G(8)", T.compose_pl(TENCROSS, T.G(8)), 456300))
other.append(("10cross(DS(5)) x G(8)", T.compose_pl(T.DtS(1, 5), T.G(8)), 456300))
H5pf4 = T.puff_pl(T.H5, 2)
other.append(("H5pf4", H5pf4, 3419680))
other.append(("H5pf4 x G(1)", T.compose_pl(H5pf4, T.G(1)), 3506880))
other.append(("DS(3)pf4 (sec. 11 text: 'each cell in DS(3) replaced by G(4)')", T.puff_pl(T.DtS(1, 3), 2), 6472))
for name, P, want in other:
    if len(P) > maxorder:
        continue
    t0 = time.time()
    c = T.count_pl(P)
    T.write_matrix(os.path.join(OUT, name.split(" (")[0].replace(" ", "").replace("^", "").replace("(", "_")
                                .replace(")", "") + ".txt"), P,
                   "%s, rebuilt from Thurber (2002); %d stable matchings" % (name, c))
    print("%-62s Thurber %9d  mine %9d  %s  (%.1fs)" % (name, want, c, "reproduced" if c == want else
                                                         "NOT REPRODUCED", time.time() - t0))
    sys.stdout.flush()
# puffing equals the lexicographic product with G(2^t)
print("H7pf2 equals the lexicographic product H(7)[G(2)] as an instance: %s"
      % (T.pl_instance(H7pf2) == T.lexprod(T.pl_instance(T.H7), T.pl_instance(T.G(2)))))

# ---- I(n): DS(m)
TABLE_I = {2: 2, 4: 10, 6: 48, 8: 222, 10: 1000, 12: 4420, 14: 19264, 16: 83062}
for m in range(1, 9):
    if 2 * m > maxorder:
        break
    c = T.count_pl(T.DtS(1, m))
    print("I(%2d) DS(%d)  Thurber %7d  mine %7d  %s" % (2 * m, m, TABLE_I[2 * m], c,
                                                       "reproduced" if c == TABLE_I[2 * m] else "NOT REPRODUCED"))
# Theorem 9 / formulas of section 9 evaluated
print("Theorem 6 bound for 15 = 8 + 7 with h(7) = 71: %d" % (268 * 71 + 71 ** 2 * T.ghat(1)))
print("section 9 formula h(2^m + 7) = 71 g(2^m) + 5983 prod: m = 3 -> %d, m = 4 -> %d"
      % (71 * 268 + 5983, 71 * 195472 + 5983 * 268))
print("compose_keys reproduces compose_pl on all %d compositions above: %s" % (len(checks_eq), all(checks_eq)))
print("h values reproduced: %d of %d" % (sum(results), len(results)))
