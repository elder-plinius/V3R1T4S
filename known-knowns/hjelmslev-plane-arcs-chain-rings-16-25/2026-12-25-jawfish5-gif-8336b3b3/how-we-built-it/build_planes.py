#!/usr/bin/env python3
import json, os, sys

# Represent each ring as (name, q, add_table, mul_table, elem_names)
def make_f4():
    # 0=0, 1=1, 2=w, 3=w+1 with w^2 = w+1
    add = [[a ^ b for b in range(4)] for a in range(4)]
    mul_f4 = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    sq = [mul_f4[a][a] for a in range(4)]
    return add, mul_f4, sq

def make_G4():
    # Z4[w]/(w^2 + w + 1), elem = a + 4*b (a,b in 0..3)
    add = [[0]*16 for _ in range(16)]
    mul = [[0]*16 for _ in range(16)]
    names = []
    for b in range(4):
        for a in range(4):
            names.append(f"{a}+{b}w")
    for x in range(16):
        a, b = x & 3, x >> 2
        for y in range(16):
            c, d = y & 3, y >> 2
            add[x][y] = ((a + c) & 3) | (((b + d) & 3) << 2)
            # (a+bw)(c+dw) = ac + (ad+bc)w + bd(-w-1) = (ac-bd) + (ad+bc-bd)w mod 4
            r0 = (a*c - b*d) & 3
            r1 = (a*d + b*c - b*d) & 3
            mul[x][y] = r0 | (r1 << 2)
    return "G4", 4, add, mul, names

def make_S4():
    f4_add, f4_mul, _ = make_f4()
    f4_names = ["0", "1", "w", "w+1"]
    add = [[0]*16 for _ in range(16)]
    mul = [[0]*16 for _ in range(16)]
    names = [f"({f4_names[x&3]})+({f4_names[x>>2]})X" for x in range(16)]
    for x in range(16):
        a, b = x & 3, x >> 2
        for y in range(16):
            c, d = y & 3, y >> 2
            add[x][y] = f4_add[a][c] | (f4_add[b][d] << 2)
            r0 = f4_mul[a][c]
            r1 = f4_add[f4_mul[a][d]][f4_mul[b][c]]
            mul[x][y] = r0 | (r1 << 2)
    return "S4", 4, add, mul, names

def make_T4():
    f4_add, f4_mul, f4_sq = make_f4()
    f4_names = ["0", "1", "w", "w+1"]
    add = [[0]*16 for _ in range(16)]
    mul = [[0]*16 for _ in range(16)]
    names = [f"({f4_names[x&3]})+({f4_names[x>>2]})X" for x in range(16)]
    for x in range(16):
        a, b = x & 3, x >> 2
        for y in range(16):
            c, d = y & 3, y >> 2
            add[x][y] = f4_add[a][c] | (f4_add[b][d] << 2)
            # (a + bX)(c + dX) = ac + (ad + b*c^2)X
            r0 = f4_mul[a][c]
            r1 = f4_add[f4_mul[a][d]][f4_mul[b][f4_sq[c]]]
            mul[x][y] = r0 | (r1 << 2)
    return "T4", 4, add, mul, names

def make_Z25():
    add = [[(a + b) % 25 for b in range(25)] for a in range(25)]
    mul = [[(a * b) % 25 for b in range(25)] for a in range(25)]
    names = [str(i) for i in range(25)]
    return "Z25", 5, add, mul, names

def make_S5():
    add = [[0]*25 for _ in range(25)]
    mul = [[0]*25 for _ in range(25)]
    names = [f"{x%5}+{x//5}X" for x in range(25)]
    for x in range(25):
        a, b = x % 5, x // 5
        for y in range(25):
            c, d = y % 5, y // 5
            add[x][y] = ((a + c) % 5) + 5 * ((b + d) % 5)
            r0 = (a * c) % 5
            r1 = (a * d + b * c) % 5
            mul[x][y] = r0 + 5 * r1
    return "S5", 5, add, mul, names

