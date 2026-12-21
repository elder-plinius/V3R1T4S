# NOVELTY panel report: equidistant-subspace-codes-b2-8-1-4

context: fresh subagent

Claim audited: object/best_record_57.json gives B_2(8, 1; 4) >= 57 (standing lower bound 40), and object/p1_record_76.json gives B_2(10, 1; 5) >= 76 (standing lower bound 64).

Files read: README.md, object/best_record_57.json, object/p1_record_76.json, the-record-we-beat/TABLE_SNAPSHOT.md, panel/gate.md, HOW_WE_FOUND_IT.md, how-we-built-it/controls/best_code_40.json, how-we-built-it/controls/kurz_lifted_32.json. Object sha256 values match README.md: 58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332 (57) and f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa (76).

## 1. Primary source, fetched once each (no retries)

| when (UTC) | URL | result |
|---|---|---|
| 2026-12-21T15:23:47Z | https://arxiv.org/abs/2112.11766 | HTTP 200; last-modified Mon, 24 Aug 2026 18:38:26 GMT; date Mon, 21 Dec 2026 15:23:47 GMT |
| 2026-12-21T15:23:47Z | https://arxiv.org/html/2112.11766 | HTTP 200; last-modified Mon, 24 Aug 2026 18:38:26 GMT |
| 2026-12-21T15:23:48Z | https://subspacecodes.uni-bayreuth.de/ | no response (curl error 35, "Send failure: Broken pipe", HTTP 000) |

- Abs page submission history: "[v1] Wed, 22 Dec 2021 10:07:46 UTC", "[v2] Fri, 22 Dec 2023 13:09:54 UTC", "[v3] Sat, 20 Dec 2025 12:29:32 UTC". Latest version is v3 (20 Dec 2025); no v4.
- HTML, Section 12 "Equidistant subspace codes": "By a computer search up to 8 additional codewords can be found easily, so that B_2(8,1;4) >= 40." Question 12.1: "Determine the exact value of B_2(8,1;4)." Also: "the resulting lower bounds B_2(8,1;4) >= 32 and B_2(10,1;5) >= 64 have not found their way into the literature on equidistant subspace codes." Neighbouring cell in the same section: "which shows B_2(9,1;4) >= 64".
- The Bayreuth online tables could not be reached (above). A search-engine snapshot of http://subspacecodes.uni-bayreuth.de/table/2/8/normal/ shows that those tables list A_2(8,d;k), the constant-dimension codes by minimum distance, not the equidistant quantity B_2(n,t;k). The bank page names https://arxiv.org/abs/2112.11766 as the status source, and that page was read successfully, so this is not a pending status check.

## 2. Literature and code, last 24 months and earlier

