# CRITERION verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T05:20:49Z

## 1. Bank entry

- Fetched once with curl at 2026-12-12T04:58:46Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id brouwer-qary-unrestricted-a3-a4-a5. A program compared its `success_criterion` (604 characters) and `verification_method` (164 characters) with the two quoted passages of the review brief: both `equal`, character for character.

## 2. My own all-pairs check (written from the definition before I opened verify-it-yourself/)

numpy script in my scratch folder (one-hot encoding of the words, agreements by matrix product in blocks, every pair i < j counted, no sampling), run on a Linux x86-64 machine (Python 3.13.5, numpy 2.5.5, gcc 14.2.0), 2 threads, niced:

```
sha256 ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8
header lines 1 blank/other lines 1 last line empty True
M 24057 distinct 24057
pairs checked 289357596 expected 289357596
distance histogram {5: 1355940, 6: 4157487, 7: 9235701, 8: 22440807, 9: 39066381, 10: 56457405, 11: 58703454, 12: 49533363, 13: 30882627, 14: 13572522, 15: 3510135, 16: 441774}
min distance 5
```

Every word has length 16 and only symbols 0, 1, 2 (asserted). Result: sha256 as claimed, M = 24057 distinct words, minimum distance 5. The word lines are in C sort order (`sort -c` passed); the file has one `#` description line.

Only after this did I read and run the package's checker (`sh verify-it-yourself/run_checks.sh`, on the Linux machine, 88 s wall). Last line `PASS`; its output equals, line for line, the expected block in RUN_IT_YOURSELF.md and the first block of verify-it-yourself/RECEIPTS.md. I confirmed separately that words 6075 and 15309 (counting from 0, header excluded) are at distance 5. The checker's logic is sound: two distinct words at distance at most 4 agree after deleting some 4 places, and all 1820 sets are tried.

## 3. The live table cell, notes and literature

- Fetched once with curl at 2026-12-12T04:58:47Z: https://aeb.win.tue.nl/codes/ternary-1.html, HTTP 200, Last-Modified Fri, 04 Dec 2026 09:52:01 GMT, ETag "2870-661cbd3eb07b7", Content-Length 10352, sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef. This is the same page, byte for byte, as the one recorded in the-record-we-beat/RECORD.md (same sha256, ETag and length).
- My parse of the rows: `16ub` d = 3..15: 1240029, 424001, **77217**, 27356, ...; `16lb`: 1062882, 216513, **19683**, 6561, .... So for A3(16,5) the lower bound is 19683, the upper bound 77217, and the cell is a number, not '='. The three page-source lines quoted in RECORD.md appear verbatim in my copy. The table stops at n = 16.
- 24057 > 19683 (strictly, margin 4374) and 24057 <= 77217.
- Notes under the table: I read the whole text after "The table above is the one from A.E. Brouwer, H.O. Hämäläinen, P.R.J. Östergård & N.J.A. Sloane, Bounds on Mixed Binary/Ternary Codes, IEEE Trans. Inf. Th. 44 (1998) 140-161. with the following subsequent improvements:". No improvement listed there names A3(16,5).
- Literature search on the day (from 2026-12-12T05:01:30Z, web search through a search dispatcher, five queries covering arXiv, Zenodo and the general web for A3(16,5) and ternary codes of length 16 and minimum distance 5). It found no value at or above 24057. The results that give a value for this cell give 19683. I also read the peer-reviewed version of Laaksonen and Östergård, "New lower bounds on q-ary error-correcting codes", Cryptogr. Commun. 11 (2019) 881-889 (from its university repository, HTTP 200). Its Table 1 lists A3(16,5) as 77217 / 19683, both unmarked, and the table states "Unmarked bounds are from Brouwer, Hämäläinen, Östergård, Sloane [6]". I also listed every file of the two public GitHub repositories of code-bound improvements that the search returned. Neither has a file for A3(16,·). One of them holds codes/packing/A3_15_5__8748.txt, committed 2026-11-25T09:56:50Z.
- One request was refused: a plain curl for the 1998 paper's PDF at neilsloane.com answered HTTP 403. As the rules require, I did not retry. The 2019 paper above settles the same point, which is where this cell's bounds come from.

