# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T01:52:06Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-23T01:09:18Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Entry id constant-weight-codes found (exactly one). Compared by program (Python string equality) with the text quoted in the brief: success_criterion equal (582 characters each), verification_method equal (413 characters each).

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

Script in my scratch folder: words read as Python ints from the 0/1 rows (the `#` header line skipped), assert popcount == 11 for each, all distinct, then a loop over all pairs with `(x ^ y).bit_count()`. I also ran an equivalent exact test (two weight-11 words are at distance >= 6 exactly when they share no 9-subset of their ones; all 13920 x 55 9-subsets were distinct).

```
sha256 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee
M 13920
9-subset test ok, min dist >=6
all-pairs pairs 96876240 min distance 6 secs 47
OK
```

File format checked: 13921 lines, one `#` header line and 13920 lines of exactly 26 characters 0/1. Afterwards I ran the claimant's verify-it-yourself/check_cw.py on the object; it printed the same pair count, the distance distribution given in RUN_IT_YOURSELF.md and RECEIPTS.md (6:1200005 ... 22:16351), minimum distance 6, and PASS.

## 3. The cell, the mirror cell, the papers, the repository

Table: https://aeb.win.tue.nl/codes/Andw.html, one curl request at 2026-12-23T01:09:19Z, HTTP 200, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf (the same sha256 as recorded in the-record-we-beat/RECORD.md, so the page had not changed since the claimant's fetch). Section "Bounds on A(n,6,w)", columns w = 4..14, row 26, column 11:

```
<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>
```

Label entries on the page: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." and "Mo: B. Mounits, T. Etzion & S. Litsyn, ... Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) <= 42017."

- 13920 > 13887 (margin 33) and 13920 <= 42017. d = 6 is even.
- Mirror cell A(26,6,15): the table lists only w <= n/2 (no column above 14, no file a26.6.15 on the page), so A(26,6,15) is the same cell by complement; README.md and RECORD.md state this.
- Echols, arXiv:2608.13906 (PDF fetched once, HTTP 200, sha256 915cfa5ebbcdb1cda97bd7c9bb2038a9bc42188538ffd0a4eca409f13c7fcf50): Table 1's d = 6 rows have w = 5, 6, 8 only; no row for (26,6,11) or (26,6,15).
- Lysenstoen, arXiv:2607.19550 (PDF fetched once, HTTP 200, sha256 68db592694b9eea0717d1b56909539b760b4da52fff0dfca69c1e693142c52fa): the only d = 6 cells named are A(18,6,5/6/8/10), A(23,6,10/11), A(24,6,8/10/12), A(25,6,8), A(26,6,8), A(27,6,8), A(28,6,8); nothing for A(26,6,11) or A(26,6,15).
- Newer arXiv papers: one arXiv API query for "constant weight codes" sorted by date (HTTP 200) listed two newer papers with lower bounds, 2610.24025 and 2611.24958. I read both PDFs (HTTP 200 each). Neither names A(26,6,11) or A(26,6,15) (2610.24025 has A(26,6,9) only for n = 26).
- Repository search through the GitHub search API, one request each at 2026-12-23T01:47:40Z and 01:48:16Z (HTTP 200, incomplete_results false): "A(26,6,11)" gave 12 results, "A(26,6,15)" gave 11. All are pull requests, no issues. For this cell: #1276 (12335), #1316 (12504), #1364 (12544), #1384 (12723), #1396 (12724, open), #1425 (12726, merged), #1439 (12727), #1445 (12728), #1448 (12729), #1460 (12741, merged), #1517 (12750, closed). The extra result is #1509, which is for A(28,8,11). The largest value is 12750 < 13920.
- TROPHY_CASE.md (fetched once, HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113), row 12: A(26,6,11) >= 12222 < 13920.
- #1460 (pulls API): author TheBenMeadows, created 2026-12-14T05:19:03Z, merged 2026-12-16T13:06:03Z, merge commit 0b8cb9d4b51cde82fa46454c5dbb20adaff1e03e. #1517: author TheBenMeadows, created 2026-12-19T21:30:28Z, closed unmerged 2026-12-22T18:01:55Z, closing comment text exactly as quoted in RECORD.md. #1396: author masoud-al, created 2026-12-09T09:13:53Z, open, draft true. The package's authors, dates, states and sizes for these match. (The search API gives 09:13:54Z for #1396's creation; the pulls API gives 09:13:53Z, the value the package uses.)
- Different chain: I downloaded the object files of #1460, #1517 and #1396 from their pull request heads. The object shares 23 words with #1460's 12741-word code (18 with coordinates reversed), 22 with #1517's 12750-word code (19 reversed), and 19 with #1396's 12724-word code (20 reversed). All of these match the package. The READMEs of #1460 and #1517 say their search starts from the 12504-word code a26.6.11.12504H, and from #1460's object for #1517. That agrees with "a different start code".
- https://github.com/DenysPiven/constant-weight-codes, folder codes/d6 (one API request, HTTP 200): files for this cell of 12723, 12724, 12726, 12727, 12741 and 12750 words. Nothing larger, as stated.

## 4. Package statements

Start code and lineage. I downloaded https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H once (HTTP 200, 111105 bytes, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422, matching rebuild.sh and COMMANDS.md) and decoded it myself. It has a first line `$BASE=16` followed by 13887 lines of 7 hex digits and no other text, so there is no licence statement. Its 13887 words are distinct, all have weight 11, and pass the 9-subset test. Written as 26-digit binary with left padding, its rows file has sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, as stated. Lineage by my own count: shared 13597, new 323, removed 290. With coordinates reversed the shared count is 28. All four numbers match README.md and RECORD.md.

