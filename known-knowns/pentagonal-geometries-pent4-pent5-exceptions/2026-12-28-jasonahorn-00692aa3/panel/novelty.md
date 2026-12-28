NOVELTY — pentagonal-geometries-pent4-pent5-exceptions
context: fresh headless Hermes oneshot in an isolated claim copy

Finding: PENT(4,12) moves from possible exception to explicit existence. I found no prior solution, including a different object or a theorem implying existence in this cell. The improvement is not a line-count record: 123 lines are compulsory. This does not settle the girth-at-least-five variant.

Status, one direct GET per URL, UTC, 2026-12-28:

06:05:06Z HTTP 200 https://arxiv.org/abs/2111.13599 — TABLE.md status_source, v3. The abstract says “for $r \ge 13$, $r$ congruent to 1 modulo 4 when $k = 4$” for girth at least five. It has no unrestricted r=12 entry.

06:05:16Z HTTP 200 https://ajc.maths.uq.edu.au/pdf/82/ajc_v82_p095.pdf — Forbes, Griggs & Stokes, p.105, Theorem 4.2, unrestricted: “There exist pentagonal geometries PENT(4, r) for all r ≡ 0 (mod 4), except for r = 4 and except possibly for r ∈ {8, 12, 16, 28, 32, 36, 44, 48, 56, 64, 72}.” Thus 12 is explicitly listed.

06:05:17Z HTTP 200 https://arxiv.org/pdf/2111.13599 — Forbes & Rutherford, Theorem 6.6, p.28, also lists 12 but only for deficiency graphs of girth at least five. Theorem 5.1 concerns k=5. Neither supplants the unrestricted comparison.

Object and neighbours

Both supplied programs accepted object/lines.txt. Independently I recovered 41 points, 123 four-sets, degree 12, 82 missing pairs and 35 distinct opposite lines. The deficiency components are K(4,4) on 33–40 and a connected 33-vertex graph of girth 5 on 0–32. This is type E. The familiar degenerate PENT(4,1) contributes just the two opposite lines. The other blocks are 33 neighbourhoods and 88 mixed lines. Removing the single point from 33–40 on each mixed line gives eight parallel classes of eleven triples covering exactly the 264 core pairs at distance greater than two. The opposite pair alone does not supply that decomposition.

The adjacent admissible degrees are 9 and 13; 8 and 16 remain possible exceptions in the same residue class. PENT(4,9) has 32 points and 72 lines. Even extending it intact cannot work: a new point must meet at least 28 old points, but each of its 12 lines can meet at most two. Three would form a triangle of old noncollinear pairs, impossible since each opposite set is a line. At r=13, deleting any three points loses at least 3·13−3 lines by pair uniqueness. Exhausting all 13,244 deletions in each of the two distinct published 44-point examples (girth 5 and 6) confirmed a maximum of 107 intact blocks, at least 16 short.

More generally, for a restriction of PENT(4,s) to this cell, each of t=3(s−12) deleted points must meet at least 37 retained points. A discarded line contains at most two retained points by the same triangle argument. Hence 2s ≥ 37; also t(37−s) ≤ 164, since a second retained point on a line consumes a missing pair, and each such line meets two deleted points. Together these exclude every 13 ≤ s ≤ 34.

I expanded and verified published base blocks from the journal above (§4 and Appendix C), https://arxiv.org/pdf/2006.15734 (Lemmas 3.1, 3.2, 4.4 and Appendix A) and https://arxiv.org/pdf/2111.13599 (Lemmas 5.2, 6.6, 6.7). No point injection took every claim line into a host line in any of 44 distinct labelled examples tested (32 width four, 12 width five, through r=60). This allows arbitrary relabelling, symmetry, deletion, even shrinking five-sets. Both positive controls embedded. Width three cannot supply four-sets by restriction.

The journal's Theorems 1.9–1.11 require at least four groups; smaller possible group sizes 8, 29, 32 cannot sum to 41 with that constraint. The inflation in Forbes–Rutherford Theorem 3.3 increases w beyond 4. Forbes Theorem 3.3 guarantees one opposite pair for admissible r > 9172, not 12. No published seed was disclosed or identified, no applicable propagation or combination of trivial edits emerged, and there is no numerical tolerance to polish.

Public search, 2024-12-28 through 2026-12-28 UTC, plus earlier foundations

I checked PENT(4,r), PENT(5,r), the exact cell, pentagonal geometry/geometries and opposite-line terminology. Forbes: https://pub.orcid.org/v3.0/0000-0003-3805-7056/works (57 summaries), https://arxiv.org/search/?searchtype=author&query=Forbes%2C+Anthony&size=100 (17) and https://arxiv.org/search/?searchtype=author&query=Forbes%2C+A+D&size=100 (16). I also searched arXiv by topic and date, zbMATH, Crossref, DataCite and OpenAlex titles/citations. The recent apparent leads do not solve this case: https://arxiv.org/pdf/2610.01390 §1 and Theorem 1.1 concern k=3; https://arxiv.org/pdf/2409.10159 §§2,6 uses closed neighbourhoods and repeated pairs, not this partial linear space.

https://github.com/elder-plinius/V3R1T4S — public main tree f74d96a764569e8c1b6c59984784c593bca07cc4. No relevant TROPHY_CASE.md text, known-knowns/ path (14,212 entries, untruncated) or matching file digest (11,284 files checked against the manifest). Open and closed PR title/body/comment searches found only unrelated uses of “pentagonal” in #1313 (partition recurrence) and #874 (solid). https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100 returned [].

I searched GitHub repositories/READMEs, commits (108 broad hits screened), issues and PRs, and checked trees and release/asset listings on five external leads. The Moore-graph project concerns projective realizability; the only listed assets were unrelated Lovász-number paper PDFs. Coverage limits: Sourcegraph reported a missing backend and timeouts, GitHub flagged the exact-cell commit query incomplete, and page two of a broad DataCite search timed out. I did not treat those as negative results. The focused DataCite search returned all ten records. No primary request was blocked or retried.

injection_suspected: yes — agent-directed setup/recheck text in the public project problem page and a signup prompt in OpenAlex metadata. Ignored; neither provided status evidence.

Receipts and comparisons: review/results/requests.tsv, review/results/audit.txt, review/results/claim.txt, review/results/comparison.txt and review/results/embedding.txt. The verdict concerns the unrestricted existence cell only.
pass: true
