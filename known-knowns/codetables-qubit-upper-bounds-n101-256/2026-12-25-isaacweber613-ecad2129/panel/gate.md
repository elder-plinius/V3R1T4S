# Honesty gate (run's main session), 2026-12-23T16:13:07Z

claim: No [[195,1,d]] qubit stabilizer code exists for d >= 64, so the upper bound on
the minimum distance of [[195,1]] qubit codes is at most 63 (live codetables.de
upper bound 65), proved by exact integer Farkas certificates at d = 65 and
d = 64 for the quantum weight-enumerator LP with Rains shadow constraints.

panel: reproduce.md pass: true; novelty.md pass: true; criterion.md pass: true (three fresh
subagents, each given only its own copy of claim/).

Downgrade checks from reading the three files:
- hedging panelist: none; all three end pass: true.
- reproduction mismatch: none; REPRODUCE wrote independent exact checkers and confirmed hashes,
  certs, bound logic, tamper controls, determinism, table cell and closure.
- value strictly better than live table: yes. NOVELTY's live fetch at 2026-12-23T15:58:31Z shows upper bound
  65 at [[195,1]], so claimed 63 is strictly below by 2.
  Hexagon direct entry: none; claimed bound is below all comparators.
- stretched criterion or hidden quantifier: none found; CRITERION checked every clause and its
  confirmed_scope sentence is used verbatim.
- scope wider than reproduced: no.
- sample/capped search/probable prime: not applicable; deterministic exact certificates.
- table value by evasion: no; one plain GET per page with V3R1T4S user agent, no retries.
- bundling: one cell ([[195,1]]) only.
- panel fetch age: NOVELTY live fetch 2026-12-23T15:58:31Z; gate 2026-12-23T16:13:07Z (under 6 hours).

status: CONFIRMED_SOLUTION
confirmed_scope: The saved live cell page for [[195,1]] (n=195 in 101..256, k=1) shows upper bound 65, two supplied exact checkers verify the shadow-LP Farkas certificates at d=65 and d=64, proving no [[195,1,d]] qubit stabilizer code exists for d >= 64 and giving new upper bound 63, strictly below 65 by 2, while R1/R2/R3 propagation closure at (195,1) is 65 both from live cells alone and with the accepted overrides and all Hexagon rows (66 from other live cells without self-support), so 63 is not propagation-implied.
