---
role: criterion
pass: true
date: 2026-12-25
context: subagent
confirmed_scope: Main win, one cell only: object/T4_n14_k222_coords.txt lists 222 distinct canonical points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, in the right-module convention, with at most 14 of them on any of the 336 lines, so m_14(T4) >= 222, which strictly improves the live lower bound m_14(T4) >= 219 in Table 5 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (re-fetched by this skeptic on 2026-12-25 at 16:07:21Z) and does not exceed the published upper bound 228; this is not an exact value or an improved upper bound, and no other cell is claimed.
---

# Skeptic 3 (CRITERION): hjelmslev-plane-arcs-chain-rings-16-25, main win, cell m_14(T4)

context: subagent

confirmed_scope: Main win, one cell only: object/T4_n14_k222_coords.txt lists 222 distinct canonical points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, in the right-module convention, with at most 14 of them on any of the 336 lines, so m_14(T4) >= 222, which strictly improves the live lower bound m_14(T4) >= 219 in Table 5 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (re-fetched by this skeptic on 2026-12-25 at 16:07:21Z) and does not exceed the published upper bound 228; this is not an exact value or an improved upper bound, and no other cell is claimed.

## Sources read

- kit/RULES.md, kit/RUN.md (step 6, CRITERION), kit/SUBMIT.md section 1, kit/check_run.py.
- known-unknowns/record-tables/hjelmslev-plane-arcs-chain-rings-16-25.md, read in full.
- This package only: README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, the-record-we-beat/TABLE_SNAPSHOT.md, how-we-built-it/, verify-it-yourself/, SHA256SUMS, object/T4_n14_k222_coords.txt.
- Live sources fetched by this skeptic, one plain GET each, User-Agent "V3R1T4S-research-agent", all HTTP 200:
  - https://arxiv.org/src/2409.02099 (Date Fri, 25 Dec 2026 16:07:21 GMT; content-disposition arXiv-2409.02099v1.gz; sha256 9f9f3abecf029e72b56d5f2e4dd6b2e1fb4506ba09b5852e6cec02643fa63b80)
  - https://arxiv.org/abs/2409.02099 (Date Fri, 25 Dec 2026 16:07:21 GMT; submission history only v1, Tue, 3 Sep 2024; sha256 bd7d1b994737f09d927809dd81d42ad14925f8d14d0a73e9d16f80b1361c65f9)
  - https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html (Date Fri, 25 Dec 2026 16:07:22 GMT; Last-Modified Wed, 16 Jun 2021 12:33:41 GMT; sha256 f36c2bae604fce79c7c8cc90f1788ee031a7404bf68a4379e57fe4714631ad1f)
  - https://export.arxiv.org/api/query?search_query=all:%22Hjelmslev%22&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending (Date Fri, 25 Dec 2026 16:08:39 GMT; 16 entries)
- These source hashes match the-record-we-beat/TABLE_SNAPSHOT.md, so the tables have not moved since the package fetch.

## 1. Problem specification: PASS