## 4. The package against the facts

Scope sentence (first paragraph under "## What"): it claims 24057 distinct words of length 16 over {0,1,2} with minimum distance 5, above the lower bound 19683 and not above the upper bound 77217 of the cell as fetched at 2026-12-12T04:34:39Z. Every part is established by sections 2 and 3. It claims nothing more.

Credits: the table's author is credited (A. E. Brouwer, with the page URL). The source of the present bounds is credited as the page credits it: the 1998 paper of Brouwer, Hämäläinen, Östergård and Sloane, with no later note for this cell. The 2019 paper independently confirms that both bounds of this cell are from that 1998 paper. None of the words "solved", "first ever", "breakthrough" or "world record" appears in any file. The word "record" appears only in the required folder name the-record-we-beat/ and in RECORD.md.

Rebuild: I ran `sh how-we-built-it/rebuild.sh` on the Linux machine (cc = gcc 14.2.0, Python 3.13.5 with numpy 2.5.5, niced). Last line `PASS`. Generator A was regenerated from seed 2 (`code ok, iters 17050`, same weight distribution), then 00A and H8 = subcode 8 were regenerated. The step 4 log equals logs/step4-earlier-replay.log line for line. The step 4 code equals the object without its header byte for byte (sha256 80ce9290d567fe3edf4c42bcbcd7d49132766283ea627dc2acc32c7e5bb9011a, which I also got from the object with its `#` line removed). The reps.py and expand.py round trip also passed. My output differs from logs/rebuild-run.log in one line only: `CPU seconds of all steps (user+system): 42.1` here against 44.3 in the log, as expected on a different machine.

