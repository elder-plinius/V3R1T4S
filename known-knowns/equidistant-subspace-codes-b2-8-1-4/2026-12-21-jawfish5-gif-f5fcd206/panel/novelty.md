# NOVELTY panel report: equidistant-subspace-codes-b2-8-1-4, partial win p1

context: fresh subagent
role: NOVELTY

Claim audited: object/p1_record_76.json is an explicit set of 76 distinct 5-dimensional subspaces of F_2^10 whose pairs all meet in dimension exactly 1, so B_2(10, 1; 5) >= 76. The standing lower bound is 64 (Kurz, arXiv:2112.11766v3, Section 12). This package covers only the p1 cell.

Files read: README.md, object/p1_record_76.json, the-record-we-beat/TABLE_SNAPSHOT.md, panel/gate.md, HOW_WE_FOUND_IT.md, how-we-built-it/BUILD.md, verify-it-yourself/RECEIPTS.md, INDEX.csv. The sha256 of object/p1_record_76.json is f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa, which matches README.md and INDEX.csv.

## 1. Primary source, fetched once each (no retries)

| when (UTC) | URL | result |
|---|---|---|
| 2026-12-21T15:48:21Z | https://arxiv.org/abs/2112.11766 | HTTP 200, 38,689 bytes, sha256 24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6 |
| 2026-12-21T15:48:21Z | https://arxiv.org/html/2112.11766 | HTTP 200, 2,682,444 bytes, sha256 4d04009ba07e138194888b621b65fe8fc2d4b0b02e20d72c248f1f532eecea5d |

- Abs page submission history: "[v1] Wed, 22 Dec 2021 10:07:46 UTC", "[v2] Fri, 22 Dec 2023 13:09:54 UTC", "[v3] Sat, 20 Dec 2025 12:29:32 UTC". The latest version is v3 (20 Dec 2025). There is no v4.
- HTML v3, Section 12 "Equidistant subspace codes": "However, the resulting lower bounds B_2(8,1;4) >= 32 and B_2(10,1;5) >= 64 have not found their way into the literature on equidistant subspace codes."
- The neighbouring cells in the same section are: B_2(9,1;4) >= 64, and "B_2(11,1;5), B_2(12,1;6) >= 64". Section 12 gives no larger value for B_2(10,1;5).
- Both byte hashes match the package's own fetch record in the-record-we-beat/TABLE_SNAPSHOT.md (15:05:14Z and 15:05:15Z), so the page has not changed since then.
- The bank page (known-unknowns/record-tables/equidistant-subspace-codes-b2-8-1-4.md) gives https://arxiv.org/abs/2112.11766 as the status source. It was read successfully.

## 2. Literature and code, last 24 months

