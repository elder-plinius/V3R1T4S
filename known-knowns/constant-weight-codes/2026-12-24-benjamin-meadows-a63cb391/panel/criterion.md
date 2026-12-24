# CRITERION verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-24T08:00:37Z

## 1. Bank entry

Fetched once with curl at 2026-12-24T07:54:18Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, character by character:

```
entries found 1
success_criterion identical 582 582
verification_method identical 413 413
```

## 2. My own all-pairs check

I wrote it from the verification method before reading verify-it-yourself/. It reads the words as Python ints, asserts length 25, alphabet 0/1, popcount 11 for every word and that all words are distinct, and computes popcount(x ^ y) for every pair:

```
sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79
M 8867 distinct 8867 min distance 6 pairs 39307411
```

Mutation check: when one word was replaced by a word at distance 2 from another word, the same script reported `min distance 2`. My distance distribution (6:677729 8:2761755 10:8202834 12:12291176 14:9860051 16:4437352 18:966712 20:108358 22:1444) equals the one printed in RUN_IT_YOURSELF.md and RECEIPTS.md. After my own check I read the claimant's checker and ran it. `sh verify-it-yourself/run_checks.sh` ended in PASS (real 5.89 s), and its three planted bugs were rejected.

## 3. Table cell, mirror, papers, repository claims

- https://aeb.win.tue.nl/codes/Andw.html, one curl request at 2026-12-24T07:54:21Z: HTTP 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. This is the same sha256 as in the-record-we-beat/RECORD.md. Section d=6, row 25, column w=11 (the header lists w = 4..12): `<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>`. The label entry reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." The table has columns only up to w = 12 (w <= n/2), so the mirror cell A(25,6,14) is this same cell. d = 6 is even. 8817 < 8867 <= 24630 holds, with a margin of 50.
- Echols, arXiv:2608.13906 (PDF fetched 07:57:30Z, HTTP 200): I parsed exactly 124 rows from Table 1. The n = 25 rows are (25,10,12) and (25,8,11), and no row is (25,6,11) or (25,6,14). Lysenstoen, arXiv:2607.19550 (07:57:32Z, HTTP 200): the only n = 25, d = 6 cell it mentions is A(25,6,8). An arXiv API query for constant-weight-code papers, sorted by date, listed two newer relevant papers, arXiv:2611.24958 and arXiv:2610.24025. I read both, and neither gives a value for A(25,6,11) or A(25,6,14).
- I made one GitHub search request for each cell. "A(25,6,11)" returned 9 results, and the ones for this cell are #1545 (8847, open, draft, opened 2026-12-23T04:56:07Z, by the contributor of this package), #1371 (8761, Denys Piven, open, draft, 2026-12-08), #567 (8734, DrZuzzjen, open, draft, 2026-10-19) and #437 (8720, calgulbenkian, closed 2026-11-03T22:49:25Z, not merged). The other hits are A(26,6,11) claims. "A(25,6,14)" returned only #1371, #1545 and #437. TROPHY_CASE.md (HTTP 200) row 8 lists A(25,6,11) >= 8718. 8867 is above every one of these values. README.md and RECORD.md describe the authors, dates, states and sizes of these claims correctly.

## 4. Start code, structure counts, lineage

The start code https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H was fetched once (HTTP 200, sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df, which equals the sha256 the package expects). I decoded it myself: 8817 distinct words, all of weight 11, minimum distance 6. My 0/1 rows file has sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, which equals the start file sha256 in rebuild.sh. My own program, independent of structure.py, built the maps T, L, Q, B and the groups they generate:

```
T 5 8085 / L 5 8030 / Q 5 6740 / B 5 5165 / T,L 25 7350 / T,L,Q 125 5375 / T,B,L 125 3500 / T,L,Q,B 625 1875
full G-orbits contained 3 sizes [625, 625, 625]
object shares (MSB=coord0): 2  reversed: 1
quad shifts 124 7623 8461 other 3000 242
```

Each of these numbers equals how-we-built-it/logs/structure-of-start-code.txt and the README. A Burnside count over my group of order 625 gives 7176 orbits of weight-11 words, which agrees with the orbit count in the logs.

