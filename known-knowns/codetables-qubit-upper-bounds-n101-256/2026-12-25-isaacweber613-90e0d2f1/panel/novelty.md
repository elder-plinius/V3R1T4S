# VERDICT (novelty skeptic)
context: subagent (fresh context, claim copy only)

## Evidence

- Primary live fetch (once, honest UA naming V3R1T4S, no retries): https://codetables.de/QECC.php?q=4&n=206&k=1
  - UTC 2026-12-23T16:00:56Z-16:00:57Z, HTTP 200, bytes 1523, sha256 72590612a9cab37d62901f73647ba811564eeea90040f6e3599675419492353d (identical to saved claim/data/QECC_q4_n206_k1_claimtime.html).
  - Value: lower bound 40, upper bound 69. Page footer: "Last change: 10.06.2024".
  - Claimed upper bound 67 strictly beats live 69 (gain 2); not a tie.
- Propagation closure recomputed from saved claim/data/parsed_table.json (33,152 cells; cell (206,1) = [40,69]):
  - live closure at (206,1): 69.
  - with claim/data/accepted_overrides.json (68 entries): 69.
  - with all 1,355 rows of claim/data/hexagon_grassl_updates_v2.csv: 69.
  - No Hexagon row exists for (206,1); n=206 Hexagon rows start at k=2 (upper 68). Neighbors relevant to (206,1): live (207,1)=69; Hexagon (205,2)=68 giving R3 bound 69; R1 is inapplicable at k=1. Hexagon (202,1)=67 propagates only to n<=202, not n=206. No rule yields <=67.
- Hexagon CSV provenance: fetched remote deliverable/grassl_updates_v2.csv from the qec-grassl-bounds-lean4 GitHub repository; sha256 ea8df7450e51b67ceff0b12d12e8c5520c221ac0bd13bf085de1051abccce6b6 matches claim/data/hexagon_grassl_updates_v2.csv and the 1,355-row sets are identical; no (206,1) row. Repository has 2 commits, latest 2026-12-15; no cert_206 path and code search "206,1" returns nothing.
- Certificates claim/object/cert_206_1_69_sh.json and claim/object/cert_206_1_68_sh.json pass both claim/check/check_cert.py and claim/check/check2_recurrence.py (exact integer/ Fraction checks, shadow=True).
- Literature search (last 24 months, 2025-12-23 to 2026-12-23, arXiv API and web):
  - Hexagon preprint hexagonmath.org/2612.05431v1 (2026-12-21; 1,355 pairs n<=256, 399 Rains shadow dual certificates, Lean 4): no (206,1) pair; v1 only, no newer version.
  - arXiv:2603.19901 (rational SDP upper-bound certificates, 2026-03-20): only 6<=n<=19, not [[206,1]].
  - arXiv:2610.37894, arXiv:2612.33468, arXiv:2611.08744, arXiv:2610.36700: 206 appears only incidentally (coefficients/formatting) or as lower-bound code constructions; no upper bound on [[206,1]] and no code at d>=68.
  - Web searches for [[206,1]], 206,1 with 67/68/69 upper bound returned no competing claim.
- GitHub record checks (read-only API/search):
  - TROPHY_CASE.md: no codetables/quantum/qubit row and no [[206,1]].
  - known-knowns/codetables-qubit-upper-bounds-n101-256: 68 accepted packages (56 verexxi + 12 calgulbenkian), no path or indexed content naming (206,1).
  - Open PRs: 597, none on [[206,1]]; all-state search for the target returns 79 PRs, none on (206,1); issues search for "206,1" / "[[206,1]]" returns none.

## Conclusion

The claim lowers the live codetables.de upper bound for [[206,1]] from 69 to 67 with exact shadow-LP certificates verified by two independent checkers. The result strictly beats the live value, all saved propagation closures (69), the 1,355-row Hexagon update set, all 68 known-knowns packages/TROPHY_CASE, and everything found in recent literature and GitHub PRs/issues. It is neither tied nor propagation-implied.

pass: true
