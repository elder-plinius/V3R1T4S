# REPRODUCE verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(15,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:28:12Z

## 1. Own check of the object (written from the definition before reading verify-it-yourself/)

My checker (mycheck.py in my scratch folder, numpy, run on a Linux x86-64 machine with Python 3.13.5 and numpy 2.5.5) reads object/A3-15-5-10206words.txt, skips the one `#` line, checks length 15, alphabet {0,1,2}, distinctness, and computes the Hamming distance of every pair (blocks of 512 rows against all rows, no sampling). Output:

```
sha256 fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d
header lines 1 word lines 10206
bad length 0 bad symbols 0
distinct 10206
pairs 52076115 counted 52076115
min distance 5
histogram {5: 535086, 6: 1317303, 7: 2801547, 8: 6177546, 9: 9194877, 10: 11505807, 11: 9718299, 12: 6772410, 13: 3059613, 14: 876987, 15: 116640}
RESULT OK M = 10206
```

The sha256 (also `shasum -a 256` on this machine: fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d), the word count 10206 and the minimum distance 5 agree with README.md and INDEX.csv. All 52076115 = 10206*10205/2 pairs were counted. I read verify-it-yourself/check_qary.py only afterwards (deletion-based exact test); I did not need it.

## 2. The live table cell

One plain curl request to https://aeb.win.tue.nl/codes/ternary-1.html at 2026-12-10T03:25:18Z (headers and body in my scratch folder):