Independent counts (my own numpy script, not the package's programs):

```
A shape (8, 14) distinct words 6561 min weight 5 (weights 5:140 6:280 7:508 8:1120 9:1344 10:1540 11:868 12:616 13:112 14:32)
00A shape (8, 16) distinct words 6561 min weight 5
H8 shape (7, 16) distinct words 2187 min weight 5
00A = 00+A rows: True
number of hyperplanes 3280 v[8]= (0, 0, 0, 0, 0, 1, 1, 1)
H8 from gen file == H_v for v[8]: True 2187
bad cosets incl H8 10905 good 8778
object cosets 11 sizes {2187} H8 (syndrome 0) among them: False
incompatible coset pairs among object cosets 0
reps count 11 reps syndromes == object syndromes True
reps are smallest words: True
shortening max 8748 at (0, 0) count (0,0)= 8748 choices 48 all maxima [(0, 0), (0, 2), (1, 1), (1, 2)]
shortened distinct 8748
punctured place 0 distinct 24057
```

Each of these matches the README, COMMANDS.md and HOW_WE_FOUND_IT.md: 6561 words in 00A, 3280 subcodes, v = (0,0,0,0,0,1,1,1) for number 8, 2187 words in H8, 10905 bad and 8778 good cosets, 11 cosets, H8 not among them, and 8748 for the shortened code. 8748 is the largest of the 48 choices. Symbol 0 in place 0 is one of four choices that tie at that value, so the wording "the largest" is correct.

Step numbers and settings: seed 1, 50000 steps, target 11, `tt=5+rnd(10)+1.00*f`, 9 cosets at it=13, 10 at it=32690 and 11 at it=32697 all agree with the log. For step 1, seed 2, 30000 steps and `iters 17050` agree with the log and with the rebuild. The neighbouring-cell table lower bounds 7929 (A3(15,5)), 83106 (A3(15,4)) and 216513 (A3(16,4)) agree with my copy of the page. The description of caykf.c in COMMANDS.md matches the source: tabu tenure set after the drop and before the add, aspiration on a new lowest f, the 0/1/2-conflict buckets and the 4096-sample fallback when adding, the 2000-step status line, the xorshift RNG, no clock reads, and representatives in the non-pivot places.

Statements about other repository items: pull request 1402 (title "A3(15,5) >= 10206 (table 7929)") is merged, at 2026-12-10T19:59:45Z. Pull request 1403 ("A3(16,5) >= 23328") was open with 0 reviews and 0 comments when I read it, both read-only through the public API. Its object file has 23328 words and 0 words in common with this object. Its gen_A_14_8_5.txt is byte-identical to this package's. Its header describes it as a union of 32 cosets of a linear [16,6,5] code. All of this matches the README.

(a) No copied code: every linear code and the coset set are regenerated by the package's own programs from seeds, as shown by the rebuild.
(b) Run times: 44.3 CPU seconds is stated in README.md, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md, and logs/rebuild-run.log says 44.3. COMMANDS.md says correctly that the logs record no other run times. The checker's "a few minutes" agrees with my 88 s.
(c) Counts: see above. The sweep statement in HOW_WE_FOUND_IT.md is checked in section 5.
(d) Runs not in the package are named as such: the original run, of which only the last line was kept; the exact maximum-clique search; the unfinished sweep; and the longer runs. HOW_WE_FOUND_IT.md is headed "contributor text, unverified". No file names a missing script or file as if it were present. One minor observation: the header comment of caykf.c calls its move rule "the kftabu move rule", a name for something not in the package. It is a description, not a file reference, and it is not material.
(e) I searched every file, logs included, for AI system, model and company names, host names, user names, local absolute paths and e-mail addresses: none found.
(f) Build flags: `cc -O2` only, with no -march=native or similar. CC can be overridden.

Not verifiable by me and not needed by the criterion: the claimant's build environment (Debian 12, gcc 12.2.0, Python 3.13.18, numpy 2.5.4) and the Date header of the claimant's own fetch. The rebuild reproduced byte for byte on a different toolchain.

## 5. Sweep statement in HOW_WE_FOUND_IT.md

HOW_WE_FOUND_IT.md says that among the first 62 subcodes, numbers 8, 11, 12, 18 and 21 reached 11 cosets with the step 4 search (seed 1, 50000 steps, target 11), and that runs with 300000 steps and target 13 on those five found no 12th coset. I compiled caykf.c on the Linux machine, wrote the subcodes with hyp.py and ran the step 4 search on subcodes 0 to 61, one core, niced. Results: 62 runs; 45 ended at 9 cosets, 12 at 10 cosets, and exactly 5 at 11 cosets: numbers 8, 11, 12, 18 and 21 (each `done: best=11 cosets words=24057`). Then the five runs with 300000 steps and target 13 (two at a time): all five ended `done: best=11 cosets words=24057`, so none found a 12th coset. Both statements are reproduced. I did not check the exact maximum-clique search, which the package says is not included.

## Problems found

none material. Observations that do not affect the verdict: the code comment "the kftabu move rule" in caykf.c names a rule that is not otherwise described in the package; one public PDF request (HTTP 403) was not retried, and the point it would have settled was settled by another source; the claimant's build environment cannot be checked by me.

## Reasoning

The object is an explicit list of 24057 distinct ternary words of length 16. My own exhaustive all-pairs check gives minimum distance 5. The live cell's lower bound is 19683, re-fetched today and byte-identical to the claimant's fetch. The cell is not '=', and its upper bound 77217 is respected. Neither the page's notes nor my literature search shows a value at or above 24057. The bank criterion holds word for word. The package's statements that I could check against the object, the logs, the programs, the live page and the public repository all agree. The scope sentence claims no more than is established, credits are given as the page gives them, and the hygiene checks (a) to (f) pass.

pass: true
