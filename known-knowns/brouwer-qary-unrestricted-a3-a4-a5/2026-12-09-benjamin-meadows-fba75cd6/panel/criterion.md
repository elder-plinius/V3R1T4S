# CRITERION verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(15,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:35:01Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-10T03:31:34Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2 (6427050 bytes). Exactly one entry has id brouwer-qary-unrestricted-a3-a4-a5. A script in my scratch folder compared its fields with the text quoted in the brief:

```
matches 1
success_criterion identical 604 604
verification_method identical 164 164
```

## 2. My own all-pairs check (written before I read verify-it-yourself/)

A standard-library script in my scratch folder reads the file, skips the `#` line, and checks that every word has length 15 and uses only the symbols 0, 1, 2. It then checks that the words are distinct and computes the Hamming distance of every pair, with no sampling. Each word is encoded one-hot, 3 bits per place, so the distance of a pair is popcount(xor)/2.

```
sha256 fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d
M 10206 distinct 10206
pairs 52076115 expected 52076115 min_distance 5 pairs_below_d 0
```

Mutation check of my script: in a copy of the object, one word was changed so that it lies at distance 4 from another word. On that copy the script reported `min_distance 3 pairs_below_d 18`, so it does reject a bad code. Only after this did I run the claimant's checker (verify-it-yourself/check_qary.py and planted_bugs.py). Its output matched RUN_IT_YOURSELF.md and RECEIPTS.md: PASS, the three planted bugs were rejected, and the Golay code was accepted. I also confirmed separately that words 2754 and 2917 are at distance 5.

## 3. Live table cell, notes and literature

One plain curl request to https://aeb.win.tue.nl/codes/ternary-1.html at 2026-12-10T03:31:35Z: HTTP 200, 10352 bytes, sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef. This is the same sha256 that the-record-we-beat/RECORD.md records for the claimant's fetch, so the page has not changed since that fetch. The `15ub` row gives d=5 as 29213, and the `15lb` row gives d=5 as 7929. Neither is an `=` entry. 7929 < 10206 <= 29213.

The notes under the table name this cell only in these places: "A3(15,5) ≥ 7812" (Laaksonen and Östergård, ICMCTA 2017), "A3(14,8) ≥ 123, A3(15,5) ≥ 7929 (Oscar Sanchez, email, 2026-10-17)", and "A3(15,5) ≤ 29213" (Gijswijt, Schrijver and Tanaka). No note gives a value at or above 10206.

Literature search on the day, using several web queries that cover arXiv and Zenodo, for A3(15,5) and for ternary codes of length 15 with minimum distance 5. Two public values turned up: the GitHub repository AlexOnGidhup/improved-code-bounds with A_3(15,5) >= 8748, and the repository owhs/code-table-improvements with 7929. Both are below 10206, and the package already names the first. I found nothing on arXiv or Zenodo with a value at or above 10206.

## 4. Package statements checked against the object, logs, programs and live pages

**Rebuild.** I ran how-we-built-it/rebuild.sh on a Linux x86-64 machine (Debian 13, cc (Debian 14.2.0-19) 14.2.0, Python 3.13.5, numpy 2.5.5). It ended in `PASS`. Every line of its output equals how-we-built-it/logs/rebuild-run.log except the CPU-time line: my replay reported `CPU seconds of all steps (user+system): 44.0`, and the log records 88.6. The CPU time depends on the machine and its load, and every run time stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md (88.6 CPU seconds) agrees with the log. The step 5 log reproduced how-we-built-it/logs/original-step5.log line for line, and the step 5 code equals the object byte for byte.

**Counts recomputed independently** by a separate standard-library script in my scratch folder:
- A is [14,8,5]. Its weight distribution equals the step 1 output line.
- D is [15,7,5] with 2187 words and is 0 in places 0 and 1. It equals "the subcode of A that is 0 in place 0, place deleted, two zeros in front".
- H is [15,6,5] with 729 words and lies inside D.
- The vector v = (0,1,0,2,1,0,1) has index 185 in the stated order, and H_v built from gen_D equals the span of gen_H.
- D has 6561 cosets: 4993 bad and 1568 good, with 159424 compatible pairs among the good ones.
- H has 19683 cosets: 10137 bad (H included) and 9546 good.
- The object is exactly 14 complete cosets of H, and their smallest words equal how-we-built-it/coset_reps.txt.
- There are 45 (place, symbol) choices for shortening, and the largest gives 4374, at (0,1). (1,0) ties with it, and the README's "the largest" is still correct.
- Deleting any one place leaves the 10206 words distinct.

