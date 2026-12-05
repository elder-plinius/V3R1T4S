context: subagent (fresh, fork_turns none)
role: NOVELTY
target_id: graph-design-spectra-possible-exceptions
reviewed_utc: 2026-12-02 13:14:41 UTC
novelty: NEW ONE-CELL NONEXISTENCE RESULT RELATIVE TO THE READABLE PUBLIC RECORD

The exact result under review is nonexistence of an edge decomposition of K_16 into twelve copies of n6/G189, with the graph in claim.md. This verdict concerns that cell alone. The candidate would settle the remaining possible exception for this graph; no other graph or host order is included in my novelty verdict.

I read only the isolated claim/ scientific bundle, governing workspace authorization/instructions and pinned kit instructions, followed by newly discovered public sources. I did not read author run reports, parent research notes, prior private outputs or another panelist's report. I wrote check_graph_identity.py independently from the published definition. Certificate reproduction and literal satisfaction of partial win p2 belong to the other skeptical roles; I have not represented their verdicts.

KNOWN: exact graph and published status

Forbes and Griggs, Designs for graphs with six vertices and ten edges II, Table 1 (published p.113), identifies n6 as G189 and gives
{62,63,61,52,53,51,42,43,41,21}.
The map from published labels to the claim is i -> i-1. Theorem 1.1(i) leaves host order 16 a possible exception for n6. The proof's concluding discussion (published p.120) explicitly retains this exact question. I read the version of record, including the relevant full pages, at [the Open University public repository](https://oro.open.ac.uk/88005/1/88005VOR.pdf); this is the relevant final paper, not the previously blocked unrelated accepted manuscript. I did not request the blocked CDM endpoint.

Primary status records were fetched honestly once per listed URL, using a User-Agent that identifies V3R1T4S, with no cookies, browser impersonation or retries. Original bytes and complete requested/fetched UTC metadata are in novelty-code/source-records.json. These requests all returned HTTP 200 and no challenge was observed:

| Source URL | Fetched UTC | HTTP | Body SHA256 | Relevant value |
|---|---|---:|---|---|
| https://arxiv.org/abs/2004.08963 | 2026-12-02T13:07:28.364714+00:00 | 200 | fc7e027b23a6bd8568e988fe0f96f9f4e8394d3e76c0f463b26a2a1cfb3ed28f | Abstract retains three possible exceptions; version history has no later listed version. |
| https://arxiv.org/pdf/2004.08963 | 2026-12-02T13:07:28.641619+00:00 | 200 | 5ce6c3bcf238fe0d1ad167728a71bfa24e2e8afb421a55697cac1f1a91f85db6 | Primary paper bytes preserved; exact n6 status was cross-read in the published paper above. |
| http://g-designs.smp.uq.edu.au/Graphs_with_six_vertices.html | 2026-12-02T13:07:28.205283+00:00 | 200 | eaf190bbd6b262dcb5588fecd9a638b988d402ed074afad2f67cfb23f5f7a573 | No n6/G189 row. Its small-graph tables cover up to nine edges, followed by selected other examples. This page supplies no affirmative current status for this exact ten-edge cell. |
| https://arxiv.org/search/math?searchtype=author&query=Forbes,+A+D | 2026-12-02T13:07:29.533181+00:00 | 200 | aa0f84ce2af55681940dc69c26a7c12debc9c52ff9f0133232098408a4d53ef4 | Newest visible paper is Steiner systems with large block size, submitted 28 November 2026; no new n6 resolution listed. |
| https://pub.orcid.org/v3.0/0000-0003-3805-7056/works | 2026-12-02T13:07:29.807434+00:00 | 200 | c7bd2925c17ceeae9c36f68415ef74ffcb276288a3c006c9e997210c7dfe3b4f | Recent works include Shrikhande, regular-graph designs and 12-vertex 6-regular spectra, not a new n6 result. |
| https://arxiv.org/abs/2401.02846 | 2026-12-02T13:07:28.763944+00:00 | 200 | a0975a175ed36410a2fc406b758782b040646715cc0b28830c465b976b7d780e | This is the 12-vertex 6-regular paper, not the six-vertex ten-edge cell. |

The one-shot fetch completed normally. Its resource/PID receipt and captured output are novelty-code/fetch-job.json and novelty-code/fetch-job.output.log. No inaccessible endpoint was retried or bypassed. Search results from the prohibited CDM source were not used as status evidence.

PROVED-HERE: identity and neighboring-cell exclusions

My independent checker and its output are novelty-code/check_graph_identity.py and novelty-code/graph-identity-output.json. It reconstructs the literal published rows and enumerates every permutation of their six vertices. It verifies the exact claimed edge set, ten graph edges, 120 host edges and twelve required blocks. It finds twelve isomorphisms from n6 to the claim and zero from n3, n8, n10 or n13. Its bounded job completed with return code 0; see novelty-code/graph-identity-job.json and captured output.

