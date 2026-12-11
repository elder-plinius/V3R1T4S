# CRITERION verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:47:10Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-10T03:37:05Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. A script (standard library) found exactly one entry with id brouwer-qary-unrestricted-a3-a4-a5 and compared its fields with the text quoted in the brief by string equality:

```
matches 1
success_criterion identical: True
verification_method identical: True
```

## 2. Own all-pairs check of the object

I wrote my checker from the definition before opening verify-it-yourself/. It reads the file, drops the `#` line, checks length 16, symbols in {0,1,2}, distinctness, and computes the Hamming distance of every pair (numpy, blocks of 512 rows against all rows, pairs j > i only, no sampling). Run on a Linux x86-64 machine (Debian 13.8, gcc 14.2.0, Python 3.13.5, numpy 2.5.5):

```
sha256 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f
header lines 1 word lines 23328
bad words (length/alphabet) 0
M 23328 distinct 23328
pairs checked 272086128 expected 272086128
min distance 5
distance histogram {5: 1570995, 6: 3889215, 7: 8704989, 8: 21366990, 9: 36595800, 10: 52329078, 11: 55707264, 12: 47498724, 13: 28497339, 14: 12349260, 15: 3235302, 16: 341172}
RESULT OK
```

The sha256 matches the claim (also checked locally with `shasum -a 256`). The words are sorted, one per line, after one `#` line, as README.md says.

Afterwards I ran the claimant's verify-it-yourself/run_checks.sh on a copy in my scratch folder (Python 3 standard library on this machine): output identical to the expected output in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md, last line PASS, 16.65 s wall time (consistent with "under a minute on a laptop"). Its deletion-test argument is sound: two words are at distance at most 4 exactly when they agree after deleting some 4 places.

## 3. Live table cell, notes and literature

One plain curl request to https://aeb.win.tue.nl/codes/ternary-1.html at 2026-12-10T03:37:06Z: HTTP 200, Last-Modified Fri, 04 Dec 2026 09:52:01 GMT, ETag "2870-661cbd3eb07b7", Content-Length 10352, sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef. That is the same sha256 as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Rows from the page source (columns d = 3..15, third value is d = 5):

```
16ub ... 1240029 | 424001 | 77217 | ...
16lb ... 1062882 | 216513 | 19683 | ...
```

- Lower bound 19683, upper bound 77217. The cell is not an '=' entry.
- 23328 > 19683 (margin 3645) and 23328 <= 77217.
- The notes under the table list no improvement to A3(16,5), lower or upper. The upper-bound note by Gijswijt, Schrijver and Tanaka covers A3(12..15,5) but not (16,5).

Literature search, done on the day (`seek search` and readings): web queries for A3(16,5), ternary codes of length 16 with minimum distance 5, arXiv lower bounds on ternary codes, and Zenodo ternary codes of length 16 and distance 5. Nothing reported a value of 19684 or more for this cell. The journal version of Laaksonen and Östergård, "New lower bounds on q-ary error-correcting codes" (Aalto repository copy), Table 1, row 16 lb, also gives 19683 at d = 5. Laaksonen's results page and the GitHub repositories owhs/code-table-improvements and AlexOnGidhup/improved-code-bounds (its codes/ folder has covering/, packing/ and unconfirmed/, and packing/ holds only A3_15_5__8748.txt, N_2_12_7__171.txt and N_3_11_7__116.txt) give no A3(16,5) value. I found nothing at or above 23328.

## 4. Package statements

Scope sentence ("## What", first paragraph): 23328 distinct words of length 16 over {0,1,2}, minimum distance 5, above 19683 and not above 77217, from the table fetched at the stated time. Everything in it is established by sections 2 and 3. It claims no more than that.

Credits: the page says "The table above is the one from A.E. Brouwer, H.O. Hämäläinen, P.R.J. Östergård & N.J.A. Sloane, Bounds on Mixed Binary/Ternary Codes, IEEE Trans. Inf. Th. 44 (1998) 140-161", followed by subsequent improvements, none for this cell. README.md "## Credits" credits that paper with the same authors, title, volume, year and pages, and credits A. E. Brouwer for the table page. RECORD.md quotes the page sentence accurately.

Words: a search of every file for "solved", "first ever", "breakthrough", "world record" and similar found nothing.

Own structural checks (standard-library script in my scratch folder, run on this machine):

