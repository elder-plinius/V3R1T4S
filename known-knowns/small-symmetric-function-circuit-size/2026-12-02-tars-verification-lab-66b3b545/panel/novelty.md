# Panel: NOVELTY — MAJ_13 in B2 with 40 gates

context: knowledgeWork subagent
reviewer role: NOVELTY (blind; read only claim/, worked in panel-work/novelty/claim/)
reviewed: 2026-12-02, 20:46–20:52 CET (Europe/Zurich)

## Object
- claim/object/maj13_size40.ckt, sha256 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada (matches claim/CLAIM.md)
- `python3 check_maj13.py object/maj13_size40.ckt` -> gates 40, mismatches 0, inputs_checked 8192, PASS
- calibration: `python3 check_maj13.py published/maj13_size46.ckt` -> gates 46, PASS
- gate mix recounted: 29 x 0110 (XOR), 6 x 0111 (OR), 4 x 0001 (AND), 1 x 0010 (a AND NOT b); 40 two-input gates, no unary gates, no constants. Matches the claim.

## Primary table (fetched once, plain curl, no retries)
- URL: https://arxiv.org/pdf/2412.14933 (Cirbo, AAAI 2025), HTTP 200, 384063 bytes, fetched 2026-12-02 20:46:46 CET (19:46:46 UTC)
- Table 4, "Size of XAIG circuits for MAJn": n = 7, 9, 11, 13, 15 -> IWLS 2023: 18, 29, 40, 52, 68; "Our tool, 2024": 17, 24, 31, **45**, 48.
- Value for the cell: MAJ_13 = 45.
- Status page https://arxiv.org/abs/2509.13966 (fetched once, 20:49:51 CET, HTTP 200): v2, dated 24 Sep 2025 07:43 UTC (09:43 CEST). The paper is about SUM/ADD/MULT only. It mentions majority only as motivation and gives no MAJ value.

## Literature and code search (last 24 months)
- alexanderskulikov/circuit_improvement: HEAD 451e420 (2026-03-31 15:22 CEST), no releases, no PRs, no forks pushed since 2024-12. circuits/maj/ has maj13_size46.ckt (46) and maj15_size48.ckt (48), and both are byte-identical to claim/published/. circuits/th/ has only th3_6. circuits/sum/ has sum13_size43 (43).
- SPbSAT/cirbo: HEAD ca19a9f (2026-10-13). Releases v1.1.0 (2026-10-14 02:30 CEST) and v1.1.0rc1: I checked the release assets, not just the tree. I unpacked the cp313 manylinux wheel. It has no majority or sorting generator; its generators are arithmetic: sum, sub, mul, div_mod, sqrt, square, crt, Preparata–Muller. The bundled aig_db/xaig_db are small-n exact databases. Its PRs since 2024-12 (#110–#151, incl. open #140 "provably optimal AIG/XAIG databases") contain no MAJ_13 circuit.
- IWLS 2024 contest (alanminko/iwls2024-ls-contest): I found the MAJ_13 benchmark by testing the truth tables for symmetry. It is ex46: 16 inputs, and output 1 is MAJ_13; the other outputs are constants and an input copy. submissions/results_xaig.txt row 46: best 45 (team 5). results_aig.txt: best 52.
- IWLS 2025 (alanminko/iwls2025-ls-contest, AIG track only, 2022 numbering): ex14 = MAJ_13. All four published submissions (NUP_JetBrains, UCB_NTU, UCLA, UF_UL) have the header `aig 65 13 0 1 52`, so 52 ANDs.
- IWLS 2026: AIG-only area/delay Pareto contest with new benchmarks. It gives no smaller XAIG/B2 value for MAJ_13.
- arXiv 2102.12579 (SAT-based Circuit Local Improvement): THR tables only for k = 4 (THR4_5..8) and asymptotic THR bounds. No MAJ_13 value.
- Web searches for MAJ_13 / majority circuit size in 2025–2026 found shallow-circuit (AC0) and majority-gate decomposition papers, plus eSLIM and IWLS material. None gives a B2/XAIG MAJ_13 circuit below 45.
- V3R1T4S (read-only, API): TROPHY_CASE.md does not mention majority, symmetric functions or circuit size. known-knowns/ has no directory for small-symmetric-function-circuit-size, majority or Cirbo. The target exists only as known-unknowns/algorithms/small-symmetric-function-circuit-size.md, which lists Cirbo MAJ_13 <= 45 and marks the target "open as of 2026-10-30". I searched issues and PRs (open and closed) for small-symmetric-function, MAJ_13, maj13, MAJ, majority, circuit-size, cirbo, circuit_improvement and symmetric function. The only hit on this target is #393 (bank update, closed). No competing claim exists.

## Neighbouring cells, and the floor from trivial edits
Published neighbours for comparison: MAJ_11 31, MAJ_15 48, SORT_13 62, SORT_14 68, SORT_15 73, SORT_16 82/83, SUM_13 43, SUM_14 48, SUM_15 51, SUM_16 59.
- Reproduced `python3 tools/floor.py` (restriction, constant and functional propagation, output selection over claim/published/) -> FLOOR 42. That is maj15_size48 with one input fixed to 0 and one to 1, or sort15_size73 with one 0 and one 1 fixed. sort14 and sort16 give 43, maj13_size46 gives 46 and sort13 gives 46.
- Independent extra check (panel-work/novelty/extra/sum_floor.py, on SUM circuits I fetched from circuit_improvement): restrict SUM_m (m = 13..16) to 13 free inputs, add a comparator on the sum bits for [sum >= 7 + ones], then propagate. Best: sum15_size51 with one 0 and one 1 fixed = 42; sum14 and sum16 = 43; sum13 + comparator = 46. **SUM-derived floor 42.**
- So deletion, restriction, propagation, relabelling and symmetry applied to any published MAJ/SORT/SUM object give at best 42. The object has 40 gates, two below that floor. A relabelled or restricted copy of a published circuit therefore cannot produce it.
- Seeding is disclosed: claim/CLAIM.md names published/maj15_size48.ckt (circuit_improvement = Cirbo MAJ_15 48) as the seed. It then applies SAT-based exact resynthesis of 4–8-gate windows under care sets. That is combinatorial resynthesis, not a valid propagation rule or a local numerical polish, and it beats the trivial-edit floor by 2.
- Plausibility: the published sequence MAJ_11/13/15 = 31/45/48 is irregular. 40 sits between 31 and 48 with steps of +9 and +8, so it is consistent with the neighbours rather than anomalous.

## Caveats
- If a panel classes SAT window resynthesis as a "local polish", the 2-gate margin over the floor would need re-arguing. I do not class it that way. It is the same search method that produced the published records, and no rule-based edit reaches 40.
- I did not run the current Cirbo minimisation pipeline (the metaheuristics from #125) on MAJ_13. Nothing published from it reports a MAJ_13 value.

## Verdict
40 < 45 (Cirbo Table 4, IWLS 2024 best), < 46 (circuit_improvement), < 52 (IWLS 2023/2025), < 62 (VLSID 2025 per claim/TABLE_RECORD.md), and < 42 (the floor from trivial edits of every published neighbour I checked). This strictly beats everything known to me as of 2026-12-02. It is not a tie.

pass: true
