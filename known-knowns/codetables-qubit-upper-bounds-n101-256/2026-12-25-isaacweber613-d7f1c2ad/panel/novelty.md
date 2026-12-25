# VERDICT (novelty skeptic)
context: subagent (fresh context, claim copy only)

## Live status fetch (single attempt, no retry)

- URL: https://codetables.de/QECC.php?q=4&n=194&k=1
- User-Agent: V3R1T4S-novelty-skeptic/1.0
- Fetched UTC: 2026-12-23T15:59:03Z to 2026-12-23T15:59:04Z (HTTP Date header: Wed, 23 Dec 2026 15:59:04 GMT)
- Result: HTTP 200, lower bound 38, upper bound 65
- Page sha256: 067193e6232a8c8b0f34f3dfc98eee9bbe2668abfce49e180e5b26c68b8a098f (identical to claim time snapshot claim/data/QECC_q4_n194_k1_claimtime.html); page footer says "Last change: 10.06.2024".

## Saved-record and propagation check

- claim/CLAIM.md claims upper bound 63 (no [[194,1,64]]), vs live upper bound 65. Claim is strict by 2, not a tie.
- claim/data/parsed_table.json cell [[194,1]] = [lower 38, upper 65], matching the live page.
- claim/data/hexagon_grassl_updates_v2.csv: 1355 rows, no (194,1) row. Rows at n=194 exist only for k=2..12 (new uppers 64/63/62). No direct Hexagon entry for [[194,1]].
- Recomputed closure with claim/check/propagate.py (rules R1, R2, R3, iterated to fixpoint) on claim/data/parsed_table.json:
  - live table only: closure(194,1) = 65
  - live + 68 entries of claim/data/accepted_overrides.json: closure(194,1) = 65
  - live + accepted + all 1355 Hexagon rows: closure(194,1) = 65
- Therefore 63 is not propagation-implied by the live table, the 68 accepted known-knowns packages, or the Hexagon update rows; all closures remain 65.
- Certificate records: both claim/check/check_cert.py and claim/check/check2_recurrence.py returned PASS/VERIFIED on claim/object/cert_194_1_65_sh.json and claim/object/cert_194_1_64_sh.json.

## Public literature and code check (last 24 months as of 2026-12-23)

- GitHub repo elder-plinius/V3R1T4S (main HEAD f74d96a7, 2026-12-18): known-knowns/codetables-qubit-upper-bounds-n101-256 has 68 packages, none for (194,1); repository issue/PR/code searches for "194,1" or "[[194,1]]" returned 0 hits; PR titles for this target (69) cover only other cells; PRs matching codetables created since 2026-12-01 returned 0. TROPHY_CASE.md contains no codetables-qubit upper-bound row.
- Hexagon repo RoaminS/qec-grassl-bounds-lean4 (main 2439a846, 2026-12-15, tag v1.0.0): deliverable/grassl_updates_v2.csv sha256 ea8df7450e51b67ceff0b12d12e8c5520c221ac0bd13bf085de1051abccce6b6, byte-identical to claim/data/hexagon_grassl_updates_v2.csv; no (194,1) row. Paper arXiv 2612.05431 / hexagonmath.org/2612.05431 (2026-12-21) covers the same 1,355 pairs; Wolfram MathWorld summary also lists 1,355 pairs.
- Web searches on 2026-12-23 for newer claims on [[194,1]] or codetables qubit upper bounds (including 2025-2026 weight-enumerator LP, shadow, SDP works) found no public claim lowering [[194,1]] to 64 or 63. Related recent results are lower-bound constructions (arXiv 2611.08744), the 1,355 Hexagon upper-bound pairs already included above, or different cells/families (SDP certificates n<=19, qutrit tables, binary linear tables).

## Verdict

Live (2026-12-23T15:59:04Z) codetables.de upper bound for [[194,1]] is 65. The claimed upper bound 63 strictly beats 65 and every checked public comparator; no Hexagon row, accepted package, or R1/R2/R3 propagation closure gives <=63 at [[194,1]], and no newer public claim on this cell was found.

pass: true
