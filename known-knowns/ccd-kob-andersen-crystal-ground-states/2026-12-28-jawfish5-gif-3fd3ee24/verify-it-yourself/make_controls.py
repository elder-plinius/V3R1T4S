#!/usr/bin/env python3
"""make_controls.py OUTDIR WITNESS - pure-stdlib generator of the preregistered negative controls
NC1, NC2, NC4, NC5 (NC3 is the hosted baseline BLJ_320_prim.ascii; NC6 is built by run_checks.sh).
Reads the witness in the Cambridge Cluster Database .ascii format and writes mutated copies."""
import sys, os

out, wit = sys.argv[1], sys.argv[2]
lines = open(wit).read().splitlines()
n = int(lines[0].split()[0])
a = [float(x) for x in lines[1].split()[:3]]
b = [float(x) for x in lines[2].split()[:3]]
H = [[a[0], a[1], b[0]], [0.0, a[2], b[1]], [0.0, 0.0, b[2]]]
comments = [ln for ln in lines[3:] if ln.strip().startswith("#")]
atoms = []
for ln in lines[3:]:
    if not ln.strip() or ln.strip().startswith("#"):
        continue
    p = ln.split()
    atoms.append(([float(p[0]), float(p[1]), float(p[2])], p[3]))
assert len(atoms) == n

def inv_upper(H):
    I = [[0.0] * 3 for _ in range(3)]
    for k in range(3):
        I[k][k] = 1.0 / H[k][k]
    I[0][1] = -H[0][1] / (H[0][0] * H[1][1])
    I[1][2] = -H[1][2] / (H[1][1] * H[2][2])
    I[0][2] = H[0][1] * H[1][2] / (H[0][0] * H[1][1] * H[2][2]) - H[0][2] / (H[0][0] * H[2][2])
    return I

I = inv_upper(H)
frac = [[sum(I[k][m] * r[m] for m in range(3)) for k in range(3)] for r, _ in atoms]
labs = [t for _, t in atoms]

def to_cart(Hm, s):
    return [sum(Hm[k][m] * s[m] for m in range(3)) for k in range(3)]

def write(name, Hm, fr, lb):
    with open(os.path.join(out, name), "w") as f:
        f.write("%d\n" % n)
        f.write("%.17g %.17g %.17g\n" % (Hm[0][0], Hm[0][1], Hm[1][1]))
        f.write("%.17g %.17g %.17g\n" % (Hm[0][2], Hm[1][2], Hm[2][2]))
        for c in comments:
            f.write(c + "\n")
        for s, t in zip(fr, lb):
            r = to_cart(Hm, s)
            f.write("%.17g %.17g %.17g %s\n" % (r[0], r[1], r[2], t))

# NC1: displace atom 0 by +0.2 (Cartesian x)
f1 = [list(s) for s in frac]
x0 = to_cart(H, f1[0]); x0[0] += 0.2
f1[0] = [sum(I[k][m] * x0[m] for m in range(3)) for k in range(3)]
write("nc1_perturb.ascii", H, f1, labs)

# NC2: flip one A atom to B (575 A + 145 B)
l2 = list(labs)
k = l2.index("A")
l2[k] = "B"
write("nc2_comp.ascii", H, frac, l2)

# NC4: place atom 1 at r_0 + (0.01, 0, 0) (overlap)
f4 = [list(s) for s in frac]
x0 = to_cart(H, f4[0]); x0[0] += 0.01
f4[1] = [sum(I[k][m] * x0[m] for m in range(3)) for k in range(3)]
write("nc4_overlap.ascii", H, f4, labs)

# NC5: scale the lattice matrix H by 1.02, keeping fractional coordinates (uniform expansion)
H5 = [[1.02 * H[i][j] for j in range(3)] for i in range(3)]
write("nc5_stress.ascii", H5, frac, labs)
print("controls written: nc1_perturb nc2_comp nc4_overlap nc5_stress")
