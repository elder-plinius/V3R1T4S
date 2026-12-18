# Honesty gate (kit/RUN.md step 7), written 2026-12-02T19:54:00Z after reading the three panel files

This is a named partial win (p1, MAJ_13), not the full success criterion (which covers only SUM_n). The only confirmed status that can apply is CONFIRMED_PARTIAL, not CONFIRMED_SOLUTION.

## Downgrade checklist
- Hedging panelist: no. All three files end with pass: true, each with a context line naming a knowledgeWork subagent; the files are not identical. CRITERION's residual risks (IWLS 2024/2026 not visible from claim/TABLE_RECORD.md; published files supplied by the claimant) limit what that reviewer could see, but they do not withdraw the pass. NOVELTY independently closed those gaps (see caveats).
- Reproduction mismatch: no. REPRODUCE wrote two independent exhaustive checkers (bit-parallel and scalar) before reading the author's code: 40 gates, 8192/8192 inputs, 0 mismatches, sha256 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada, calibrated on published/maj13_size46.ckt (46, PASS). A polarity swap of the single 0010 gate produced 3536 mismatches, so the result depends on the stated truth-table convention. CRITERION's independent checker agrees.
- Value not strictly better than the live table: no. Primary table, Cirbo arXiv 2412.14933 Table 4, fetched by NOVELTY 2026-12-02T19:46:46Z, HTTP 200, MAJ_13 = 45. 40 < 45, and 40 < 42 (trivial-edit floor, reproduced by REPRODUCE, NOVELTY and CRITERION).
- Stretched criterion / hidden quantifier: no. Full success is not claimed. p1 is read literally (B2 circuit, MAJ_13, output [sum > 13/2], exhaustive check, strictly below the listed XAIG 45 and below the other p1 sources). B2 vs XAIG counting is the same measure. The ">= 7" checker equals [popcount > 13/2].
- Scope wider than reproduced: no. confirmed_scope is MAJ_13 only, 40 gates, no optimality.
- Sample-as-complete / capped search used as an exclusion / probable prime: not applicable (the object is an explicit circuit, checked exhaustively; no lower-bound claim).
- Table value by evasion: no. One plain curl each, no retries recorded.
- Several objects bundled: no; one object, object/maj13_size40.ckt. Benchmark baseline: not applicable.

## Table fetch age
NOVELTY fetched the primary table (https://arxiv.org/pdf/2412.14933) at 2026-12-02T19:46:46Z and the status page (https://arxiv.org/abs/2509.13966) at 2026-12-02T19:49:51Z. Gate clock 2026-12-02T19:54:00Z: under 6 h, no refetch.

## Caveats kept (no downgrade)
1. SAT window resynthesis vs "local polish": NOVELTY flags that if that search were classed as a local numerical polish, the 2-gate margin over the floor would need re-arguing, and then explicitly does not class it that way. The gate agrees: restriction, propagation, relabelling and symmetry of the published MAJ/SORT/SUM objects stop at 42 (floor.py and the two independent reruns); the 40-gate object is the result of a combinatorial SAT search on 4-8-gate windows and cannot be obtained by those edits alone. The seed (published/maj15_size48.ckt) is named.
2. IWLS 2024 and 2026, and the provenance of published/ and TABLE_RECORD.md: CRITERION, limited to claim/, could not close p1's IWLS 2023-2026 clause or compare the supplied files with upstream. NOVELTY did: circuit_improvement HEAD 451e420, maj13_size46.ckt and maj15_size48.ckt byte-identical to claim/published/; IWLS 2024 XAIG best 45 (ex46), AIG 52; IWLS 2025 AIG 52; IWLS 2026 AIG-only, no smaller B2/XAIG MAJ_13. Best contest value remains 45. This residual risk is therefore resolved by the panel, not a reason to stop at PROMISING.
3. The listed bar of 45 is weak: published circuits already give a 42-gate MAJ_13 by restriction. The real comparison is 40 < 42. The win is small, and is not claimed to be optimal.

No downgrade. Partial win p1 is met.

status: CONFIRMED_PARTIAL
confirmed_scope: object/maj13_size40.ckt is a 40-gate straight-line program of two-input B2 gates (no constants or unary gates) that computes MAJ_13 = [x1+...+x13 > 13/2] exactly on all 8192 inputs, which is fewer than the listed XAIG bar of 45, the circuit_improvement maj13_size46.ckt (46), the IWLS 2023 best (52, as reported in TABLE_RECORD.md), and the 42-gate floor from restricting the published circuits in published/.
