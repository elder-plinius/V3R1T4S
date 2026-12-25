# VERDICT (novelty skeptic)

context: subagent (fresh context, claim copy only)

Claim: no [[205,1,d]] qubit stabilizer code exists for d >= 68, so the upper bound is lowered to 67 (certificates at d = 68 and d = 69 in object/cert_205_1_68_sh.json and object/cert_205_1_69_sh.json). The claim copy's criterion requires 67 to beat the live table value and any public comparator.

Live status fetch (one attempt, no retries, User-Agent "V3R1T4S-novelty-skeptic/1.0"):
- URL: https://codetables.de/QECC.php?q=4&n=205&k=1
- UTC time: 2026-12-23T16:00:03Z to 2026-12-23T16:00:04Z (HTTP 200; Date: Wed, 23 Dec 2026 16:00:04 GMT; body 1523 bytes; sha256 9b02f60e294374b21e13947a95d0a13ed6486e53ed589f3dfb00ac704eb5621b, identical to the saved claim-time page data/QECC_q4_n205_k1_claimtime.html).
- Live value: lower bound 40, upper bound 69 (page footer "Last change: 10.06.2024").

Public comparators and closure check:
- Hexagon deliverable (github.com/RoaminS/qec-grassl-bounds-lean4, deliverable/grassl_updates_v2.csv, dated 2026-12-12; paper arXiv:2612.05431) row: 205,1,40,69,68,1,direct_rains_cert -> upper bound 68. The same row is in claim/data/hexagon_grassl_updates_v2.csv. Claim 67 strictly beats 68.
- Propagation closure (rules R1-R3 from claim/check/propagate.py, k>=1) recomputed over the saved full table plus claim/data/accepted_overrides.json and all 1355 Hexagon rows: (205,1) closure = 68 (direct raw 68, no propagation witness). Live-only closure = 69; live+accepted = 69; live+Hexagon = 68. No Hexagon row or closure implies <= 67 at (205,1); neighboring raw values are (203,1)=68, (204,1)=68, (206,1)=69, (204,2)=68, (203,2)=67, (202,3)=67, none yielding <=67 at (205,1).
- public repo github.com/elder-plinius/V3R1T4S: TROPHY_CASE.md has no match for codetables/205/qubit-upper; known-knowns/codetables-qubit-upper-bounds-n101-256 has 68 entries and none contains 205 in its name.

Literature, code, and PR search (last 24 months):
- github.com/elder-plinius/V3R1T4S PRs: 69 closed PRs mention codetables-qubit-upper-bounds (highest listed bounds 41->40, 65->64, etc.), none for [[205,1]]; 0 open PRs on that target; repo PR/issue searches for "205,1" and "[[205,1]]" returned 0. GitHub-wide issue/PR search for "205,1" codetables returned 0.
- arXiv queries over 2024-12-23 to 2026-12-23 found no paper claiming an upper bound on [[205,1]] or improving the upper bound 69/68 for this cell. Checked abstracts/full text of 2611.35732, 2603.19901 (SDP bounds, only 6<=n<=19), 2610.37894, 2601.15446, 2601.19848, 2507.12680, 2611.08744 (improves lower bounds), and 2610.24025; none mention 205,1 as an upper-bound improvement. Public GitHub record repos found by search (jeckside, nondoli11, MarinAndreGirard, thomasabirached1, etc.) improve lower bounds (constructions), not upper bounds.
- Claim's own snapshot audit reports 597 open PRs with no claim on this cell; live GitHub search confirms no open PR on the codetables-qubit-upper-bounds target.

Verdict: 67 strictly beats every public value found: live 69, Hexagon deliverable 68, and all propagation closures (best 68). No public value <= 67 was found.

pass: true
