# How we built it

fs.c is the solver that found the structure (sha256 113b928812a238e7a74481c216c402a5a56c5610244092c7305b857ac68b4fb1).
It implements the Finnis-Sinclair energy and analytic gradient for Mo (1984) and Fe (1986 modified), L-BFGS local
minimisation, and basin hopping with random shakes and surface relocations of high-energy atoms. It needs only a C
compiler and libm.

Build:

    cc -O2 -o fs fs.c -lm

Usage:

    ./fs METAL eval FILE
    ./fs METAL min FILE OUT [gtol] [maxit]
    ./fs METAL bh N SEEDFILE OUT SECONDS SEED MODE      (MODE: inc, grow, shrink, rand)

It writes OUT (N lines of x y z) and prints the best energy, gradient norm, start energy and step counts.

## Discovery run (Fe_74, shrink)

SEEDFILE = CCD FS_Fe point file 75 (sha256 ac39030aec1c1903ea91c0a2ed662ffd6e00df7b2368d16436a46dc3eac0811b).
The shrink mode removes the highest-energy atom of the 75-atom structure, relaxes, then runs basin hopping.

    ./fs Fe bh 74 Fe_points_75 out.xyz 32 74013 shrink

Recorded result: best energy -266.7260843482857 eV, gradient norm 9.9e-14, 49848 steps, 21813 local minimisations,
start energy -266.58913720574856 eV; stderr: "new best -266.726084348286 step 2148 t 1.7".
The other two Fe_74 runs (inc, seed 74011; grow from CCD Fe_73, seed 74012) ended at -266.6987191961084 eV.

## Polishing

The double-precision output (runs/Fe_74_shrink.xyz in the search workspace, sha256
8b0e9a31d3674439c493825def6e82a06bf6b7755725708bd695aca69026a102) was polished by Newton steps in 40-digit arithmetic,
using the double-precision analytic Hessian for the Newton direction, until the 40-digit gradient norm was below 1e-25.
The polished coordinates, written with 25 significant digits, are object/Fe_74.txt. The posted Fe_74 structure was
polished with the same routine to give the-record-we-beat/Fe_74_posted_polished_40digit.txt.

The CCD point files are third-party data and are not included here; they are at
https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/points.tgz.

No PREREG.md was frozen before this search, so none is included.
