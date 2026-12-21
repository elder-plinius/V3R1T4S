# CRITERION verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-21T22:46:49Z

## 1. Bank entry

One request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-21T22:40:11Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A Python comparison of its `success_criterion` and `verification_method` strings with the two texts quoted in the brief printed `success_criterion equal: True` and `verification_method equal: True` (character-for-character string equality).

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script (in my scratch folder, standard-library Python run with -I) skips `#` lines, reads each word as a Python int, and asserts length 28, alphabet 0/1, popcount 12, distinctness, and popcount(x ^ y) >= 8 for all pairs. Output on object/A-28-8-12-4968words.txt:

```
sha256 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448
header lines 1
M 4968 pairs 12338028 min distance 8
dist 8:626596 10:666335 12:4383512 14:2011495 16:3818855 18:468920 20:359337 22:125 24:2853
d even True
```

The distance distribution is identical to the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. After my own check I also ran `sh verify-it-yourself/run_checks.sh` once. It ended `PASS`, and each of the three planted bugs was rejected. The words are sorted by the integer whose bit i is character i, which matches the program's write_code.

## 3. Table cell, mirror cell, papers, repository claims

- https://aeb.win.tue.nl/codes/Andw.html, one curl request at 2026-12-21T22:40:30Z: HTTP 200, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, ETag "20ab5-6632ae7bd20d4", Content-Length 133813. This is the same page bytes the package records in the-record-we-beat/RECORD.md. In section "Bounds on A(n,8,w)" (columns w = 5 to 14), row 28, 8th column (w = 12): `<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>`. The lower bound is 4962 (label Pl: "Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."). The upper bound is 17008 (label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467). 4968 > 4962 and 4968 <= 17008. d = 8 is even.
- Mirror cell A(28,8,16): the table lists only w <= n/2 (the last column is w = 14), so A(28,8,16) = A(28,8,12) by complement and has no separate entry. The package states this (README.md "What", RECORD.md "Extracted cell").
- Echols, arXiv:2608.13906 (PDF fetched once, HTTP 200): Table 1 has d = 8 rows for n = 28 only at w = 6, 7, 9, 10, and no row (28,8,12) or (28,8,16). Lysenstøen, arXiv:2607.19550 (PDF fetched once, HTTP 200): every A(n,d,w) it names has d = 6, so it has no value for this cell. The package's statement that neither paper lists a value for this cell is true.
- Newer arXiv papers: one arXiv API query for "constant weight codes", sorted by date (HTTP 200), listed four later papers with lower-bound content: 2610.24025, 2611.03682, 2611.24958 and 2612.10234. Each PDF was fetched once (HTTP 200) and searched for (28,8,12), (28,8,16) and the values 4962 to 4969. None gives a value for this cell; 2610.24025 names only d = 6 cells at n = 28.
- Repository pull requests: one GitHub search request each for "A(28,8,12)" and "A(28,8,16)" (repo elder-plinius/V3R1T4S, is:pr), HTTP 200. Each returned total_count 1: #1511, open, draft, "[claim] constant-weight-codes: A(28,8,12) >= 4965 (table 4962)". The object of #1511, read once at commit 6073786bbe8d (HTTP 200), has sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220 and 4965 words. 4968 > 4965.
- TROPHY_CASE.md on main (HTTP 200): the only row naming this cell is row 19, "A(28,8,12) ≥ 4962 (explicit code)". 4968 > 4962.
- The public copy that README.md and RECORD.md name in DenysPiven/constant-weight-codes (codes/d8/a28.8.12.4965.txt, one request, HTTP 200): sha256 e7283027f5e8a762323f5d00c2d3027b8628e2e29ca7b0bc04fc4d10012de5e3, as stated. Read as 28-digit binary rows it is the same set of 4965 words as the #1511 object, as stated. I did not open that repository's metadata file, so the credit line it is said to carry is unchecked by me. That statement does not bear on the criterion.