arXiv API (https://export.arxiv.org/api/query), about 2026-12-21T15:49Z:
- all:"equidistant subspace": 2 results, arXiv:1507.01728 (2015) and arXiv:1406.6170 (2014).
- all:"equidistant codes" AND all:subspace: 4 results, adding arXiv:2305.08531 (point-line geometries from binary equidistant codes) and arXiv:1308.6231.
- abs:"equidistant" AND abs:"subspace code": 3 results, arXiv:2501.09710, arXiv:2011.02734 and arXiv:1507.01728.
- abs:sunflower AND abs:"subspace codes": 6 results, including arXiv:2605.12232 (2026) and arXiv:2008.06372.
- all:equidistant AND all:subspace: 30 results. The 2025-2026 hits are arXiv:2501.09710 and two papers on equidistant affine subspaces in R^n (arXiv:2608.14837, arXiv:2610.37421), which are about a different problem.

What the recent papers say:
- arXiv:2501.09710v1 (2025-01-16), "On equidistant single-orbit cyclic and quasi-cyclic subspace codes": it proves structural results (only trivial equidistant single-orbit cyclic codes exist, and it studies quasi-cyclic sunflowers). Its HTML gives no bound for B_2(10,1;5). The strings "76" and "64" appear only as the order of a field element and in reference page numbers.
- arXiv:2605.12232 (set-like sunflower-free families) mentions equidistant subspace codes only as related work, with no bound for this cell.
- The papers that cite arXiv:2112.11766 (Semantic Scholar, HTTP 200, 9 citations) include arXiv:2607.07479, arXiv:2606.12934, arXiv:2603.21390, arXiv:2512.16327 and arXiv:2507.09290. arXiv:2607.07479 and arXiv:2603.21390 HTML contain no mention of equidistant codes. None of the titles is about equidistant bounds.
- Boston, "Spaces of constant rank matrices over GF(2)", Electron. J. Linear Algebra 20 (2010), https://journals.uwyo.edu/index.php/ela/article/view/709 (HTTP 200). This is the source of the lifted 64: it gives a 6-dimensional space of 5x5 matrices over GF(2) of constant rank 4. It gives no subspace-code extension beyond that.

Web search for "B_2(10, 1; 5)" equidistant, equidistant subspace codes with lower bounds in 2025-2026, GitHub and Zenodo: only the older papers (2013-2016), Kurz's survey, and constant-dimension subspace-code work came up. No page reported B_2(10, 1; 5) above 64.

GitHub (about 2026-12-21T15:51Z to 15:54Z):
- Repository search "equidistant subspace code", "equidistant subspace codes", "equidistant subspace codes 76", "constant rank matrices equidistant", "subspace codes equidistant" and "equidistant grassmannian": 0 relevant repositories.
- Code search "equidistant subspace": 14 hits. The only ones about this problem are the V3R1T4S target page and its index. The rest are bibliographies or unrelated. Code search p1_record_76 and "B_2(10, 1; 5)": 0 hits.
- Release assets and trees: verifyhash/coding-theory-records (47 releases, latest v1.46.0 at 2026-12-21T14:18:34Z, 91 assets, 1,018 tree entries), verifyhash/record-subspace-code-a2-8-4-4-5005 (v1.0.0), jboisclair1/constant-dimension-codes and Bailera/propelinear-subgroup-codes. No asset or path mentions equidistant codes. These repositories hold constant-dimension or other code records.
- Pull requests across all of GitHub for "equidistant subspace": the only relevant hit is elder-plinius/V3R1T4S PR #1526 (see below).
- Zenodo API: HTTP 403 to a direct request (not retried). A site:zenodo.org web search for equidistant subspace codes found no relevant record. This is a secondary source. The primary status source was read successfully.

## 3. V3R1T4S itself

- TROPHY_CASE.md (local clone at f74d96a, 2026-12-18): no mention of equidistant codes or B_2.
- known-knowns/: no equidistant-subspace-codes folder. The only subspace folder is known-knowns/mixed-dimension-subspace-codes-binary. The upstream main branch known-knowns/ listing (about 15:53Z) also shows only mixed-dimension-subspace-codes-binary. "equidistant" appears only on the open target page and in bank/targets.json.
- Pull requests on elder-plinius/V3R1T4S, all states (about 15:50Z to 15:53Z):
  - "equidistant": 2 hits, #1526 (open) and #371 (closed, a tsunami bank fix).
  - "subspace": 19 hits. Apart from #1526, these are constant-dimension or mixed-dimension subspace-code claims (#1450-#1459, #1494, #1455) or unrelated.
  - "B_2(10, 1; 5)": 1 hit, #1526. "B_2(10,1;5)": 0. p1_record_76: 1 hit, #1526. f5fcd206: 0. equidistant-subspace-codes: 1 hit, #1526.
  - PRs created on or after 2026-12-21: only #1526.
  - Issue search "equidistant": 2 hits, the same #1526 and #371.
- PR #1526 ("Equidistant subspace codes: B_2(8, 1; 4) >= 57 (beats the standing lower bound 40)", open, created 2026-12-21T15:43:35Z) is the sibling main-win PR. Its 26 changed files are all under known-knowns/equidistant-subspace-codes-b2-8-1-4/2026-12-21-jawfish5-gif-58a826a3/, and none is object/p1_record_76.json. Its body says: "Partial win p1, B_2(10, 1; 5) >= 76, is intentionally left out of this PR, per the rule of one object or table cell per claim." Its confirmed scope says it "does not include the bundled p1 object object/p1_record_76.json". So #1526 mentions p1 only to exclude it and does not claim B_2(10, 1; 5).
- The fork jawfish5-gif/V3R1T4S has the branches claim/2026-12-21-jawfish5-gif-58a826a3 and claim/2026-12-21-jawfish5-gif-58a826a3-main. These are this contributor's own main-cell branches, not independent prior art, and no branch for p1 is on the fork.

## 4. Comparison with published objects and trivial edits

Published object for this cell: the lift of Boston's 6-dimensional 5x5 constant-rank-4 space, which gives 64 members and is a linear lifted rank-metric code.

My own structural check of object/p1_record_76.json:
- 76 distinct 5-subspaces. All 2,850 pairs meet in dimension exactly 1.
- The common intersection of all members has dimension 0, so the code is not a sunflower.
- At most 6 members lie in any one hyperplane, and at most 6 members pass through any one nonzero vector.
- The per-member signatures of intersection lines split the code as 1 + 15 + 60. This matches the C_15 : C_4 orbit decomposition in README.md, and it differs from the structure of a linear lifted code.

Trivial-edit analysis:
- Size 76 is not a power of 2, so the code is not itself a linear lifted rank-metric code (those have 2^d members).
- Deletion, relabelling and symmetry (including duality, which maps B_2(10,1;5) to itself) keep or shrink the size, so applied to the published 64 they give at most 64.
- Restriction: the members of a code that lie in one hyperplane. For a neighbouring cell this gives at most the hyperplane count, which is far below 76 for a 64-member code. Enlarging the ambient space by embedding preserves the size, so the published 64 stays 64.
- Shortening or quotient propagation from neighbouring cells (B_2(11,1;5) >= 64, B_2(9,1;4) >= 64) starts from published values of 64 and cannot produce 76 by itself.
- Seeding: HOW_WE_FOUND_IT.md says the 76 came from a C_15 dual-block orbit search (hunt_p1_c15.c), not from extending the lifted 64. Even if it had been seeded from a published code, 76 beats the 64 that those edits give.

Not done: an exhaustive test of how many members are complementary to one fixed 5-space W (the lifted-code signature). It was stopped before finishing and is not needed. The size, the orbit split and the edit analysis above already show the object is not a trivial edit of the published 64.

## 5. Conclusion

The live primary source is still arXiv:2112.11766v3 (20 Dec 2025), which gives B_2(10, 1; 5) >= 64. I found no newer published or posted value above 64 for this cell in arXiv, web search, GitHub repositories, code, releases or release assets, or in V3R1T4S (TROPHY_CASE.md, known-knowns/, and the open and closed pull requests and issues). No PR claims B_2(10, 1; 5). PR #1526 covers only the main cell. 76 > 64 is a strict improvement, not a tie, and the object is not a trivial edit of a published code. Limits: the Zenodo API returned 403 and was not retried. Zenodo is secondary, and a web search of it found nothing relevant.

pass: true
