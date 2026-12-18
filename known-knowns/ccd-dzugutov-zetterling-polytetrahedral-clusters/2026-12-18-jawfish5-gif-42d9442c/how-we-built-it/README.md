# How we built it

dz_sweep.c is the solver that found the structure (sha256 1b66e3886cadb8cd7e778c78a565e0194cb731ea51527b6224d9bc3e683a6ef0).
It is a modified-Dzugutov (m = 4) cluster optimizer: graft from N-1/N-2, etch from N+1/N+2, guided surface relocation,
and basin hopping with L-BFGS. It needs only a C compiler and libm.

Build:

    cc -O2 -o dz_sweep dz_sweep.c -lm

Usage:

    ./dz_sweep N bh_secs seed outprefix self_file [neighbor_files...]

It writes outprefix_best.txt (N lines of x y z, %.17g) and prints one line:
N=... startE=... bestE=... gain=... src=... relax=... bh=...
src names the phase that first reached the best structure (self, graft_N-1, graft_N-2, etch_N+1, etch_N+2, reloc, bh).

## Discovery run (N = 138)

Inputs: self_file = CCD mDzugutov point file 138 (sha256 81ff778f...bd29); neighbours, in the order passed:
Nguyen mDzugutov_137.xyz (a55cc490...7a9), CCD 139 (024dbd0a...f90b), Nguyen mDzugutov_136.xyz (362244f6...ae64),
CCD 140 (9b02865c...c8cd). Command as launched by the sweep driver:

    ./dz_sweep 138 18 14285 out ccd_138 nguyen_137 ccd_139 nguyen_136 ccd_140

Output: N=138 startE=-353.5309754736 bestE=-353.6521129005 gain=0.121137 src=bh relax=5761 bh=5082

## Reproducibility reruns (same inputs)

| seed | bh_secs | output line |
|---|---|---|
| 7 | 60 | N=138 startE=-353.5309754736 bestE=-353.5309754736 gain=0.000000 src=self |
| 7 | 120 | N=138 startE=-353.5309754736 bestE=-353.6521129005 gain=0.121137 src=bh relax=33523 bh=32844 |
| 12345 | 60 | bestE=-353.5309754736 src=self |
| 12345 | 120 | bestE=-353.5447342973 src=bh |
| 14285 | 60 | bestE=-353.5447342973 src=bh |
| 14285 | 120 | bestE=-353.5447342973 src=bh |

The seed 7, 120 s output matches the object's pair-distance spectrum to about 3.7e-7. High-precision polishing of it
gives the same structure as object/mDzugutov_138.txt (spectrum difference about 2e-15).
Because bh_secs is wall-clock time, the number of basin-hopping iterations depends on machine speed and load, so a rerun
can follow a different trajectory even with the same seed.

Reproduce from scratch:

    cc -O2 -o dz_sweep dz_sweep.c -lm
    ./dz_sweep 138 120 7 out ccd_138 nguyen_137 ccd_139 nguyen_136 ccd_140
    # expect bestE=-353.6521129005 src=bh (timing dependent); then polish out_best.txt to gradient norm < 1e-10

The neighbour files are third-party data and are not included here: CCD files from
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/points/all.tar, Nguyen files from
https://github.com/Thanh-Van-2001/cluster-minima-2026 (commit 7d9294e).

No PREREG.md was frozen before this search, so none is included.