**Step 3 code and the external code.** I re-ran cayclique on gen_D. Its output was `cosets=4 words=8748 exact=1`, with sha256 9cc3325911f6e558068d99dcfef6ffee221c9fc7907e4c66084ab231e474fe76, as stated. I fetched the external file https://raw.githubusercontent.com/AlexOnGidhup/improved-code-bounds/main/codes/packing/A3_15_5__8748.txt once: HTTP 200, sha256 0436fdad34b4d472406be5eda489693955c770c4fe8051f549370095e9ab085f, as stated.
- It shares 6 words with the step 3 code and 7 with the object, as stated.
- One GitHub API request lists commit 687d880785a8, dated 2026-11-25, as the one that added the file, as stated.
- The step 3 code is not a subset of the object. The package does not claim it is: the tabu search swaps cosets out.

**Run settings.** Every stated setting agrees with the code and the logs: seed 2 and 30000 steps (step 1); 200 greedy runs, seed 1 and node limit 2000000, finishing after 1993 nodes (step 3); seed 1, 50000 steps and target 999 (step 5); 13 cosets at step 126 and 14 at step 129; tabu tenure 5 + 0..9 + f; a status line every 2000 steps. These were checked against cayclique.c, caykf.c, lingen.py and the two logs.

**(a) No code made by someone else is copied in.** The three generator files and the coset sets are regenerated from seeds by the package's own programs (the rebuild compares all of them), and the step 3 code differs from the external 8748-word code.

**(d) Runs and files outside the package are named as such.** "Other runs ... their logs are not part of this package", "a copy of caykf.c kept under another folder", the earlier cayclique version ("No log of that earlier run is kept") and "A separate claim filed at the same time, A3(16,5) >= 23328" are each stated plainly as outside the package. No file names a script or file that is missing from the package as if it were present.

**(e) No AI names, host names, user names or local paths.** A case-insensitive search of every file, logs included, found no AI system, model or AI company, no host name, no user name and no local absolute path. The only hit was "mpro" inside the word "improved".

**(f) Build flags are portable.** The only flags are `cc -O2`. No -march, -mtune or native flag appears.

**Scope sentence and credits.** The scope sentence (first paragraph under "## What") claims only a list of 10206 distinct words with minimum distance 5 that exceeds 7929 and does not exceed 29213 in the cell as fetched, and that is what was established. The credits follow the page:
- the table's author, A. E. Brouwer;
- the present lower bound, "(Oscar Sanchez, email, 2026-10-17)", quoted exactly;
- the earlier bound 7812, to Laaksonen and Östergård;
- the upper bound, to Gijswijt, Schrijver and Tanaka;
- the base table, to Brouwer, Hämäläinen, Östergård and Sloane (1998).

"Not claimed" lists the limits: the code is not optimal, maximality was not checked, the method is not new, and the neighbouring cells are not claimed. No word such as "solved", "first ever", "breakthrough" or "world record" appears anywhere.

## Problems found

None material. Two minor notes:
1. My replay's CPU time (44.0 s) differs from the logged 88.6 s. This is expected variation between machines, and the package's stated time matches its own log.
2. Shortening at (1,0) ties with the stated (0,1) at 4374 words.

## Reasoning

The object is an explicit list of 10206 distinct words over {0,1,2}^15. My own all-pairs check, with no sampling, confirms minimum Hamming distance 5. In the live table, re-fetched today, the A3(15,5) cell is not exact and has lower bound 7929 and upper bound 29213, so M is strictly greater than the lower bound and not above the upper bound. Neither the notes under the table nor my literature search on the day shows a value at or above 10206. Every count, setting, hash and time I could check agrees with the logs and with what the programs compute, and the package does not claim more than this.

pass: true