arXiv API (https://export.arxiv.org/api/query), 2026-12-21T15:24:42Z to 15:25:30Z:
- all:"equidistant subspace": 2 results, arXiv:1507.01728 (Gorla, Ravagnani, 2015) and arXiv:1406.6170 (Raviv, Etzion, 2014).
- abs:"subspace codes" AND abs:equidistant: 3 results, adding arXiv:2501.09710v1 (2025-01-16, Mahak, Bhaintwal, "On equidistant single-orbit cyclic and quasi-cyclic subspace codes") and arXiv:2011.02734 (flag codes).
- all:"B_2(8,1;4)": 0 results. au:Kurz, au:Boston, au:Honold, au:Kiermaier AND abs:equidistant: 0 each. au:Etzion / au:Raviv AND abs:equidistant: only the 2013 and 2014 papers above.
- ti:"subspace codes" AND au:Kurz: 11 results; the newest is arXiv:2112.11766v3 (updated 2025-12-20).

arXiv:2501.09710 HTML (fetched 2026-12-21T15:25:38Z, HTTP 200): it proves structural results on single-orbit cyclic and quasi-cyclic equidistant codes (only trivial equidistant single-orbit cyclic codes exist; quasi-cyclic sunflowers). It gives no value for B_2(8,1;4) or B_2(10,1;5); the strings 57, 40, 76 and 64 occur only inside field-element exponents, page counts and references.

Semantic Scholar citations of arXiv:2112.11766 (2026-12-21T15:27:37Z, HTTP 200): 9 citing papers. From 2025-2026: 2607.07479 "Combinatorial constructions of Schubert subspace codes" (2026-07-08), 2606.12934 "On perfect flag-rank metric codes" (2026-06-11), 2603.21390 "Structural Redundancy in Subspace Network Coding via Atomic Decompositions" (2026-03-22), 2512.16327 (2025-12-18), 2507.09290 "Asymptotically optimal cyclic subspace codes" (2025-07-12), and "New constant dimension subspace codes via generalized coset construction" (2025-04-03). arXiv:2607.07479 HTML (fetched 2026-12-21T15:28:33Z) does not mention equidistant codes at all. None of the titles concerns equidistant bounds.

Boston, "Spaces of constant rank matrices over GF(2)", Electron. J. Linear Algebra 20 (2010), https://journals.uwyo.edu/index.php/ela/article/download/709/709 (fetched 2026-12-21T15:29:02Z, HTTP 200): gives the 5-dimensional 4x4 and 6-dimensional 5x5 constant-rank spaces. These are the sources of the lifted 32 and 64, and the paper makes no subspace-code extension beyond them.

Web search (2026-12-21, about 15:26Z to 15:30Z) for equidistant subspace codes, B_2(8,1;4), "B_2(8, 1; 4) >= 57", GitHub, Zenodo, MathOverflow and 2026 updates returned only the older papers (2013-2016), Kurz's survey, and constant-dimension or mixed-dimension code records. No page reported a value above 40 for B_2(8,1;4) or above 64 for B_2(10,1;5).

GitHub repository search (2026-12-21T15:26:11Z and 15:29:42Z): "equidistant subspace codes", "equidistant subspace code", "equidistant-subspace", "subspace code equidistant" and "grassmannian equidistant" each returned 0 relevant repositories. Release assets and trees checked (2026-12-21T15:27Z to 15:30Z):
- verifyhash/coding-theory-records: 47 releases, v1.0.0 to v1.46.0 (latest 2026-12-21T14:18:34Z); none is about subspace or equidistant codes, and no tree path contains "equidist" or "subspace".
- verifyhash/record-subspace-code-a2-8-4-4-5005: release v1.0.0 (2026-12-13T09:47:50Z), a constant-dimension code A_2(8,4;4) >= 5,005; not equidistant.
- jboisclair1/constant-dimension-codes: no releases; tree holds A_3_7_4_3_6999.txt and README.md; nothing equidistant.
- Bailera/propelinear-subgroup-codes: release v1.0.0 (2026-12-11T09:11:54Z); constant-dimension generalisation; no equidistant paths.
- GitHub issue/PR search across all of GitHub for "equidistant subspace" (15:29Z): 81 loose matches, none about equidistant subspace-code bounds.

Zenodo: the API and record pages returned HTTP 403 to direct requests (2026-12-21T15:27:18Z and 15:29:53Z). A web-search hit, https://zenodo.org/records/25173544 ("New lower bounds and exact values for subspace codes, permutation codes and difference triangle sets, and upper bounds for non-binary codes", C. Vander Galien, 14 Dec 2026, v1.4), was read through a web fetcher. It covers mixed-dimension A_2(8,3) >= 6,412 and constant-dimension lifts A_2(12/17/18/19,4;4), with no equidistant result. A site:zenodo.org search for equidistant subspace codes found nothing relevant. MathOverflow/Math StackExchange API returned empty replies, and web search found no forum post with newer bounds.

## 3. V3R1T4S itself

- TROPHY_CASE.md in the local clone (origin/main f74d96a): 0 mentions of "equidistant".
- known-knowns/: 98 target folders; none is equidistant. The only subspace folder is known-knowns/mixed-dimension-subspace-codes-binary. "equidistant" appears only in the open target page known-unknowns/record-tables/equidistant-subspace-codes-b2-8-1-4.md and in bank/targets.json.
- Pull requests on elder-plinius/V3R1T4S, all states: all 1,465 PRs (pages 1-15, highest number #1525, newest created 2026-12-20T23:22:43Z) were listed at about 2026-12-21T15:26Z and scanned in title, body and head branch for "equidist", "b_2(", "8, 1; 4", "8,1;4" and "58a826a3". The only matches were incidental ("equidistribution", "azimuthal-equidistant"). Issue search at 2026-12-21T15:26:38Z and again at 15:34:22Z: "equidistant" gave 0 open and 1 closed PR (#371, a tsunami bank fix); "equidistant-subspace-codes-b2-8-1-4" gave 0. The subspace PRs (#1450-#1459, #1494, #1455) are constant-dimension or mixed-dimension claims. The claim branch claim/2026-12-21-jawfish5-gif-58a826a3 exists only on the fork jawfish5-gif/V3R1T4S (f656fbcd) and has no PR.

## 4. Comparison with published objects and trivial edits

Published objects for these cells: the lifted Boston 4x4 code (32 members in F_2^8), Kurz's computer extension of lifted codes (40), and the lifted Boston 5x5 code (64 members in F_2^10). I rebuilt the lifted codes from the bases printed by Boston and Kurz and checked them:
- Lifted Boston 4x4: 32 members, equidistant with intersection dimension 1; at most 8 members lie in any one hyperplane, and at most 8 pass through any one nonzero vector.
- Lifted Kurz 4x5 (B_2(9,1;4) >= 64): at most 8 members in any one hyperplane.
- Lifted Boston 5x5 (B_2(10,1;5) >= 64): at most 8 members in any one hyperplane.

Edit analysis:
- Deletion, relabelling and symmetry (including duality, which maps B_2(8,1;4) and B_2(10,1;5) to themselves) keep or shrink the size, so they give at most 40 and 64.
- Restriction to a hyperplane: the members of a neighbouring code B_2(9,1;4) that lie inside one hyperplane form a code for B_2(8,1;4). For the published 64-member lifted code that is at most 8. The same holds for shortening B_2(10,1;5) to B_2(9,1;5).
- Shortening by a quotient F_2^9 -> F_2^8 of the published 64-member B_2(9,1;4) code, over all 511 choices of the quotient point: the largest subset of the images that is equidistant with intersection dimension exactly 1 has 17 members.
- Lifting or extending the published lifted codes: the package's own controls report that exact extension of lifted codes reached 36, and sampled lifted starts with extension and local search reached 40 but no more.
- Seeding: object/best_record_57.json shares 0 members with controls/kurz_lifted_32.json and 0 with controls/best_code_40.json (checked up to the row-reduced basis). HOW_WE_FOUND_IT.md says the 57 came from a C_7 orbit search after the lifted route stalled at 40. In any case, 57 beats the 40 that lifted codes plus extension give.
- Propagation from the p1 cell: shortening B_2(10,1;5) by one dimension lands in B_2(9,1;5), not in B_2(8,1;4), so 76 does not bear on the main cell.

Structure of the claimed objects (my own computation): the 57-member code is not a sunflower (common intersection dimension 0), at most 8 of its members lie in one hyperplane and at most 9 pass through one vector. The 76-member code is not a sunflower either (common intersection 0), with maxima 6 and 6.

## 5. Conclusion

The live primary source is still arXiv:2112.11766v3 (20 Dec 2025), with B_2(8,1;4) >= 40 and B_2(10,1;5) >= 64. No newer published or posted value was found in arXiv, web, GitHub (including releases), Zenodo or V3R1T4S (trophy case, known-knowns, all open and closed PRs). 57 > 40 and 76 > 64 are strict improvements, not ties, and neither object comes from trivial edits of a published object. Limits: the Bayreuth tables and direct Zenodo requests could not be reached; the Bayreuth tables track a different quantity, and the one relevant Zenodo record found by search was read and is not equidistant.

pass: true
