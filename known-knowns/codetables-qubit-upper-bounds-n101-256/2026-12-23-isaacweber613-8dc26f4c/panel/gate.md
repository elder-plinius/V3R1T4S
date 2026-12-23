# Honesty gate (run's main session), 2026-12-23T16:17:21Z

claim: No [[189,1,d]] qubit stabilizer code exists for d >= 62, so the upper bound on
the minimum distance of [[189,1]] qubit codes is at most 61 (live codetables.de
upper bound 63), proved by exact integer Farkas certificates at d = 63 and
d = 62 for the quantum weight-enumerator LP with Rains shadow constraints.

panel: reproduce.md pass: true; novelty.md pass: true; criterion.md pass: true (three fresh
subagents, each given only its own copy of claim/).

Downgrade checks from reading the three files:
- hedging panelist: none; all three end pass: true.
- reproduction mismatch: none; REPRODUCE wrote independent exact checkers and confirmed hashes,
  certs, bound logic, tamper controls, determinism, table cell and closure.
- value strictly better than live table: yes. NOVELTY's live fetch at 2026-12-23T15:58:19Z shows upper bound
  63 at [[189,1]], so claimed 61 is strictly below by 2.
  Hexagon direct entry: none; claimed bound is below all comparators.
- stretched criterion or hidden quantifier: none found; CRITERION checked every clause and its
  confirmed_scope sentence is used verbatim.
- scope wider than reproduced: no.
- sample/capped search/probable prime: not applicable; deterministic exact certificates.
- table value by evasion: no; one plain GET per page with V3R1T4S user agent, no retries.
- bundling: one cell ([[189,1]]) only.
- panel fetch age: NOVELTY live fetch 2026-12-23T15:58:19Z; gate 2026-12-23T16:17:21Z (under 6 hours).

status: CONFIRMED_SOLUTION
confirmed_scope: For n=189 (in 101..256) and k=1, two independently re-checked exact Farkas certificates (object/cert_189_1_63_sh.json and object/cert_189_1_62_sh.json) refute the shadow-enumerator quantum weight-enumerator LP at the live upper bound d=63 and at d=62, proving no [[189,1,d]] stabilizer code exists for d>=62 and lowering the live cell-page upper bound 63 to at most 61, while live, accepted-override, and Hexagon-row propagation closures at (189,1) all remain 63 and CLAIM.md reports no prior public claim on this cell.