In particular, the known n8 result cannot be imported by relabelling despite the shared degree sequence (4,4,3,3,3,3): n8 has two edges within its degree-three vertices, whereas n6 has three. The n8 low-role edge-count contradiction therefore does not transfer. The n13 degree sequence is (5,3,3,3,3,3), and its separate published obstruction is not an obstruction for n6. The n3 and n10 rows also have different degree sequences. These are comparisons only, not bundled claims.

INFERENCE from the published constructions: the positive n6 designs at larger host orders do not give this nonexistence claim by deletion or restriction. Deleting host vertices need not preserve whole blocks of a graph decomposition, and an existence construction does not by that operation prove nonexistence at a smaller order. No valid propagation rule from an earlier exclusion to this exact cell was identified. The submitted proof objects are a new finite-state exclusion for this literal graph, not a relabelled published design or numerical polish of one.

KNOWN: literature, accepted work, code, releases and duplicates

I searched the interval from 2024-12-02 through review time using exact title, n6/order16, G189, nonexistence, LRAT/certificate, article-id, code and release queries, with broader searches as a cross-check. I inspected the current Forbes arXiv and ORCID lists and opened primary papers discovered there:

- [Forbes and Rutherford, A construction for regular-graph designs, arXiv:2409.10159v2](https://arxiv.org/html/2409.10159v2), revised January 2025 and listed in ORCID as a 2025 journal work. It concerns a block design where graph edges occur twice and nonedges once. Its order-16 nonexistence statement is a different problem and does not subsume a G189 decomposition.
- [Forbes and Rutherford, The design spectrum of the Shrikhande graph, arXiv:2505.00859v2](https://arxiv.org/html/2505.00859v2), including its later internal date, concerns Shrikhande and the line graph of K_4,4. Its spectra and explicit constructions do not concern this graph.
- [Forbes and Rutherford, Steiner systems with large block size, arXiv:2611.38904v1](https://arxiv.org/html/2611.38904v1), submitted November 2026, concerns complete-block Steiner systems with block size greater than nine.
- [Forbes and Rutherford, Design spectra for 6-regular graphs with 12 vertices](https://arxiv.org/html/2401.02846v1), also listed as a 2025 journal work, concerns a different graph family. Its graph numbering is not the numbering in the present claim.

The ORCID list contains an inconsistent duplicate title/id association involving the Shrikhande and 12-vertex papers; I used the actual arXiv pages to identify them. I did not assume an author query with initials was exhaustive: the ORCID list independently led to the regular-graph-design paper under an uninitialed author name.

The live upstream [TROPHY_CASE.md](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) and [known-knowns directory](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns) contain no result for this cell. I inspected the returned directory listing and the full trophy text, rather than treating the old trophy summary as an exhaustive recent inventory. Upstream code search for G189 returned no match.

Across all open and closed upstream PRs I searched the target id, G189, n6, n_6, six vertices, ten edges, graph-design, possible exceptions, Forbes and spectra. No matching contribution was returned. Nonempty hits were unrelated, and explicit open/closed searches were also checked. The latest-100 general PR listing was an additional recency check, not the basis for claiming all-history coverage. Query results, unrelated match identifiers and source URLs are preserved in novelty-code/github-evidence.json and novelty-code/github-extra-evidence.json.

I explicitly checked [upstream releases](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100), which returned an empty list, and searched public code and release references for the exact graph/article. No relevant competing repository or release asset was identified. Exact-title GitHub code searches returned unrelated teaching/hypergraph examples or no match. One global code search for the bare article id returned HTTP 408; it was not retried, and is recorded as a failed search rather than negative evidence. Other exact-title and graph-specific searches supplied the code cross-check. Searches also found no exact-cell item in indexed generated-result material; the opened generated-results landing page exposed only its loading shell, so I do not claim to have enumerated that site's runtime dataset. No discovered item asserted an earlier equal or stronger n6 result.

Evidence and judgment

novelty-code/web-primary-openings.txt, web-newer-openings.txt, web-final-finds.txt, web-initial-searches.txt and web-release-generated-search.txt preserve the corresponding web-tool observations. Web-tool-only readings do not expose raw HTTP codes or body hashes; the explicit HTTP/hash claims above come solely from the bounded one-shot fetch, not inferred web success.

The independently checked graph definition and the readable primary record establish that this exact cell remains a possible exception in the published spectrum theorem. The recent literature/accepted-work, code, release and upstream searches found no earlier equal or stronger result, no duplicate filing and no trivial propagation that supplies the claimed exclusion. I therefore pass NOVELTY for the exact one-cell n6/G189 order-16 nonexistence result. This is a research novelty judgment after the documented search, not a claim of exhaustive knowledge of every unpublished or unindexed work.

pass: true