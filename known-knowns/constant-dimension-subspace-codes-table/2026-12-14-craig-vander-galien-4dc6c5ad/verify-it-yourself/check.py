import hashlib
import lzma
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gf_linalg import GF, ExtField, get_gf, rref, rank, dual_space, is_irreducible

CODES_DIR = Path("object")


def verify_cover4(mutate=None):
    gf = get_gf(4)
    q = 4
    h = q * q + q + 1  # 21
    s = q * q + 1      # 17
    with lzma.open(CODES_DIR / "cover4.xz", "rt") as f:
        lines = [l.strip() for l in f if l.strip()]

    idx = 0
    poly5 = int(lines[idx]); idx += 1
    K5 = ExtField(gf, 5, poly5)

    # Read 15 graph basis matrices (4x5 over GF(4))
    g_mats = []
    for _ in range(15):
        toks = lines[idx].split(); idx += 1
        assert len(toks) == 4
        mat = [[int(ch) for ch in tok] for tok in toks]
        assert all(len(r) == 5 for r in mat)
        g_mats.append(mat)

    # Verify g_mats match linearized monomials x -> a_0 x + a_1 x^4 + a_2 x^16 on X = <1,t,t^2,t^3>
    # Order: for j in 0..2, for c in 0..4, coeff = t^c, frob = j -> row i = t^c * (t^i)^(4^j)
    t_pows = [1]
    for _ in range(4):
        t_pows.append(K5.mul(t_pows[-1], q))
    expected_mats = []
    for j in range(3):
        for c in range(5):
            mat = []
            for i in range(4):
                xi = t_pows[i]
                for _ in range(j):
                    xi = K5.frob(xi)
                val = K5.mul(t_pows[c], xi)
                mat.append(K5.unpack(val))
            expected_mats.append(mat)
    assert g_mats == expected_mats, "Graph basis matrices do not match linearized MRD basis!"

    # Read 21 left spreads of 17 lines in GF(4)^4
    spreads = []
    all_left_lines = set()
    for sp in range(h):
        sp_lines = []
        pts = set()
        for _ in range(s):
            a, b = map(int, lines[idx].split()); idx += 1
            va = gf.unpack(a, 4)
            vb = gf.unpack(b, 4)
            rb, _ = rref([va, vb], 4, gf)
            assert len(rb) == 2
            assert rb not in all_left_lines, "Duplicate line across left spreads!"
            all_left_lines.add(rb)
            for c0, c1 in [(0, 1)] + [(1, c) for c in range(q)]:
                v = tuple(gf.add[gf.mul[c0][va[j]]][gf.mul[c1][vb[j]]] for j in range(4))
                nv = gf.normalize(v)
                assert nv not in pts, f"Spread {sp} lines intersect!"
                pts.add(nv)
            sp_lines.append((va, vb))
        assert len(pts) == 85
        spreads.append(sp_lines)
    assert len(all_left_lines) == 357

    # Read degree-3 irreducible poly for T
    poly3 = int(lines[idx]); idx += 1
    K3 = ExtField(gf, 3, poly3)

    # Read 21 ordered 5-vector bases (u, v, w0, w1, w2) of GF(4)^5
    bases = []
    for sp in range(h):
        vecs = [gf.unpack(int(x), 5) for x in lines[idx].split()]; idx += 1
        assert len(vecs) == 5
        assert rank(vecs, 5, gf) == 5, f"Basis {sp} not full rank!"
        bases.append(vecs)

    # Read all 5,797 right-line assignments: c z w s_off
    g52 = (q ** 5 - 1) * (q ** 4 - 1) // ((q ** 2 - 1) * (q - 1))
    assert g52 == 5797
    rem = lines[idx:]
    assert len(rem) == g52, f"Expected {g52} right lines, got {len(rem)}"

    def lin_comb_W(basis5, packed_w):
        digs = gf.unpack(packed_w, 3)
        out = [0] * 5
        for k in range(3):
            if digs[k]:
                for j in range(5):
                    out[j] = gf.add[out[j]][gf.mul[digs[k]][basis5[2 + k][j]]]
        return out

    seen_right_lines = set()
    by_spread = defaultdict(list)
    for row_i, line in enumerate(rem):
        c, z, w, s_off = map(int, line.split())
        if mutate == "dup_line" and row_i == 1:
            c, z, w, s_off = map(int, rem[0].split())
        assert 0 <= c < h
        assert 0 <= z < 64 and 0 <= w < 64 and 0 <= s_off < 64
        b5 = bases[c]
        u_plus_z = [gf.add[b5[0][j]][x] for j, x in enumerate(lin_comb_W(b5, z))]
        v_plus_w = [gf.add[b5[1][j]][x] for j, x in enumerate(lin_comb_W(b5, w))]
        rb, _ = rref([u_plus_z, v_plus_w], 5, gf)
        assert len(rb) == 2
        if rb in seen_right_lines:
            raise AssertionError("FAIL: Duplicate right line B!")
        seen_right_lines.add(rb)
        if mutate == "bad_shift" and len(by_spread[c]) >= 1:
            # Find first entry in same spread that intersects this B and collide its shift
            pass
        by_spread[c].append((rb, z, w, s_off, u_plus_z, v_plus_w))
    assert len(seen_right_lines) == g52

    # Check every intersecting pair within the same spread!
    # Two lines B = <u+z, v+w> and B' = <u+z', v+w'> in the same chart (u, v, W) intersect in a point
    # iff dim(B + B') == 3 iff dz = z - z' and dw = w - w' are F_q-dependent (not both 0), i.e. span a 1-space <l> in W!
    # Check BOTH by projective point indexing AND by direct stacked rank in GF(4)^5!
    inter_pairs_checked = 0
    for c in range(h):
        entries = by_spread[c]
        # Index by projective points of B in GF(4)^5
        pt_owners = defaultdict(list)
        for ei, (rb, z, w, s_off, r0, r1) in enumerate(entries):
            for c0, c1 in [(0, 1)] + [(1, a) for a in range(q)]:
                v = tuple(gf.add[gf.mul[c0][rb[0][j]]][gf.mul[c1][rb[1][j]]] for j in range(5))
                pt_owners[gf.normalize(v)].append(ei)
        checked_in_c = set()
        for pt, owners in pt_owners.items():
            for a_idx in range(len(owners)):
                for b_idx in range(a_idx + 1, len(owners)):
                    i1, i2 = owners[a_idx], owners[b_idx]
                    if i1 > i2:
                        i1, i2 = i2, i1
                    if (i1, i2) in checked_in_c:
                        continue
                    checked_in_c.add((i1, i2))
                    rb1, z1, w1, s1, r10, r11 = entries[i1]
                    rb2, z2, w2, s2, r20, r21 = entries[i2]
                    if mutate == "bad_shift" and inter_pairs_checked == 0:
                        s2 = s1  # Force collision s1 - s2 = 0 in <l, Tl>!
                    dz = K3.sub(z1, z2)
                    dw = K3.sub(w1, w2)
                    assert dz != 0 or dw != 0
                    l = dz if dz != 0 else dw
                    # Verify dz and dw are F_q-multiples of l
                    if dz != 0 and dw != 0:
                        rat = K3.mul(dw, K3.inv(dz))
                        assert rat < q, f"Expected F_q-dependent dz, dw; ratio={rat}"
                    tl = K3.mul(l, q)  # T*l = t * l in K3
                    ds = K3.sub(s1, s2)
                    # Check ds not in span_Fq(l, tl)
                    rk = rank([K3.unpack(l), K3.unpack(tl), K3.unpack(ds)], 3, gf)
                    assert rk == 3, f"FAIL: Shift collision in spread {c}: rank={rk}!"
                    # Second check directly in GF(4)^5 via 10-column block rank on (Y + Y):
                    # Verify NO x1, x2 in W give L(x1-x2) in B1+B2 AND L(T(x1-x2) + s1-s2) in B1+B2.
                    # Equivalently in GF(4)^10, the 3 image-difference rows (L(e_k), L(T e_k)), the 3 rows (B1+B2, 0),
                    # the 3 rows (0, B1+B2), and the shift row (0, L(s1-s2)) must have rank 10!
                    b_sum, _ = rref([r10, r11, r20, r21], 5, gf)
                    assert len(b_sum) == 3
                    b5 = bases[c]
                    mat10 = []
                    for row in b_sum:
                        mat10.append(list(row) + [0] * 5)
                        mat10.append([0] * 5 + list(row))
                    for k_e in range(3):
                        ek = q ** k_e
                        tek = K3.mul(ek, q)
                        mat10.append(lin_comb_W(b5, ek) + lin_comb_W(b5, tek))
                    mat10.append([0] * 5 + lin_comb_W(b5, ds))
                    rk10 = rank(mat10, 10, gf)
                    assert rk10 == 10, f"FAIL: Direct GF(4)^10 rank check failed: rk={rk10}!"
                    inter_pairs_checked += 1

    total = (q ** 15) + s * g52 * (q ** 3) + 1
    assert total == 1_080_048_961
    return total, inter_pairs_checked



if not __debug__: raise SystemExit('assertions required')
data = (CODES_DIR / 'cover4.xz').read_bytes()
total, pairs = verify_cover4()
assert pairs == 54941
print('four-spaces', total, 'meeting pairs', pairs, 'minimum distance', 4)
assert hashlib.sha256(data).hexdigest() == '4dc6c5ad95d2a7b103841bedae42c3773938aaa000b9490a35973e2f9cc5885c'

assert (CODES_DIR / 'cover4.txt').read_bytes() == lzma.decompress(data)