- HTTP status 200; Date: Thu, 10 Dec 2026 03:25:19 GMT; Last-Modified: Fri, 04 Dec 2026 09:52:01 GMT; Content-Length: 10352 (10352 bytes received); ETag "2870-661cbd3eb07b7"
- sha256 of the body: 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef, the same as recorded in the-record-we-beat/RECORD.md (the page has not changed since the claimant's fetch).

Header row: an empty cell, then d = 3, 4, 5, ..., 15. Rows from the source:

```
15ub </TD><TD></TD><TD> 434815 </TD><TD> 149585 </TD><TD> 29213 </TD> ...
15lb </TD><TD></TD><TD> 354294 </TD><TD> 83106 </TD><TD> 7929 </TD> ...
```

So for d = 5: lower bound 7929, upper bound 29213 (not an `=` entry). Notes under the table naming this cell: "A3(15,5) ≥ 7812" (Laaksonen & Östergård, ICMCTA 2017), "A3(14,8) ≥ 123, A3(15,5) ≥ 7929 (Oscar Sanchez, email, 2026-10-17)" and "A3(15,5) ≤ 29213" (Gijswijt, Schrijver, Tanaka). No note mentions 10206 or any value above 7929 for this cell. Check: 7929 < 10206 <= 29213 holds (margin 2277).

## 3. Rebuild

Copied the package to a Linux x86-64 machine (x86_64; cc = gcc (Debian 14.2.0-19) 14.2.0; Python 3.13.5 with numpy 2.5.5, from a venv put first on PATH) and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy, with nice and nohup. It ends in `PASS`. Its output differs from how-we-built-it/logs/rebuild-run.log in exactly one line (diff):

```
29c29
< CPU seconds of all steps (user+system): 45.7
---
> CPU seconds of all steps (user+system): 88.6
```

Every other line is identical, including: step 1 `code ok, iters 17050` with the stated weights; all three generator files regenerated and equal to the package copies; step 3 `good cosets: 1568`, `159424 edges`, `branch and bound: nodes 1993 (optimal)`, `result: cosets=4 words=8748 exact=1`, sha256 9cc3325911f6e558068d99dcfef6ffee221c9fc7907e4c66084ab231e474fe76; step 4 `1093 hyperplane subcodes written`, subcode 185 equal to gen_H_15_6_5.txt; `step 5 log equals how-we-built-it/logs/original-step5.log, line for line`; `step 5 output equals the object (without its first line), byte for byte`; coset representatives equal coset_reps.txt; code expanded from them equals the object.

Reading how-we-built-it/:

- Self-contained: rebuild.sh uses only how-we-built-it/ (two C files, five Python scripts, generator files, coset_reps.txt, logs/original-step5.log) and object/; it works in a mktemp folder removed on exit, uses no network, and needs only a C compiler and Python 3 with numpy.
- Step 5 log: equal to logs/original-step5.log (cmp in rebuild.sh, reported equal in my run).
- lingen.py: random.Random(SEED); one random entry of P changed to a different symbol per step; kept if cost does not rise, else with probability 0.02; stops at cost 0 or after STEPS. Matches COMMANDS.md.
- padgen.py: row-reduces, shortens on the first row/column, prepends zero places; deterministic. Matches.
- hyp.py: enumerates v in lexicographic order with first nonzero entry 1 and writes a basis of { mG : m.v = 0 }; deterministic. Matches.
- cayclique.c: bad cosets from all vectors of weight < d; graph on good cosets other than C; 200 seeded greedy runs; branch and bound with greedy-colouring bound and node limit; xorshift seeded from SEED, no clock. Matches.
- caykf.c: swap moves (out: mostly members with the most conflicts; in: sampled non-members, ties broken at random), tabu on the swapped-out coset for TT0 + rnd(TTR) + TTF*f steps with aspiration on a new lowest f, writes the union whenever f = 0 at a new largest size, then adds a low-conflict non-member; stops at STEPS or TARGET; status line every 2000 steps. Randomness only from the seeded xorshift; no clock; only environment variables read are KF_TT0, KF_TTR, KF_TTF, which rebuild.sh unsets and whose defaults (5, 10, 1.0) appear in the log's first line. Output order: per coset, words with the representative in the non-pivot places; rebuild.sh sorts with LC_ALL=C before comparing.
- Minor descriptive imprecisions, not affecting reproduction: when no non-member with at most 2 conflicts exists, caykf takes the first minimum among 4096 random samples rather than a random one among ties; the tenure's f term uses f after the swapped-out coset is removed. HOW_WE_FOUND_IT.md names a program how-we-built-it/caytabu.c that is not in the package; the stated construction does not use it.
- CPU time: 88.6 CPU seconds is the value in logs/rebuild-run.log and in README.md/COMMANDS.md, so the statement agrees with the log. My replay took 45.7 CPU seconds (same bash `times` measure, compiling included) on a different machine.
- Comparison with the object: `grep -v '^#' object/... | cmp -s - step5.txt`, i.e. byte for byte against the object without its single `#` line. Honest.

## 4. Independent checks of README.md's step statements (own code: myalg.py and mybad.py in my scratch folder)

Output of myalg.py (own rank, span, nullspace and syndrome code; the step 3 code was produced by compiling the package's cayclique.c in my folder and running it on gen_D_15_7_5.txt, seed 1, node limit 2000000, giving the same 1568 / 159424 / 1993 nodes output):

```
A: n=14 rows=8 rank=8 words=6561 d=5 zero places=[]
  weight distribution {0: 1, 5: 140, 6: 280, 7: 508, 8: 1120, 9: 1344, 10: 1540, 11: 868, 12: 616, 13: 112, 14: 32}
D: n=15 rows=7 rank=7 words=2187 d=5 zero places=[0, 1]
H: n=15 rows=6 rank=6 words=729 d=5 zero places=[0, 1]
A generator systematic [I|P]: True
D equals 00 + shortened A (place 0): True 2187
H inside D: True
number of v (hyperplane subcodes): 1093
v at index 185: (0, 1, 0, 2, 1, 0, 1)  H_v equals H: True
indices whose H_v equals H: [185]
D: cosets 3^8 = 6561, cosets holding a word of weight < 5: 4993, without: 1568 (low-weight vectors 25931)
H: cosets 3^9 = 19683, cosets holding a word of weight < 5: 10137, without: 9546 (low-weight vectors 25931)
good cosets of D other than D: 1568  edges: 159424
clique of 3 good cosets exists: True  clique of 4 good cosets exists: False
reps: 14  distinct H-cosets among reps: 14  union size: 10206  equals object: True
H-cosets touched by object: 14  each full: True
reps are smallest word of each coset: True
object cosets pairwise compatible: True
step 3 code words: 8748  distinct: 8748  sha256 sorted: 9cc3325911f6e558068d99dcfef6ffee221c9fc7907e4c66084ab231e474fe76
step 3: D-cosets 4 each full True  contains D True | H-cosets 12 each full True
H-cosets shared by step 3 code and object: 2
step 3 words in object: 1458
```

(One further line of myalg.py, "object cosets all good", was a wrong test of mine: members of a coset union need not have minimum weight 5, only their differences. mybad.py shows the 14 object cosets have minimum weights [4, 4, 5, 5, 1, 6, 6, 6, 6, 6, 5, 5, 6, 5]; this is consistent with distance 5, which depends only on differences and on H's minimum distance 5, and is confirmed by the all-pairs check in section 1.)

Statement by statement:

- Step 1, A is a linear [14,8,5] code with generator [I | P], weights as in the log: confirmed.
- Step 2, D is the subcode of A that is 0 in place 0, place deleted, with two zero places in front; [15,7,5], 2187 words, 0 in places 0 and 1: confirmed (set equality).
- Step 3, 1568 good cosets of D other than D, 159424 edges: confirmed by my own count. Largest set is 3 good cosets: confirmed independently (my neighbourhood search finds a clique of 3 and no clique of 4), so the start code is 4 cosets of D, 8748 words, sha256 as stated: confirmed. It is a union of 4 cosets of D and of 12 cosets of H: confirmed.
- Step 4, 1093 dimension-6 subcodes H_v in the stated order, number 185 has v = (0,1,0,2,1,0,1) and equals gen_H_15_6_5.txt (no other index gives H); H is [15,6,5], 729 words, inside D, zero in places 0 and 1: confirmed.
- Step 5, 10137 of the 19683 cosets of H hold a word of weight below 5 (zero coset included), 9546 do not: confirmed.
- The object is exactly the union of r + H over the 14 words of coset_reps.txt, 14 distinct cosets, 14 x 729 = 10206 words, each representative the smallest word of its coset, the 14 cosets pairwise compatible: confirmed.
- The object shares 2 of the start code's 12 H-cosets (1458 words); README.md says the search was started from the step 3 code and does not claim a larger overlap, so there is no contradiction.
- Step numbers: logs/original-step5.log has `it=126 cosets 13 = 9477 words written`, `it=129 cosets 14 = 10206 words written`, best=14 at every status line through it=50000 and `done: best=14 cosets words=10206`; my replay reproduced this log exactly: confirmed.

## Problems found

None that affect the claim. Minor documentation points only: HOW_WE_FOUND_IT.md mentions a caytabu.c that the package does not contain (not used by the construction), and two small details of caykf.c's move rule are described loosely in COMMANDS.md (see section 3).

## Reasoning

The object is a set of 10206 distinct ternary words of length 15 with minimum distance 5, by my own exhaustive all-pairs computation, with the stated sha256. The live table, fetched by me and identical byte for byte to the claimant's snapshot, gives 7929 <= A3(15,5) <= 29213 with no `=` and no note giving a larger lower bound, so 7929 < 10206 <= 29213. The rebuild, run from a copy of the package with only its own files, ends in PASS and reproduces the original step 5 log and the object byte for byte; every structural statement in README.md about the five steps checks out with my own code. Every check in the REPRODUCE role holds.

pass: true