I compiled orb2.cpp and rr.cpp from the package and ran light checks on this laptop. One thread of orb2, one chunk (`--seed 1001 --iters 20000 --chunk 20000 --threads 1 --start both`), printed the same orbit statistics as the logs (size 625: 7122 orbits, 4830 self-compatible; 6 and 48 short orbits, none self-compatible; graph V 4830 E 6145610; incumbent 3 orbits, 1875 words) and gave a thread-0 code of 13 orbits and 8125 words. With the documented header line put in place of mine, its sha256 is df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f, which is the stage-1 sha256 in rebuild.sh. That stage-1 code shares 0 words with the start code (0 with the coordinates reversed), so it contains none of the 3 incumbent orbits. It is invariant under T, L, Q and B, and the object is not invariant under any of them. `rr ... --seed 5101 --rounds 0` on it printed `fill: 28400 free words, added 681, M 8806`, as the README and the logs state. I did not replay stages 2 and 3 (about 3.5 CPU hours), so I checked their round numbers against the logs only: 8847 at round 1310 for seed 5101, and 8867 at round 12654 with nothing larger through round 20000 for seed 7101.

Code reading: `max_independent` in cwlib.hpp runs the exact branch-and-bound when the graph has at most 64 vertices and the ILS otherwise. The ILS loop stops early only when `sol.size() == g.V`. The pattern ruin draws 1 to 8 coordinates, takes the first of up to 400 draws whose size falls in the range, and otherwise takes the closest draw, cut to the upper limit. `lo`/`hi` are fmin/fmax of the code size, capped by work/ball (2e7/5160, so 3875). `--rounds` only bounds the loop and appears in the header, and orb2 gives each thread its own `mt19937_64(S*1000003+t)`. All of this matches README.md and COMMANDS.md. The logged R values (44 to 263 at M near 8866) lie within 0.5% to 3%. rr.cpp and cwlib.hpp are byte-identical to the files in pull request #1545: their git blob hashes match those the API lists. I did not check the other pull requests named for this.

## 5. Package text

- Scope sentence (first paragraph under "## What"): it claims 8867 words, length 25, weight 11, distance 6, above 8817 and not above 24630, above every repository claim, and the complement cell. All of this is established above. "Not claimed" disclaims optimality, maximality, invariance of the object and novelty of the method.
- Credits: A. E. Brouwer is credited with the page URL. The start code is credited to "Warren Smith", as in the label entry, with its URL. What was taken from it is stated correctly: the block structure and the maps T, L, Q, B (counts verified), its 3 full orbits as the start of stage 1 (verified), and 2 shared words (verified). The package says the start code is hosted with no licence statement and that it is not copied into the package. I scanned every package file for the start code's words in hex and in binary (both orientations): only the object contains any (2, or 1 reversed). Method sources are credited: pull request #1364 (Denys Piven, opened 2026-12-07T20:39:27Z per the API, which describes pattern ruin plus an MIS re-solve), Schrimpf et al., and Andrade, Resende and Werneck.
- "What the rebuild replays" says plainly that all three stages are replayed and that the original stage-3 rounds after 12654 are not.
- Run times: 6.19 s (RECEIPTS) matches its own receipt. 4m41.210000s, 24m30.020000s and 208m32.560000s user CPU (cumulative `times`, compiling included) match rebuild-run.log. 12512.56 + 0.49 = 12513.05 is given as 12513.0. The span 03:37:08Z to 07:44:48Z is 4 h 7 m, as stated.
- No AI system, model or company, host name, local path, e-mail address, or words such as "solved", "first ever", "breakthrough" or "world record" appear in any package file (grep). HOW_WE_FOUND_IT.md is labelled as unverified contributor text, and it separates the runs that are not part of the claim. No sentence promises a later addition to the package. The note that the code "is to be sent to A. E. Brouwer" is a plan outside the package, not a promised addition to it.

## Problems found

None material. Minor points, none of which changes the claim:
- A comment in how-we-built-it/rebuild.sh says stage 1 uses 3 threads "for about two minutes". The logged run took 4 m 42 s of wall time up to the end of stage 1, including download and compile, on one core. It is an estimate in a code comment, not a stated run time of the logged run.
- COMMANDS.md says the rebuild ran confined to one core and paused 39 m 3 s for a temperature hold. The log does not record this, but it fits the arithmetic: 14860 s of wall time minus 2343 s is about 12517 s, against 12513 s of CPU.
- I verified the "byte for byte" statement about rr.cpp and cwlib.hpp only against #1545, not #1460, #1517, #1544, #1546 or #1547.

## Reasoning

The object is an explicit list of 8867 distinct weight-11 words of length 25 with minimum distance 6, which I checked exhaustively with my own script. 8867 is strictly above the live table's lower bound of 8817 for A(25,6,11), which is also the mirror cell. It does not exceed the upper bound of 24630. It is above any value in Echols, Lysenstoen and the two newer arXiv papers I found (none lists the cell), and above every claim in the repository (largest 8847, #1545). The package's factual statements that I could check against the object, the start code, the code, the logs and the live pages are true. The scope sentence says no more than is established.

pass: true