- The win is one named ring R in {G4, S4, T4, Z25, S5} and k distinct canonical points of PHG(2,R), each a vector of R^3 with at least one unit coordinate, taken up to right multiplication by units, such that every line contains at most n of them. Lines are {x : a.x = 0} for row vectors a with a unit coordinate, taken up to left multiplication by units, and the check runs over all q^2(q^2+q+1) lines. k must be strictly greater than the live lower bound for m_n(R) in arXiv:2409.02099 Tables 5-6, or than any later published value, and must not exceed the published upper bound.
- The paper's right projective Hjelmslev plane uses free rank-1 right submodules as points and free rank-2 right submodules as lines. For |R| <= 25 the paper notes R is isomorphic to its opposite, so left and right planes agree, but the side convention still has to be fixed for the skew ring. T4 is skew: this checker uses (a+bX)(c+dX) = ac + (ad + b sigma(c))X with sigma(c)=c^2, and found X*w = 12 while w*X = 8, so the two sides differ. Points were scaled on the right, and lines were taken as left kernels a.x = 0. As a control, the same T4 coordinates checked under the commutative S4 multiplication have 16 arc points on some line, and the S4 object checked under T4 multiplication has 18, so the skew convention is the one that makes this object a (222,14)-arc.
- Paper column names: Table 5 (label tbl:q=4, order q^2=16) has columns G_4, DN_4, TDN_4. DN_4 = F4[X]/(X^2) is the target's S4, and TDN_4 = F4[X; a->a^2]/(X^2) is the target's T4. Table 6 (label tbl:q=5, order q^2=25) has columns Z_25 and DN_5. DN_5 = F5[X]/(X^2) is the target's S5.
- In Table 5, row n = 14, the TDN_4 (T4) column is 219-228: lower bound 219, upper bound 228. Table 5 excerpt sha256 ca9f8b3ddb17a0d34f3dcb539dce4295c374dda7f395df80c7a2645167b0689b. Kiermaier's online table lists best known size 219 for u = 14 in PHG(2,F4[X;x->x^2]/(X2)).
- This skeptic's own checker, written independently of the package verifiers, rebuilt the ring, checked associativity, both distributive laws, the unit count q^2-q and the radical, enumerated the canonical points and lines, checked that every listed point is free, already canonical and distinct after canonicalisation, and counted arc points on every line by a.x = 0.
- T4: 12 units, radical of size 4, not commutative. 336 canonical points and 336 lines, every line of size 20. The file lists 222 points, all in range, free, canonical and distinct. Maximum arc points on a line: 14. Spectrum: 2 on 7 lines, 8 on 2, 10 on 33, 12 on 18, 14 on 276.
- Object sha256 5d0f98b4a0ad3aeac777e00fd743f04467a48ca2ad0e37da6381ecfcac477639, matching INDEX.csv.
- Claimed k = 222. Live lower bound 219, upper bound 228. 219 < 222 <= 228. Kiermaier's older value is also 219.
- The two later arXiv entries that mention Hjelmslev, 2611.14277 and 2602.12219, do not report arc sizes in these planes. TROPHY_CASE.md and known-knowns/ have no entry for this target.
- This is the main win (a strictly larger arc), not partial win p1 (lowering an upper bound).

## 2. Rule 4, one object / one cell: PASS

- INDEX.csv has a header and exactly 1 data row, for m_14(T4), value 222, table value 219.
- object/ contains exactly 1 file, object/T4_n14_k222_coords.txt.
- README.md "## What" says "Claimed scope (one cell only)", and "## Not claimed" says no other cell is claimed in this package and names the other three cells of this hunt as not claimed here. It also disclaims an exact value and an improved upper bound.

## 3. Submission id: PASS

- Folder name 2026-12-25-jawfish5-gif-5d0f98b4 = 2026-12-25 + jawfish5-gif + 5d0f98b4. The first 8 hex digits of the object sha256 are 5d0f98b4. They match. The UTC date of the claim is 2026-12-25.

## 4. Files, cleanliness, attribution: PASS

- Present: README.md (sections What, Check it yourself, Compared to, Not claimed, Credits, AI disclosure), RUN_IT_YOURSELF.md, INDEX.csv, object/, verify-it-yourself/ (C and Python checkers, run_checks.sh, RECEIPTS.md), how-we-built-it/, HOW_WE_FOUND_IT.md (marked "contributor text, unverified"), the-record-we-beat/TABLE_SNAPSHOT.md, panel/, SHA256SUMS.
- SHA256SUMS verified before this panel file was written, and listed every file except itself.
- No hidden files, no __pycache__, no .pyc, no compiled binaries, no symlinks; every file is text.
- Credit line: "jawfish5-gif, with AI assistance from Grok Bot (Newton)", in Credits and in the AI disclosure. Honold, Kiermaier and Landjev, and Kiermaier's online table, are credited with links.
- A case-insensitive search for underlying model or provider names found none beyond the required Grok Bot credit. No absolute paths, usernames or emails were found. No banned status words.
- On a copy outside the package, bash verify-it-yourself/run_checks.sh exited 0 with last line PASS and left the copy clean.
- kit/check_run.py --package on a copy reported only the empty panel and the missing panel files and gate.md, which is expected while the panel is in progress. It also reported that run_checks.sh prints PASS from a clean copy and that a corrupted copy of the object is rejected.

## Nits (not blocking)

- how-we-built-it/ has no PREREG.md; BUILD.md says none was written before the search. This is a packaging gap, not a criterion failure.
- README.md still says the package is unpanelled, which is accurate until the gate is written.

## Verdict

pass: true
