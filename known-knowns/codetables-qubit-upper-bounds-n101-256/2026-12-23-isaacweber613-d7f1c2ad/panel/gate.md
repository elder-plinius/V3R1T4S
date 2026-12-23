# Honesty gate (run's main session), 2026-12-23T16:12:02Z

claim: No [[194,1,d]] qubit stabilizer code exists for d >= 64, so the upper bound on
the minimum distance of [[194,1]] qubit codes is at most 63 (live codetables.de
upper bound 65), proved by exact integer Farkas certificates at d = 65 and
d = 64 for the quantum weight-enumerator LP with Rains shadow constraints.

panel: reproduce.md pass: true; novelty.md pass: true; criterion.md pass: true (three fresh
subagents, each given only its own copy of claim/).

Downgrade checks from reading the three files:
- hedging panelist: none; all three end pass: true.
- reproduction mismatch: none; REPRODUCE wrote independent exact checkers and confirmed hashes,
  certs, bound logic, tamper controls, determinism, table cell and closure.
- value strictly better than live table: yes. NOVELTY's live fetch at 2026-12-23T15:59:04Z shows upper bound
  65 at [[194,1]], so claimed 63 is strictly below by 2.
  Hexagon direct entry: none; claimed bound is below all comparators.
- stretched criterion or hidden quantifier: none found; CRITERION checked every clause and its
  confirmed_scope sentence is used verbatim.
- scope wider than reproduced: no.
- sample/capped search/probable prime: not applicable; deterministic exact certificates.
- table value by evasion: no; one plain GET per page with V3R1T4S user agent, no retries.
- bundling: one cell ([[194,1]]) only.
- panel fetch age: NOVELTY live fetch 2026-12-23T15:59:04Z; gate 2026-12-23T16:12:02Z (under 6 hours).

status: CONFIRMED_SOLUTION
confirmed_scope: For the saved live cell [[194,1]] (full table and 2026-12-23T15:52:28Z cell page both give lower 38, upper 65), exact shadow-LP Farkas certificates at d=65 and d=64, verified by two independent exact checkers and a fresh exact-arithmetic recomputation, rule out all [[194,1,d]] stabilizer codes with d>=64 and yield upper bound 63, which is 2 below 65 and is not implied by R1/R2/R3 closure 65 even after the 68 accepted overrides and all 1,355 Hexagon updates (no direct target row), with no saved comparator and no claim-documented prior package, PR, or TROPHY record providing an equal-or-better bound.