The criterion holds: M = 4968 is strictly above the table's lower bound 4962, above every value in Echols, Lysenstøen and the newer arXiv papers found (none lists the cell), above every claim in the repository (4962 in TROPHY_CASE.md, 4965 in #1511), and not above the upper bound 17008.

## 4. Package statements

Shared-word counts. The hosted codes were downloaded once each: a28.8.12.4962H (HTTP 200, sha256 d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f, Last-Modified Sat, 17 Oct 2026 05:47:12 GMT) and a28.8.12.4927H (HTTP 200, sha256 b2dc980a8b265c13f28f8bccacf3c8be8b6dfb407d41c2ba8bd95e4afceece5c), plus known-knowns/bigger-codes/codes/A28_8_12_4962.txt from main (HTTP 200, sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341). My counts:

```
4962H converted == repo file bytes: True 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341
obj&start 4205
obj&pr1511 4192
obj&h62 4083 reversed 223
obj&h27 3848 reversed 212
h62&h27 3901
start&h62 4081 reversed 221
nov>=start True nov&h62 4957 obj not in nov 1
```

Every count the package gives (4205, 4192, 4083/223, 3848, 3901, 4081/221, 4957, "all but one") agrees with these. The hex-to-binary conversion of 4962H reproduces the repository file and the lineage start file byte for byte (same sha256 02553ea4...), as RECORD.md says.

Ancestry and credits:
- The repository's known-knowns/bigger-codes/how-we-built-it/README.md (HTTP 200) builds A(28,8,12) = 4962 from the archive seed `d8/a28.8.12.4927H`. The table page says the 4927 value came from "polishing the group part of" the A(28,8,12) >= 4914+2 code of Nurmela, Kaikkonen and Östergård ([Nu]).
- My trace of how-we-built-it/logs/lineage.tsv with lineage-lists.tsv:
  - The lineage has 932 rows and 132 lists. Every list's name count and its sha256 of the names joined by spaces match.
  - Every file name with an extension that a header or list mentions is a row. The remaining path-like tokens are output prefixes.
  - There are 22 rows without parents: ../inputs/starts/table-cw-28-8-12-4962.txt (sha256 02553ea4..., the table code) and 21 word lists (data/pd2812/c1verts.txt, data/u2812/inheritedvalid.words and 19 rN-curunion.words files).
  - The object reaches the table start file and the #1511 code (pd-r7-s14020.txt, 65045bc3...). The object together with the two header-less starts COMMANDS.md names (unionexact.txt, spack.txt) reach all 932 rows.
  - Branch 2 has 18 rows at 4967 (c0 to c2 with 5 rounds each, c3 r1 to r3) and then c3/r4-b2.txt at 4968. It starts from data/super2812b/c17/pd-r5-s80314.txt, as COMMANDS.md and HOW_WE_FOUND_IT.md say.
- Credits name the table (A. E. Brouwer, with the page URL), Pliny the Liberator (the 4962 code, label Pl), Nurmela, Kaikkonen and Östergård with the table's polishing note (the 4927 ancestor), Kim and Toan (the upper bound), and Andrade, Resende and Werneck (the local-search scheme). These cover every third-party code and method source I could trace.

Run times (a):
- rebuild-run.log runs from 22:16:25Z to 22:17:23Z, which is 58 s, and has the `times` line `0m57.920000s 0m0.470000s`. 57.92 + 0.47 = 58.39, so "58.4 CPU seconds" is correct. README.md, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md agree with this.
- In rebuild.sh, the compiles run before `times`, so "compiling included" is right.
- The 1.81 s checker time is quoted from RECEIPTS.md and is consistent there.
- original-run.log carries no times, and none is claimed for it.

