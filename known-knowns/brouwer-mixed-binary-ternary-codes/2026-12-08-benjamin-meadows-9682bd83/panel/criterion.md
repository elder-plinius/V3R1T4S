# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(5,8,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:02Z

## 1. Bank entry

One curl request at 2026-12-08T16:14:29Z to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder found exactly one entry with id brouwer-mixed-binary-ternary-codes and compared its fields with the text quoted in the brief, by string equality:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check (written before I read verify-it-yourself/)

My script (standard library) skips the `#` line, requires length 13, requires 0/1 in places 1-5 and 0/1/2 in places 6-13, checks that the words are distinct, and computes the Hamming distance of every pair with no sampling. On object/N-5-8-7-40words.txt:

```
sha256 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863
M 40 distinct 40
pairs 780 min_distance 7 pairs_below_d 0
PASS
```

The distance distribution I computed separately is `7:376 8:248 9:36 10:48 11:36 12:20 13:16`, the same as the one in RUN_IT_YOURSELF.md. I tested the checker on three planted faults: one word moved closer to another, a 2 in a binary place, and a duplicated word. It rejected all three (FAIL, FAIL, assertion error).

## 3. Live table cell and literature

I fetched https://aeb.win.tue.nl/codes/23codes.html with one curl request at 2026-12-08T16:14:29Z. HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. That is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch at 15:53:28Z, so the page had not changed. I did not capture response headers, so I have not checked the Last-Modified value given in README.md myself. The matching content hash makes that point immaterial.

The section "d = 7" holds one table. Its header row reads `m\n, 0..14`. My parser read row m = 5, column n = 8:

```
row m=5 raw cell n=8: 39-72
```

The cell is in plain black: neither red (an improvement) nor purple (an SDP upper bound). The lower bound is 39 and the upper bound is 72. Since 39 < 40 <= 72, with m = 5 >= 1 and n = 8 >= 1, the size condition holds. The page's notes for this cell are "The bounds N(4,8,7) ≥ 24, N(5,8,7) ≥ 36 follow by explicit construction due to Pucho, 2011-03-13." and "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, N(2,9,7) ≥ 19, N(3,9,7) ≥ 30, N(5,9,7) ≥ 73, N(2,11,7) ≥ 77 are due to Oscar Sanchez." Both match RECORD.md word for word.

Literature: I ran one arXiv search at 2026-12-08T16:15:08Z for "mixed binary ternary codes", sorted newest first (HTTP 200). It returned 10 results. The only coding-theory paper about mixed binary/ternary codes is arXiv:1606.06930 (Litjens, semidefinite upper bounds), which gives upper bounds only. The others cover qutrit stabilizers, quantum hardware, neural-network quantization, NLG, polar-code decoders, image compression and DNA storage. None gives a value of N(5,8,7) at or above 40.

## 4. Package statements

Scope sentence (the first paragraph under "## What"): 40 distinct words with 5 binary places followed by 8 ternary places and minimum distance 7, exceeding 39 and not exceeding 72 in the cell recorded from the 15:53:28Z fetch. All of this is established by sections 2 and 3. It claims nothing beyond that.

Credits: the lower bound 39 is credited to Oscar Sanchez, and the package says the note gives no date and no construction. That matches the page. The earlier bound 36 is credited to Pucho, 2011-03-13, which also matches. The table is credited to A. E. Brouwer, with the 1998 IEEE paper by Brouwer, Hämäläinen, Östergård and Sloane that the page quotes. None of "solved", "first ever", "breakthrough" or "world record" appears. The only hit for "solved" is a code comment about solving equations over GF(K).

(a) No code by anyone else appears in the package. The only long 0/1/2 strings are in the object. RECORD.md quotes only the cell and the notes.

(b) Run times: README.md, RUN_IT_YOURSELF.md and COMMANDS.md each give 1.9 CPU seconds for the replay, which agrees with how-we-built-it/logs/rebuild-run.log ("CPU seconds of all steps (user+system): 1.9"). COMMANDS.md says the original logs record no run times, which is true. My own replay in a copy of the package in my scratch folder took 2.1 CPU seconds and also printed PASS, with the search output equal to the object byte for byte.

(c) Counts, each checked against the logs and against the code:
- 53136 orbits, 5184 admissible, 19584 points: in original-run.log and rebuild-run.log. My own Python enumeration of the orbits of the generator in how-we-built-it/spec.txt gives `points 209952 orbits 53136 admissible 5184 admissible points 19584`. It also shows that the object is closed under g and is a union of 12 orbits (4 of size 2, 8 of size 4).
- Step 1730 with seed 1: in both logs. The early stop at 40 matches the TARGET argument.
- The generator matches the description. Ternary cycles are (t0 t5 t6 t4)(t1 t7 t3 t2), b0 is flipped, and groupord.py prints order 4. With t7 taken as the point at infinity, the ternary part is x -> (3x+2)/(x-1) over GF(7) (determinant 2), which is an order-4 element of PGL(2,7).
- Group files: I ran `mk_pslq.py 3 8 7 39 8 1 DIR TW 5 1` in my scratch folder. It writes 12 files for TW = 0 and 33 for TW = 1, which is 45 in total and matches family-sweep-jobs.txt. The file spec_pgl7_o4_4-4_b1_1.txt is byte-equal to how-we-built-it/spec.txt.
- Family sweep: 45 lines. The best is 40 for pgl7_o4_4-4_b1_1 and the next best is 36 (two groups), as stated.
- Seeds 1 to 4, 40000 steps, target 73: all four logs end `done: best=40 words=40`.
- Tabu tenure 7 to 27 (7 to 12 when there are at most 1000 candidates), the xorshift generator and no clock reads all match orbit_ils.c.

(d) Two things outside the package are mentioned: the original run folders and the earlier build of orbit_ils.c without ILS_INIT. Each is plainly marked as not included or as an earlier version.

(e) I grepped the whole package for absolute paths, user names, host names, e-mail addresses and AI system, model or company names. There were no hits. The paths in family-sweep-jobs.txt are relative.

After writing my own checks, I ran verify-it-yourself/run_checks.sh in my scratch copy. It printed the output shown in RUN_IT_YOURSELF.md exactly, ending in PASS.

## Problems found

None that are material. One minor point: a sentence in how-we-built-it/COMMANDS.md about the group-file script ("for non-prime q of PΓL(2,7)") is awkwardly worded. It does not change any fact used by the claim.

## Reasoning

The object is an explicit list of 40 distinct words in {0,1}^5 x {0,1,2}^8 with all 780 pairwise distances at least 7, which I checked exhaustively with my own script. The live table cell, fetched 21 minutes after the claimant's fetch and unchanged since then, gives a lower bound of 39 and an upper bound of 72, so 40 is strictly greater than the lower bound and within the upper bound. My same-day arXiv search found no value at or above 40. The package's scope sentence, credits, counts, step numbers, group-file counts and run times all agree with the page, the logs and what the code computes.

pass: true