```
A n 14 rank 8 size 6561 min wt 5 zero places []
 A weights {0: 1, 5: 140, 6: 280, 7: 508, 8: 1120, 9: 1344, 10: 1540, 11: 868, 12: 616, 13: 112, 14: 32}
D7 n 16 rank 7 size 2187 min wt 5 zero places [0, 1, 2]
D6z n 16 rank 6 size 729 min wt 5 zero places [0, 1, 2, 7]
D7 == 000 + (subcode of A zero at 0, place 0 deleted): True
D6z == words of D7 zero at place 7: True
D6z subset of D7: True
D7 cosets 19683 bad (incl. D) 9375 good 10308
D6z cosets 59049 bad (incl. D) 14265 good 44784
object: words 23328 D6z cosets 32 sizes {729}
own smallest-word reps equal coset_reps.txt: True
coset_reps + D6z equals the object as a set: True
largest shortening (count, place, symbol): (8748, 2, 1) choices 48
punctured at place 0 distinct 23328
sorted file: True
```

A separate count shows that place 0, symbol 2 gives 8748 words. It is one of five choices tied at 8748 (place 0 symbol 2; place 1 symbols 0 and 1; place 2 symbols 0 and 1). So "the largest of the 48 choices" is correct, with a tie. The neighbouring-cell table values match the live page: 7929 for A3(15,5), 83106 for A3(15,4) and 216513 for A3(16,4). The neighbouring cells are correctly marked as not claimed. The cited GitHub file codes/packing/A3_15_5__8748.txt exists, and its only commit is dated 2026-11-25. The separate A3(15,5) >= 10206 claim is plainly described as a separate claim and is not in this package.

Rebuild (how-we-built-it/rebuild.sh, run on a copy on the Linux x86-64 machine above, nice 10, one process at a time): every step reproduced. Step 1 reached `code ok, iters 17050` with the stated weights. All three generator files are equal. Step 3 found 10 cosets first at it=63944, and its sha256 5e9704...df54 matches. The step 5 log equals logs/original-step5.log line for line: 31 cosets at it=1254, 32 at it=5011 (line 7 of the original log, the last "written" line), and `done: best=32` after 1000000 steps. Step 5 output equals the object byte for byte. coset_reps.txt was recomputed, and expand.py rebuilt the object. Last line PASS, exit 0. My run measured "CPU seconds of all steps (user+system): 406.7" on a loaded machine. The 591.9 stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md is the figure in logs/rebuild-run.log, so (b) holds. Wall time 2026-12-10T03:40:10Z to 03:46:57Z. Nothing was left running.

Checks (a) to (f):
- (a) All linear codes come from lingen.py (seed 2) and mkD.py, and the coset sets come from caytabu.c and caykf.c. The rebuild regenerated all of them and checked them against the package files. No copied code was found.
- (b) The run times agree with the logs (see above).
- (c) Every count I could check agrees with the logs and with what the code computes: 3^9 and 3^10 cosets, 9375/10308 and 14265/44784, seeds 2/1/1, step limits 30000/200000/1000000, targets 30/60, 10, 30 and 32 cosets, 21870/22599/23328 words, steps 17050/63944/1254/5011, the 48 shortening choices and 8748. The descriptions of caytabu.c and caykf.c in COMMANDS.md (tabu 7 to 16 steps, drop 3 after 20000 steps with tabu 50, tenure 5 + rnd(10) + 1.0 f, status line every 2000 steps) match the source.
- (d) Runs outside the package (other step 5 runs, the original copy of caykf.c "kept under another folder", the separate A3(15,5) claim) are each stated plainly as not part of the package. The only unexplained outside reference is the header comment in caykf.c, "the kftabu move rule". It names a search rule by label, not a file. It is presented neither as part of the package nor as a file in it, and the rule itself is described in the same comment and in COMMANDS.md. Not material.
- (e) A case-insensitive search of every file, logs included, for AI systems, models or companies, local absolute paths, host names and user names found none. The only pattern hits were inside the word "improvement(s)".
- (f) Build flags are `cc -O2` only. No -march=native or similar.

## Problems found

None material. Two minor wording points:
1. caykf.c's comment refers to "the kftabu move rule" without explaining the label.
2. RUN_IT_YOURSELF.md says "591.9 CPU seconds in all, compiling included". COMMANDS.md says more precisely that the checks after step 5 are not counted. The figure itself matches the log.

## Reasoning

The bank criterion text matches the brief exactly. The object is an explicit list of 23328 distinct words over {0,1,2}^16. An independent all-pairs check written by me confirms minimum distance 5 on all 272086128 pairs. 23328 is strictly greater than the live lower bound 19683 of a non-'=' cell and does not exceed the upper bound 77217. Neither the page's notes nor my search on the day shows this improvement or a larger value. The package's factual statements check out against the object, the programs, the rebuilt run, the logs and the live page. Its scope sentence and credits claim no more than is established.

pass: true