Counts and program behaviour (b):
- Scan histogram: 5408+1529+192+40+58+105+414+1569 = 9315, and adding 30412440 gives 30421755 = C(28,12) (computed). 5408 - 4967 = 441, the candidates kept sum to 4348, and V = 4967 + 4348 = 9315. Hubs = 58+105+414+1569 = 2146, which matches `hubids 2146`.
- All 11 program lines of rebuild-run.log occur in original-run.log (checked by program).
- Against poolmisfhymt18.cpp and cwlib.hpp:
  - The argument mapping is correct (progress 25000, pickmode 0, filltries 6, hyperppm 700000, maxlen 20, samples 50, batchtries 1, growc 4, hubmin 5, role 2). The lane is seeded with mt19937_64(seed0 + i).
  - laneiters is 60000 for one lane.
  - Fill and pick weights: 100/50/20/8/2, and 8 for code words. A candidate outside the novelty list gets +30, plus +130 for role 2.
  - The batch probability is 0.7, otherwise 1 old vertex, or 2 to 4 with probability 1/16. The undo rule is gap >= 2, or probability 1/2, or a log over 200000.
  - Hubs are weighted (h + 0.2)^3, times 100 outside the novelty list, with up to 64 draws.
  - Target lengths 2/3/4/5/6/8/10/20 have probabilities 10/15/15/15/10/10/13/12 per cent (the code's rr thresholds with ml = 20).
  - Growth uses at most 50 samples, arity <= 4, and the score 1 - new owners + compatible arity-1 leaves.
  - The completion rule matches: exact MIS twice when the batch plus collected candidates hold at most 64 words, novelty-maximal among the maximum ones, forced-anchor preference, else greedy by lowest degree.
  - Hash containers are used only for membership tests and sizes, never iterated. The program reads no clock. With one lane, the only thread-related choice (the winner among lanes) does not arise.
- plowscanfast.cpp matches its description in COMMANDS.md: 9-subsets (r = w - d/2 + 1 = 9), a uint16 table of 2^28 entries (512 MiB), words in increasing integer order, owners listed in the order met, the histogram including code words, fixed contiguous thread ranges concatenated in order, and a first line that repeats the command.
- The sha256 values of the included start code, candidate file and novelty list match the stated values. Their first lines are as described.

Scope and language (c), (d):
- The scope sentence (README.md, first paragraph of "What") claims only size, length, weight, minimum distance, the comparison with the cell as recorded at 22:19:50Z, and the comparison with repository claims and public codes found. Each part is established above.
- Material about the earlier rounds, the round driver and the recombination program (not in the package) appears only under COMMANDS.md "The rounds before the last one" ("what follows is the contributor's record"), in parenthetical "contributor's record" labels, in HOW_WE_FOUND_IT.md (titled "contributor text, unverified"), and in README.md sentences that point to those sections.
- No sentence promises a later addition.
- A grep of all package text for AI system, model or company names, local absolute paths, host names, e-mail addresses, and the words "solved", "first ever", "breakthrough" and "world record" found none.

## Problems found

None material. Minor imprecisions, which do not change any claim:
- COMMANDS.md says a candidate outside the novelty list gets more "fill and pick weight". With pickmode 0 (this run), ILS::pickOld picks the oldest of 4 random non-solution vertices, so pick weights are set but do not affect this run. Only the fill weights do.
- The `times` CPU figure is described as that of "the programs and the compiler". It also covers the small python3 sha256 and cmp subprocesses of rebuild.sh, which is negligible.

Process note: while checking file headers I ran one `git status` in the package folder by mistake. It is read-only and printed nothing (the folder is not a git checkout). Nothing was written to the package or to GitHub.

## Reasoning

The object is a valid (28,8,12) constant-weight code of 4968 words. I checked this with my own exhaustive all-pairs check. 4968 is strictly above the live table's lower bound 4962 for the cell (the mirror cell is the same entry), above every value in the named and newer arXiv papers and in the repository (4962 in TROPHY_CASE.md, 4965 in #1511), and below the upper bound 17008. Every statement of fact I could check against the object, the logs, the sources and the live pages is true. Ancestry to the table's 4962 and 4927 codes is traced and credited. Nothing in the package overstates the result.

pass: true