No copy of the start code. I scanned every package file for 26-character 0/1 strings and for 7-hex-digit tokens and looked each one up in the start code. Only the object contains start-code words (its 13597 shared words). No file holds any of them in hex. The package states that the code is hosted on the table's site with no licence statement and is not copied, and that rebuild.sh downloads it.

Credits. Brouwer's table is credited with its URL as the source of the cell and of the start code. The start code's author is credited as "Warren Smith", matching the label entry "Smi: Warren Smith", with the start code's URL. The method sources are credited: #1364 by Denys Piven (opened 2026-12-07, which matches the search result), Schrimpf et al. (ruin and recreate), Andrade, Resende and Werneck (the independent-set local search), and Mounits, Etzion and Litsyn (the upper bound).

Scope sentence ("## What", first paragraph). It claims 13920 distinct words of length 26 and weight 11 at minimum distance 6, above 13887 and not above 42017, the complement cell, and that the object exceeds every repository claim (the largest being 12750) and every public code found. Each part is established above. "## Not claimed" disclaims optimality, a new method, a construction from scratch and maximality, and states the lineage.

"What the rebuild replays". It says plainly that rebuild.sh downloads the hosted code, checks its sha256 and replays both stages (seeds 106 and 201, 991 and 227 rounds), checking each stage's sha256 and the final byte-for-byte match. I checked the equivalence argument in the source. In rr.cpp, `--rounds` is used only as the loop bound, in the header string and in the RESULT line. In cwlib.hpp, `read_code` drops everything after `#`, and main sorts the code after reading. So a run with `--rounds 991` makes the same rounds as the original 20000-round run, and the stage-2 input header difference has no effect. Every IMPROVE and progress line in logs/rebuild-run.log matches the original logs up to each stage's last round, including the stage-2 line "round 100 M 13918 R 554 K 797", which depends on the input. I did not rerun the rebuild; that is the reproduce role.

(a) Run times. Wall time 2026-12-22T23:59:56Z to 2026-12-23T01:06:52Z is 66 min 56 s. CPU time 66m41.64s user + 0m12.60s system = 4014.24 s, stated as "4014.2". The 15.13 s checker run appears identically in README.md and RECEIPTS.md. "The original logs record no run times" is true: they contain no time lines. All times in README.md, RUN_IT_YOURSELF.md, RECEIPTS.md and COMMANDS.md agree with the logs.

(b) Counts, rounds, seeds and sizes, against the logs and the code:
- Stage 1: seed 106, improvement rounds 3 ... 991 to 13918. The original run reached 13919 at round 1703, and its log stops at round 3100 with no RESULT line.
- Stage 2: seed 201, 13919 at round 200 and 13920 at round 227. The original log stops at round 2100 with no RESULT line.
- Fill check: "fill: 0 free words".
- ball 5941 = 1 + 11·15 + C(11,2)·C(15,2).
- Ruin sizes: defaults fmin 0.03 and fmax 0.12. The cap is floor(2e7/5941) = 3366, which does not bind.
- Pattern ruin: a = 1 + rng % 8 coordinates (1 to 8), up to 400 draws, otherwise the closest draw cut to the upper limit.
- Search: `--iters 20000`. The perturbation inserts 2 to 4 words with probability 1/16. The search undoes when the gap is >= 2, with probability 1/2 at gap 1, and when the log holds more than 200000 entries. A region is kept when the new set is not smaller.
- Source hashes: rr.cpp dcfb8fcc...0dce215 and cwlib.hpp fb12f3d5...4858b5b, as stated.

(c) Runs not in the package. Runs outside the claim (seeds 101 to 108 and 202 to 204) appear only in HOW_WE_FOUND_IT.md, which is titled "contributor text, unverified" and says that only the two runs named in COMMANDS.md are part of the claim. No sentence promises a later addition to the package.

(d) Names and paths. A case-insensitive grep of all files other than the object found no AI system, model or AI company name, no local absolute path and no host name (the only hits for host-like strings were the substring "mpro" inside "IMPROVE"). The object's header line contains only the program's options, with two fixed markers that the program writes in place of the file paths.

Wording. No "solved", "first ever", "breakthrough", "world record" or similar wording appears.

## Problems found

None material. Minor, non-blocking notes:
- README.md "## Not claimed" ends with "it is to be sent to A. E. Brouwer after this claim is reviewed". This states a planned action outside the package. It does not promise an addition to the package.
- README.md says Echols and Lysenstoen "list no value for this cell above 12504". In fact they list no value for this cell at all. The statement is true but could be read as implying that they give a value.
- Two newer arXiv papers (2610.24025, 2611.24958) are not mentioned in the package. Neither has this cell, so the criterion is unaffected.
- I did not check myself the statements that the hosted code is maximal (fill-check log) or the table's Last-Modified header (my fetch of the page has the same sha256 as the claimant's). Neither is needed for the criterion.

## Reasoning

The object is an explicit list of M = 13920 distinct weight-11 binary words of length 26 with all pairwise distances >= 6 (d even), checked by my own all-pairs popcount. M is strictly greater than the lower bound 13887 shown now in the A(26,6,11) cell, which is also the mirror cell A(26,6,15). M does not exceed the upper bound 42017. No value at or above M exists in arXiv:2608.13906, arXiv:2607.19550, the newer arXiv papers I found, the repository's pull requests and issues for either cell, or TROPHY_CASE.md. The package's factual statements I could check (lineage counts, earlier claims, times, rounds, code behaviour, credits, no copy of the start code) are correct, and its scope sentence claims no more than is established.

pass: true
