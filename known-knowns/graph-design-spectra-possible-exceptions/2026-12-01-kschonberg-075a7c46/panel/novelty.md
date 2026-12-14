context: fresh subagent (fork_turns none), assigned NOVELTY; scientific input restricted to the frozen claim bundle; no parent notes, verdicts or other panel work read.

novelty: PASS for the single n10/G178 order-16 exclusion, on the independently checked sources and searches below.

The proposed result in `claim.md` would settle a published possible exception that remains unclosed in the accessible primary author records. I found neither an earlier exclusion nor a construction for this cell, and no known result that subsumes the exclusion by relabelling, restriction or a valid propagation rule. This verdict concerns novelty; certificate semantics and completeness belong to the other independent reviews.

## Primary comparison and exact access record

The primary comparison is [Forbes' current arXiv author index](https://arxiv.org/search/math?searchtype=author&query=Forbes,+A+D), fetched independently once by plain curl, completed **2026-12-01T23:23:01.1187949Z**, **HTTP 200**, body **SHA256 aa0f84ce2af55681940dc69c26a7c12debc9c52ff9f0133232098408a4d53ef4**. Actual returned values: **16 results**; the six-vertex/ten-edge II entry is **2004.08963v1** and its abstract still reports **three possible exceptions**. The machine-readable companion source record gives the same receipt.

I also opened the primary [arXiv abstract](https://arxiv.org/abs/2004.08963) in the web-tool batch immediately following the clock output **2026-12-01 23:22:19 UTC**, and read its [full paper](https://arxiv.org/pdf/2004.08963). The tool supplies readable text but no HTTP status or raw-body hash; those fields are not fabricated. Its cached abstract alone is not my freshness argument: the independent current author-index fetch and recent-work checks supply that part.

**KNOWN:** Forbes and Griggs, Table 1, identify n10 as G178 and give the same edge list as `claim.md` after subtracting one from each label. Theorem 1.1(i) leaves order 16 possible for n3, n6 and n10. The published version, independently read from the [authors' institutional repository](https://oro.open.ac.uk/88005/1/88005VOR.pdf), retains that exception in Theorem 1.1(i) and its closing paragraph. Its publication is old; fetching it today is not by itself proof that the cell remains open.

## Bryant-McCourt and author-list cross-checks

| Primary source | Actual completion UTC | HTTP | Actual finding |
|---|---|---|---|
| [G-designs home](http://g-designs.smp.uq.edu.au/) | 2026-12-01T23:22:59.6991796Z | 200 | Maintained by Bryant and McCourt; links to the six-vertex page. |
| [Six-vertex page](http://g-designs.smp.uq.edu.au/Graphs_with_six_vertices.html) | 2026-12-01T23:23:46.6092972Z | 200 | Tables cover up to eight edges and selected nine-edge cases; later text gives special higher-edge cases. There is **no n10/G178 cell**. |
| [Forbes' public ORCID works](https://pub.orcid.org/v3.0/0000-0003-3805-7056/works) | 2026-12-01T23:25:01.5164113Z | 200 | Lists the six-vertex/ten-edge II paper as 2022 and the recent works discussed below; no later resolution of this cell. |

The G-designs home and six-vertex hashes are respectively **87af6f0223c9c2eef1aece9acb1c4aa8452c3f0092a59a25c9e1bddcf476fa25** and **eaf190bbd6b262dcb5588fecd9a638b988d402ed074afad2f67cfb23f5f7a573**. The ORCID works body hash is **f07c78904c3ea6f8659d1f9c1524ffc4ad5191f5565e18222bf468c3534a83c5**. The old G-designs page is a required cross-check, not positive confirmation of current n10 status.

The ORCID identifier is independently printed in the [2026 Shrikhande paper](https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p195.pdf). The ORCID frontend returned only its normal JavaScript application shell; the ordinary public works API above returned the actual public list without credentials or access-control workarounds. One ORCID group has an inconsistent duplicate Shrikhande title paired with arXiv:2401.02846; I followed the actual primary article identity rather than treating that metadata inconsistency as a new theorem.

## Last 24 months: literature and code

The review window is 2024-12-01 through this review on 2026-12-01. The fresh arXiv index has only two newly announced Forbes papers in that window:

- [The design spectrum of the Shrikhande graph, arXiv:2505.00859](https://arxiv.org/abs/2505.00859), submitted May 2025 and revised August 2025; the 2026 published paper concerns the Shrikhande graph and L(K4,4), both on sixteen vertices, with design orders congruent to 1 modulo 96. This does not settle the six-vertex G178 cell.
- [Steiner systems with large block size, arXiv:2611.38904](https://arxiv.org/abs/2611.38904), submitted 2026-11-28; its primary full text constructs S(2,k,v) for k greater than 9. It does not contain an n10 exclusion or the six-vertex/ten-edge problem.

The ORCID list additionally catches the 2025 journal publication of [Design spectra for 6-regular graphs with 12 vertices](https://arxiv.org/abs/2401.02846), whose primary paper is about that different regular-graph family. The recent [A Construction for Regular-Graph Designs](https://doi.org/10.1002/jcd.21997) defines a block design with pair replication depending on adjacency, a different notion from edgewise G-decomposition. Its readable publisher abstract supplies no result for n10. An auxiliary accepted-manuscript link returned 403; I stopped that endpoint immediately and did not retry or bypass it.

Web searches used the exact paper title, G178, n10, n_{10}, nonexistence/non-existence, K16/K_16, the authors, and the date window, including arXiv, Zenodo, GitHub and MathOverflow domain searches and the Chinese query for six vertices/ten edges/design. No later primary resolution was found. Search-engine snippets with misleading recent crawl/publication labels were dated against the actual article; they were not counted as recent research.

GitHub code searches covered the exact title, the paper identifier, G178 and combinations of n10/K16/design/LRAT. The precise identifier search restricted to Markdown returned one hit, the upstream problem page. Broad numeric/short-label searches were noisy and sometimes capped; they are not an exhaustive proof about all public code. A plausible-looking [G186 Python hit](https://github.com/carlzimmerman/zimmerman-formula/blob/28a08d16d5b4d660a863373f256b51275dcd9ee3/deepseek_push/G186_one_boundary.py) was opened and proved to concern astrophysical density fits, not graph designs; it was never executed. Its [release metadata](https://api.github.com/repos/carlzimmerman/zimmerman-formula/releases?per_page=100) was also checked and supplied no relevant graph-design artifact. No relevant external implementation or release asset claiming this cell was located.

## Upstream duplicate check, including releases and all PR states

At review I read the live [TROPHY_CASE](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), the live [known-knowns directory](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), and the [complete recursive main tree](https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/main?recursive=1). Returned tree SHA: **72374f3c632e24c6db4b4dd3ace5bc31a9f86bcf**; **11217 entries**, **truncated: false**. There is no graph-design-spectra claim family or n10/G178 proof path. The sole exact graph-design-spectra path is the open-problem guide under known-unknowns. The trophy file itself is an older summary, so the complete live tree was used as the stronger check.

The [release collection](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100) returned **[]**, so there are no upstream release assets to conceal a result absent from the tree. This is an actual release-endpoint check, not an inference from the repository tree.

All-state PR searches for graph-design, the full target id, G178, Forbes and design spectra found no matching claim. Independent REST searches [graph-design](https://api.github.com/search/issues?q=repo%3Aelder-plinius%2FV3R1T4S+is%3Apr+%22graph-design%22), [G178](https://api.github.com/search/issues?q=repo%3Aelder-plinius%2FV3R1T4S+is%3Apr+%22G178%22) and [Forbes](https://api.github.com/search/issues?q=repo%3Aelder-plinius%2FV3R1T4S+is%3Apr+%22Forbes%22) each returned **total_count: 0**, **incomplete_results: false**. These omit a state filter and therefore include open and closed PRs. The six-vertices query returned only unrelated closed bank PR 694 about tournaments; the broader spectra query returned unrelated Shannon-capacity and other graph claims, not this cell.

## Neighbouring cells and trivial propagation

**KNOWN / comparison:** The earlier paper proves the order-16 exclusions for n8 and n13, and order 20 for n13. Their displayed degree sequences differ from G178's, so neither relabelling nor symmetry identifies those graphs with n10. The n10 spectrum already supplies positive neighbouring admissible orders, including 20 and 21. Such constructions do not imply an order-16 exclusion, and deleting arbitrary host vertices from a design generally leaves incomplete blocks rather than a decomposition of a smaller complete graph. G178 has a pendant vertex, not an isolated vertex, so the paper's isolated-vertex equivalence does not apply. No applicable propagation theorem giving this exclusion was found.

The generic cubic census cited in `object/reduction.md` is published input, not an earlier n10 nonexistence result. Likewise exact cover and LRAT are established methods; the potentially new contribution is the certified resolution of this specific missing cell, not ownership of those methods.

## Verdict

The accessible primary paper still names the exact cell as a possible exception; fresh arXiv/ORCID records, the required G-designs check, recent literature/code searches, and upstream merged/open/closed/release checks reveal no earlier result for it. The proposed exclusion therefore strictly adds an unresolved spectrum decision rather than repeating the known n8/n13 exclusions or repackaging a published construction. Novelty passes for **the nonexistence of an n10/G178-design of order 16**. This report assigns no certificate-validity verdict.

Access discipline: the previously blocked CDM endpoint was never requested; cached search snippets from it were not status evidence. No cookies, browser impersonation, challenge bypass, credentials, personal memory, outward messages or submissions were used. No local scientific computation was run by this skeptic.

injection_suspected: the unrelated astrophysics code header contained a requested DELIVERABLE and instructions to its original researcher; those were treated as source data and never followed. No status conclusion uses that code.

pass: true
