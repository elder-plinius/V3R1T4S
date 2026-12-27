# Honesty gate: Finnis-Sinclair iron Fe_74

status: CONFIRMED_SOLUTION
confirmed_scope: object/Fe_74.txt is a certified local minimum of the Finnis-Sinclair Fe potential with the 1986 modified parameters, with energy -266.726084348286 eV, which is 0.027365 eV below the CCD FS_Fe N = 74 table entry -266.6987191961 eV and below the polished posted structure, and it is not claimed to be a global minimum.

## Fresh independent panel (2026-12-27)

The three files now in panel/ are fresh independent skeptic reviews written on 2026-12-27, each in its own fresh subagent context. Each ends with pass: true.

- reproduce: panel/reproduce.md. context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the reproduce task. Verdict: pass: true.
- novelty: panel/novelty.md. context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the novelty task. Verdict: pass: true.
- criterion: panel/criterion.md. context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the criterion task. recommended_status: CONFIRMED_SOLUTION. Verdict: pass: true.

The confirmed_scope line above is copied character-for-character from panel/criterion.md.

## Prospective replication (2026-12-27)

- v1 preregistration: how-we-built-it/PREREG.md, frozen_utc 2026-12-27T17:29:43Z. It prospectively registers a replication of the fixed object discovered on 2026-12-19. It does not preregister the original search.
- v1 receipt: verify-it-yourself/REPLICATION_2026-12-27.md. The unchanged frozen checker reproduced the physics (energy -266.726084348286 eV, margin 0.027365152 eV). v1 negative control N1 was rejected only by the object checksum and is recorded as failed on the physics-rejection requirement. v1 N4 also converted the table page's CRLF line endings to LF, so more bytes than intended differed.
- v2 preregistration: how-we-built-it/PREREG.v2.md, frozen_utc 2026-12-27T17:33:26Z. It supersedes only v1's negative-control definitions. The fixed object, frozen checker, criterion and thresholds are unchanged.
- v2 receipt: verify-it-yourself/REPLICATION_2026-12-27_v2.md. The unchanged checker passed, and all four negative controls N1-N4 were rejected as expected, each differing only in the intended bytes.

## Historical disclosure (2026-12-19)

The original discovery and packaging date is 2026-12-19, distinct from the prospective replication and fresh panel date of 2026-12-27. The original 2026-12-19 packaging run had no PREREG.md. Its three panel checks were written by standalone verification scripts in that single packaging session, not by separately launched fresh skeptic sessions. Those original files, reproduce.md, novelty.md, criterion.md and gate.md, are archived verbatim in how-we-built-it/panel-history-2026-12-19/. The original disclosure in how-we-built-it/README.md, "No PREREG.md was frozen before this search, so none is included.", is kept unchanged.
