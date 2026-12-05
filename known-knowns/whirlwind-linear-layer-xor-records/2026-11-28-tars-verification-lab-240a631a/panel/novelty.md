# Panel: NOVELTY (whirlwind-linear-layer-xor-records, Whirlwind M0, 153 gates)

context: fresh independent subagent (knowledgeWork), given only the PANEL_HANDOFF NOVELTY instruction; worked on a private copy of claim/; did not read REPORT.md, LOG.md, attempts/ or other panel files.

## Status page (one honest fetch, no retries)
- URL: https://tosc.iacr.org/index.php/ToSC/article/view/13012 (redirected to /ToSC/en/article/view/13012), HTTP 200, fetched 2026-11-28T20:55:04Z (21:55 CET), sha256 8e93946d7c7e337513d5dfc9388ad0f8dc728e42718590c1297814db3533ad81.
- Value quoted: "For Whirlwind M0, we obtain two implementations with 159 XOR counts (8% better than Yuan et al. at FSE 2025) and depth 17". Bar = 159; claim object/Whirlwind_M0_153.slp = 153.

## Object sanity (own checker, written from the bank definition)
- Bank rule: "Represent input wire i by the 32-bit vector 1<<i. Propagate XOR coefficient vectors through every gate, reject any wire used before it is defined, and compare the 32 output vectors with the rows of the reference matrix fetched independently."
- Reference matrix re-fetched independently from rub-hgi/shorter_linear_slps_for_mds_matrices matrices_bp_format/Whirlwind_M0.txt: sha256 4c62fb3f…3187718, identical to data/Whirlwind_M0.txt.
- object/Whirlwind_M0_153.slp: 153 two-input XOR gates, all 32 outputs match. Calibration published/appC_M0_159.slp: 159 gates, matches.

## Metric check
- Bank model: general two-input XOR straight-line program, in-place sequences expanded one gate per step; "in-place (s-XOR) and general (g-XOR) counts are both two-input XOR circuits here, so the lower published value is the bar (159 …)". The object is a g-XOR SLP with fresh wires, which is exactly the accepted model. Every s-XOR sequence expands to a g-XOR SLP of the same length, so 153 beats both the best s-XOR value (159, Xu–Sun ToSC 2026(2) Table 4) and the best g-XOR value (172, ePrint 2026/2520 / ToSC, published 2026-10-30).
- Caveat on scope: the object isn't an in-place (s-XOR) sequence, so it is not an s-XOR record. Under the bank's g-XOR model it is a record.

## Literature and code searched (last 24 months)
- Xu & Sun, ToSC 2026(2) / arXiv 2511.18226 (v2 2026-05-24): Table 4 M0 159* (s-XOR), M1 169*; prior 183/183/173.
- Huang, Sun, Wu, Chen, ePrint 2026/2520 (ToSC, published 2026-10-30): M0 172, M1 170 g-XOR. Its depth-constrained table: M0 172 at depth 22, 218 at depth 5.
- NIST circuit-complexity list (fetched today, HTTP 200): WhirlwindM0 183 (external) / 185 (repo).
- ePrint 2026 searches (Whirlwind, "linear layer", "shortest linear program", "XOR count"): the only Whirlwind hits are 2015/568 and 2026/2520. Recent neighbours 2026/2980 (minimum-depth XOR2/XOR3 for the SFX23 benchmark), 2026/3077 (MILP multi-input-XOR area), 2026/1973 and 2026/1798 use different objectives or matrices, and none gives an unconstrained M0 XOR2 count below 159.
- Code of record DerryAlex/circulant_synth: two commits (2026-05-17) and no releases or tags. results/size/Whirlwind_M0.txt is the raw circulant output (permutations plus row ops that get post-processed with the XZL+20 heuristic), not a shorter full circuit. GitHub code search for "Whirlwind_M0" turned up only matrix sources and benchmark helpers. dragonoverlord3000/shortest_linear_program results.zip has no Whirlwind entry. The SOTA aggregator (wizwand/sota2) lists 159 as best.
- V3R1T4S: TROPHY_CASE.md has no Whirlwind or XOR-linear-layer entry, and known-knowns/ has no Whirlwind folder. All 1227 open and closed PRs were scanned: the only Whirlwind PR is #706, the closed [bank] PR that created the target. No claim PR at or below 158 exists for M0 or M1. Issue/PR search for "whirlwind" returns only #706.

## Trivial-edit test (seeded from a published object)
- The claim names its seed: the published 159-gate Appendix C sequence (Xu & Sun, Table 6).
- Running iterated deletion (duplicate-vector merging plus dead-gate elimination, both valid propagation rules) on published/appC_M0_159.slp gives 159. Nothing can be removed, so trivial edits alone reach 159, not 153.
- Only 84 of the 153 gate coefficient vectors in object/Whirlwind_M0_153.slp occur in the seed circuit. The other 69 are new. That is a real restructuring, not a relabelling or symmetry image. Relabelling and symmetry don't change the count, and no published object for M0 or a permutation-equivalent matrix is below 159. M1 (169/170) is a neighbouring cell with a different matrix and is not smaller.
- Compatible compositions of published circuits: no published sub-circuits combine to fewer than 159.

## Verdict
153 < 159 (best published s-XOR) < 172 (best published g-XOR). It is strictly better than everything I found, it is not a tie, it is not reachable by trivial edits of the named seed, and no earlier PR or trophy exists. Residual risk: an unpublished or unindexed 2026 result I could not find (no Google Scholar or CNKI access). Values in unmerged PRs don't set the bar anyway, and none exists.

pass: true
