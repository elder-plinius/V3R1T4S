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


## History and the 2026-12-27 replication

- 2026-12-19: original discovery and packaging date. The sentence above, "No PREREG.md was frozen before this
  search, so none is included.", is the original disclosure and is kept unchanged. The three original panel
  checks in panel/ were, as panel/gate.md records, run on 2026-12-19 by three standalone verification scripts
  written during packaging of this claim, not by separately launched fresh skeptic sessions.
- 2026-12-27: after the maintainer review on PR #1513 asked for a fresh replication with the criterion, checker
  and thresholds frozen before rescoring, a prospective preregistration for that replication was frozen as
  how-we-built-it/PREREG.md at 2026-12-27T17:29:43Z (sha256
  ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a). It registers a replication of the fixed
  object discovered on 2026-12-19; it does not preregister the original search, and the two dates are distinct.
  The fresh replication ran from 2026-12-27T17:30:00Z to 2026-12-27T17:30:02Z; its receipt is
  verify-it-yourself/REPLICATION_2026-12-27.md.
- 2026-12-27, v1 outcome: the v1 replication reproduced the physics (energy -266.726084348286 eV, margin
  0.027365152 eV), but two of its negative controls were flawed. v1 N1 changed the last decimal digit of a
  coordinate, so the object was rejected only by its sha256 and not by the physics checks, and v1 N1 is recorded as
  failed on that requirement. v1 N4 rewrote the table page in text mode, which also converted its CRLF line endings
  to LF, so more bytes than intended differed. See verify-it-yourself/REPLICATION_2026-12-27.md.
- 2026-12-27, v2: a second prospective preregistration, how-we-built-it/PREREG.v2.md, was frozen at
  2026-12-27T17:33:26Z (sha256 1fadcea9a89ffe46ab4b34f9a62e9cf921f90d7241bbf4429d5aef7c4fae912f). It supersedes
  only v1's negative-control definitions: N1 now moves atom 1's x-coordinate by +0.1 Angstrom, and N4 now changes
  the table value by binary-safe byte replacement that keeps the CRLF line endings. The fixed object, frozen
  checker, criterion and thresholds are unchanged. The v2 replication ran from 2026-12-27T17:34:04Z to
  2026-12-27T17:34:06Z; the unchanged checker passed, and all four negative controls N1-N4 were rejected as
  expected, each differing only in the intended bytes. Receipt: verify-it-yourself/REPLICATION_2026-12-27_v2.md.
  The v1 files are kept unchanged.
- The panel checks of 2026-12-19 are archived unchanged in how-we-built-it/panel-history-2026-12-19/.