def verify_ring(name, q, add, mul):
    n = q * q
    assert len(add) == n and len(mul) == n
    # Identity 0 and 1
    for a in range(n):
        assert add[0][a] == a and add[a][0] == a
        assert mul[1][a] == a and mul[a][1] == a
        assert mul[0][a] == 0 and mul[a][0] == 0
    # Associativity & distributivity
    for a in range(n):
        for b in range(n):
            assert add[a][b] == add[b][a]
            for c in range(n):
                assert add[add[a][b]][c] == add[a][add[b][c]]
                assert mul[mul[a][b]][c] == mul[a][mul[b][c]]
                assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
                assert mul[add[a][b]][c] == add[mul[a][c]][mul[b][c]]
    # Units and radical
    units = []
    inv = {}
    for a in range(n):
        for b in range(n):
            if mul[a][b] == 1 and mul[b][a] == 1:
                units.append(a)
                inv[a] = b
                break
    assert len(units) == q*q - q, f"{name}: unit count {len(units)}"
    rad = [a for a in range(n) if a not in inv]
    assert len(rad) == q
    for a in rad:
        for b in rad:
            assert mul[a][b] == 0, f"{name}: rad^2 != 0"
    is_comm = all(mul[a][b] == mul[b][a] for a in range(n) for b in range(n))
    return units, inv, rad, is_comm

def build_plane(name, q, add, mul, names):
    units, inv, rad, is_comm = verify_ring(name, q, add, mul)
    unit_set = set(units)
    n = q * q

    # Canonical form for right-module point (x0, x1, x2) with at least one unit:
    # First unit coordinate (leftmost) scaled to 1 by right-multiplying by inv[x_i].
    pts = []
    for x0 in range(n):
        for x1 in range(n):
            for x2 in range(n):
                if x0 in unit_set:
                    if x0 == 1:
                        pts.append((1, x1, x2))
                elif x1 in unit_set:
                    if x1 == 1:
                        pts.append((x0, 1, x2))
                elif x2 in unit_set:
                    if x2 == 1:
                        pts.append((x0, x1, 1))
    expected_P = q*q*(q*q + q + 1)
    assert len(pts) == expected_P, f"{name}: got {len(pts)} pts, expected {expected_P}"

    # Canonical form for left-module line (a0, a1, a2): leftmost unit coordinate = 1
    # Same set of triples!
    lines = list(pts)
    assert len(lines) == expected_P

    # Incidence: a . x = a0*x0 + a1*x1 + a2*x2 == 0
    line_pts = []
    pt_deg = [0] * expected_P
    for li, (a0, a1, a2) in enumerate(lines):
        inc = []
        for pi, (x0, x1, x2) in enumerate(pts):
            s = add[add[mul[a0][x0]][mul[a1][x1]]][mul[a2][x2]]
            if s == 0:
                inc.append(pi)
                pt_deg[pi] += 1
        assert len(inc) == q * (q + 1), f"{name}: line {li} has {len(inc)} pts"
        line_pts.append(inc)
    assert all(d == q * (q + 1) for d in pt_deg), f"{name}: bad point degrees"

    # Neighbor classes: reduce mod rad (i.e. x ~ y iff x_i - y_i in rad for all i, up to unit scaling)
    # Simply: two points are neighbors iff they lie on >= 2 common lines (in fact q common lines)
    # Faster: map each ring element to its coset in R/rad
    rad_set = set(rad)
    coset = {}
    cid = 0
    for a in range(n):
        if a not in coset:
            for r in rad:
                coset[add[a][r]] = cid
            cid += 1
    assert cid == q
    # Map each point (x0,x1,x2) to (coset[x0], coset[x1], coset[x2]) -> already canonical since leftmost unit=1!
    pt_class_map = {}
    pt_classes = []
    for pi, (x0, x1, x2) in enumerate(pts):
        key = (coset[x0], coset[x1], coset[x2])
        if key not in pt_class_map:
            pt_class_map[key] = len(pt_class_map)
        pt_classes.append(pt_class_map[key])
    assert len(pt_class_map) == q*q + q + 1

    print(f"{name}: q={q}, comm={is_comm}, |P|=|L|={expected_P}, line_size={q*(q+1)}, classes={len(pt_class_map)} -- VERIFIED OK")

    out_dir = "planes"
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/{name}.json", "w") as f:
        json.dump({
            "name": name, "q": q, "n_ring": n, "comm": is_comm,
            "add": add, "mul": mul, "elem_names": names,
            "units": units, "rad": rad,
            "points": pts, "lines": lines,
            "line_pts": line_pts, "pt_classes": pt_classes,
        }, f)

if __name__ == "__main__":
    for fn in [make_G4, make_S4, make_T4, make_Z25, make_S5]:
        build_plane(*fn())
