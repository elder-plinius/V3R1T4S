# Honesty gate (main session, after the three-skeptic panel, 2026-11-28T21:14:35Z and after)

A previous file at panel/gate.md was a PROMISING stub written during claim preparation (2026-11-28T21:09:29Z), before any reviewer file existed. It was not copied from the M0 run. Two reviewers flagged it as premature. It was moved to panel-work/gate.premature.md and is not this gate. This file is the gate written after reading the three panel files.

Read the three panel files written by fresh knowledgeWork subagents (claim/ only). All three end `pass: true` and have a `context:` line naming a fresh independent subagent. The files are not identical.

## Downgrade checklist (kit/RUN.md step 7)
- Hedging panelist: no. NOVELTY notes that an unindexed preprint could exist and still passes after an explicit search; that is a residual, not a hedge on the pass. CRITERION's "beats every publication" point is deferred to NOVELTY, who confirmed 158 < 169 and found no published, released or PR'd count of 158 or less, and that trivial edits of the named 169-gate seed stay at 169.
- Reproduction mismatch: no. REPRODUCE wrote its own checker, re-fetched the rub-hgi M1 matrix (HTTP 200, 2026-11-28T21:10:34Z, sha256 d638403f3bef4606cdb323c285101cc2a2cf6146b128e6f40c81d3e64666140a, identical to data/Whirlwind_M1.txt), verified 158 gates and exact row match, failed the circuit against freshly fetched M0 as a negative control, calibrated the published 169 sequence (re-fetched from circulant_synth and checked against published/repo_M1_169.slp), and agreed with the author's checker.
- Value not strictly better than the live table: no. Live bar 169 (Xu and Sun, ToSC 2026(2) Table 4, read from the final PDF fetched 2026-11-28T21:13:14Z, HTTP 200). 158 < 169. Best published g-XOR is 170 (ePrint 2026/2520).
- Stretched criterion or hidden quantifier: no. Full M1 bar (at most 168, strictly below published 169). No partial win is claimed (the bank lists none). The object is a new-wire SLP; the bank counts s-XOR and g-XOR as the same two-input XOR model and sets the bar at the lower published value 169. The claim does not assert an in-place s-XOR record. CRITERION notes the author's checker is more permissive (it would allow a self-XOR); the object passes the reviewer's strict checker, so that does not affect the verdict.
- Scope wider than reproduced: no. M1 only; M0 is out of scope.
- Sample presented as complete / capped search as exclusion / probable prime as a proof: not applicable.
- Table value obtained by evasion: no. One plain request to the status page (HTTP 200) and a separate request for the ToSC PDF after the landing page omitted the M1 Table 4 row; not a retry of a blocked request.
- Several objects bundled as one claim: no. Only object/Whirlwind_M1_158.slp.
- Unresolved benchmark baseline: not an empirical benchmark; the published 169-gate calibration holds.

## Table fetch age
NOVELTY fetched the status page at 2026-11-28T21:10:33Z and the ToSC PDF at 2026-11-28T21:13:14Z (both HTTP 200). The gate clock at the start of this write was 2026-11-28T21:14:35Z, under six hours, so no refetch was required.

No downgrade. The full success criterion is met (not a partial win).

status: CONFIRMED_SOLUTION
confirmed_scope: object/Whirlwind_M1_158.slp is a straight-line program of 158 two-input XOR gates that computes exactly the Whirlwind M1 map of the rub-hgi matrices_bp_format/Whirlwind_M1.txt (row r = output bit r, column c = input bit c, inputs xi = 1<<i), which meets the bank's M1 bar of at most 168 and is strictly below the published 169 of Xu and Sun (ToSC 2026(2), Table 4).
