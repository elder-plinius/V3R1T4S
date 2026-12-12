# Novelty review — whirlwind-linear-layer-xor-records, cell Whirlwind M1 (claim: 158 gates)

context: fresh independent subagent reviewer (knowledgeWork), started with only a copy of claim/ and the NOVELTY role brief from PANEL_HANDOFF.md; did not read REPORT.md, LOG.md, attempts/, dossiers/, outbox/, the sibling run, the M0 package or other panel files

## Primary table (one fetch each, no retries)
- https://tosc.iacr.org/index.php/ToSC/article/view/13012 — fetched 2026-11-28T21:10:33Z (22:10 CET), HTTP 200, sha256 5a01646a18ac6470305247a9a5b354bc5f4b699de286e91cb59a55dceaa3df7d. Landing page (abstract) only; it states M0 = 159 and gives no M1 number.
- https://tosc.iacr.org/index.php/ToSC/article/download/13012/12590 (the final ToSC PDF, "Final version: 2026-06-02") — fetched 2026-11-28T21:13:14Z (22:13 CET), HTTP 200 application/pdf, sha256 b35ed346d291698e4756f32644457352060995805e98045970b5cea7a631ded9. Table 4 row: "Whirlwind M1 [BNN+10] 32 | 180 | 190 | 181 | 169*" (g-XOR LXZZ21 180; s-XOR XZL+20 190, YWS+24 181, Ours 169, * = state of the art). The arXiv copy 2511.18226 (fetched 21:10:39Z) has the same row.
- Published value for the cell: 169.

## Other sources checked (last 24 months)
- ePrint 2026/2520 / ToSC (DOI 10.46586/tosc.anjbhe8nm2-x, published 2026-10-30), Huang, Sun, Wu and Chen: its Table 5 gives Whirlwind M1 g-XOR 170 (the matrix has total weight 568, the same as data/Whirlwind_M1.txt). This is higher than 169.
- NIST Circuit Complexity list (fetched 21:11Z): WhirlwindM1 190 external, 187 repo.
- DerryAlex/circulant_synth: the only branch is main at 73ff050 (last push 2026-05-17T12:09Z). The repo has no releases, no tags and no PRs. I re-fetched results/size/Whirlwind_M1.txt myself and parsed every (src,dst) pair as x_dst ^= x_src: 169 ops, and the outputs equal the rows of the independently fetched Whirlwind_M1.txt up to an output permutation (free wire renaming). That confirms the 169 bar and that claim/published/repo_M1_169.slp is that sequence.
- Web search (Wizwand and SOTA2 trackers, ToSC, arXiv, ePrint search "whirlwind", GitHub code and repo search) turned up no M1 value below 169 in any model.
- elder-plinius/V3R1T4S: TROPHY_CASE.md has no Whirlwind or XOR entry. known-knowns/ has no Whirlwind path; the only Whirlwind file is known-unknowns/algorithms/whirlwind-linear-layer-xor-records.md, which says "open as of 2026-11-16" with a 169 bar for M1. I listed all 1227 PRs, open and closed: only #706 (closed, the bank entry itself) mentions Whirlwind. Issue search finds only #706. The repo has no releases.

## Metric
The bank counts two-input XOR gates with free fan-out, and in-place sequences count one gate per step. So s-XOR 169 and g-XOR 170 are both comparable, and the lower one, 169, is the bar. The claimed object is a g-XOR SLP. My own checker (written from the bank definition, run against a freshly fetched matrix with sha256 d638403f… identical to data/Whirlwind_M1.txt) gives object/Whirlwind_M1_158.slp: 158 gates, matches M1 = True, matches M0 = False (negative control). published/repo_M1_169.slp: 169, True.

## Trivial-edit / seed comparison
- Seed named: yes. claim/CLAIM.md says the object was seeded from the published 169-gate Xu–Sun sequence.
- Deletion and dead code: the 169 SLP has 169 live gates and 169 distinct non-input vectors, so deletion and deduplication save nothing.
- Local polish: greedy single-vector deletion on the 169 vector set (inputs fixed, outputs kept, reorder allowed; 30 random orders) never went below 169.
- Relabelling and symmetry do not change the gate count.
- Neighbouring cell: M0 cannot transfer by permutation or transpose. M0 has total weight 520 and M1 has 568, and permutation or transpose would preserve weight. Any composition with the published 159-gate M0 costs at least 159, which is more than 158.
- Structure: the 158 object shares only 86 of its 158 gate vectors with the seed, and 72 are new. No single gate of the 158 object can be dropped.
- Conclusion: trivial edits of the seed give 169. The object's 158 beats that by 11 gates and beats everything published (169 s-XOR, 170 g-XOR, NIST 187/190).

## Caveats (adversarial)
- Absence of evidence: preprints, theses or code outside indexed search could hold a lower M1 count. I found none.
- The claim folder relies on a third-party code sequence for the 169 circuit because the paper does not print it. That only affects the bar, which the paper's Table 4 states independently.
- This review does not judge reproducibility or the criterion beyond the metric check (other roles).

verdict: novel. 158 < 169 (best published M1, ToSC 2026(2) Table 4); no published, released or PR'd count of 158 or less was found; the object is not a trivial edit of the seed.
pass: true
