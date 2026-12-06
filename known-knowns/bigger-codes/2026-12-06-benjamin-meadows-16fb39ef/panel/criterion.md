# CRITERION verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:22:41Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-06T14:16:53Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, character by character:

```
entries found 1
success_criterion identical 582 582
verification_method identical 413 413
```

## 2. Own all-pairs check (written before I opened verify-it-yourself/)

I wrote my check from the verification method only: each line of object/A-24-4-5-1928words.txt read as a Python int, popcount via bin(x).count('1'), a distinctness check through a set, and popcount(x ^ y) for every one of the M(M-1)/2 pairs. Output:

```
sha256 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a
comment lines 1 M 1928
all weight 5
all distinct
pairs 1857628 expected 1857628
min distance 4 hist [(4, 82933), (6, 416169), (8, 850875), (10, 507651)]
PASS
```

Only after this did I read and run the claimant's verify-it-yourself/check_cw.py. It gives the same pair count and the same distance distribution, and its last line is PASS. Note that check_cw.py takes the table bound as a fixed argument (1926) and does not fetch the table again. My own fetch in section 3 covers that step.

## 3. Table cell, mirror cell, upper bound

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-06T14:16:55Z: HTTP 200, sha256 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d, Last-Modified Sun, 06 Dec 2026 10:58:03 GMT, ETag "20135-661f4fbb96d13", 131381 bytes. These are byte-for-byte the same page as the one in the-record-we-beat/RECORD.md (same sha256, Last-Modified, ETag and length).

- Section "Bounds on A(n,4,w)" ("For now, lower bounds only"), row 24, column w = 5: `<td><a href="cwc/d4/a24.4.5.1926H">1926</a><sup>Mea</sup></td>`. The lower bound is 1926, and 1928 > 1926 strictly.
- Mirror cell A(24,4,19): the table lists only w <= n/2 (columns 3 to 15 for d = 4), so A(24,4,19) appears only as this same entry. The complement of the object is an A(24,4,19) code of the same size and the same distances.
- d = 4 is even.
- Upper bound: the d = 4 section prints none. I computed the Johnson bound myself. A(23,4,4) = 419 is printed in the table as exact ("419.", label BJi). Then A(24,4,5) <= floor(24 * 419 / 5) = 2011. The iterated first Johnson bound and a recursion that takes the minimum of both parts at each step also give 2011. 1928 <= 2011.
- arXiv: Echols arXiv:2608.13906 (HTML read, 124 cells parsed, distances 6, 8, 10, 12, 14 only) has no A(24,4,5) or A(24,4,19) entry. Lysenstoen arXiv:2607.19550 (the abstract lists its four cells A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)) has none. For newer papers I searched arXiv for "constant-weight codes" sorted by date (two pages, 100 results, back to 2026-06). Two newer lower-bound papers turned up. Iskandar arXiv:2611.24958 has thirteen cells and A(24,4,5) is not among them. Dzoba arXiv:2610.24025 lists only values from 5558 upward, all above the Johnson bound 2011 for this cell, so none of them can be this cell. The other newer hits are about d = 8 kissing numbers, an upper bound for A(19,6,8), and non-binary or asymptotic topics. This was a keyword search, not an exhaustive survey of arXiv.

The criterion holds: M = 1928 is strictly greater than the shown lower bound 1926, does not exceed the upper bound, d is even, the mirror cell was considered, and no arXiv value for the cell is 1928 or more.

## 4. Package statements

Scope sentence (first paragraph under "## What"): it says 1928 distinct words, length 24, weight 5, minimum distance 4, the complement cell, more than 1926 at the 13:54:15Z fetch, and not more than Johnson 2011. Every part is checked true above, and the sentence claims nothing more.

Statements I checked against the object, the logs or live pages:
- 1900 words from shortening at coordinate 18. I downloaded the merged 7891-word A(25,4,6) code once from the repository (known-knowns/bigger-codes/2026-12-04-benjamin-meadows-644da944/object/A-25-4-6-7891words.txt, HTTP 200). Its sha256 is 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d, the stage 1 output hash in rebuild.sh. My own shortening gives 1900 words, sha256 6595c04f9aea628b52f0086b2da17ef5cba7986dce52a79470c574f2b2ce15e6 (the stage 2 hash). It shares 1600 words with the object. Coordinate 18 gives the largest one-coordinate shortening (1900), as HOW_WE_FOUND_IT.md says.
- Stage 3: how-we-built-it/degree1_augment.py, run on my shortening in my scratch folder, makes five exchanges, ends at 1905 words, and its output has sha256 cb3084ecd0d3777c3dd180db90f691f05ddeb0d7ac60b25601f272d0d1904345 (the stage 3 hash).
- Stage 4: I compiled how-we-built-it/mis_otf_replay.cpp with the system C++ compiler (I added a small header shim in my scratch folder) and replayed it. The last line is `tid 0 iter 438390 best 1915 final 1915 tight 44 free 0 swaps 297385 imp 10 perts 4 bad 0`, the output sha256 is 66efad3f2de838cc271d62a069d98e3ac2401f7bdb60c9b6425b5c720404aa9e (the recorded hash), and the replay took 0.66 s real. Stage 5 needs libstdc++, as the package says. Under this machine's other C++ library it diverges (best 15 conflicts), so I did not reproduce stages 5 and 6. That is outside this role.
- 66 words shared with the hosted 1926-word code. I fetched https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1926H once: HTTP 200, sha256 d98acf1ff7dd760b866f07ac6416b7c5ebac6b096fcf22b20da2383d199b656a, Last-Modified Sat, 28 Nov 2026 21:54:52 GMT, both as in RECORD.md. With bit i taken as coordinate i, 66 words are shared (with the reversed order, 57). This matches README.md.
- Logs: stage 1 reached 7891 at iter 1696699, time 231.292 s ("after 231 s"). Stage 4 has 10 `newbest` lines and 1915 at iter 366. Stage 5 has 31 thread-0 `bestconf` lines, one thread-2 line (24 at iter 2683), and its last line is 7 at iter 300088, time 11.8896 s ("11.9 s"). logs/rebuild-run.log has `conflict_edges 7 cover 7 ... validout 1928`. A minimum cover of 7 edges with 7 vertices means the edges are disjoint, as stated.
- Start seconds 1796129326, 1796416484 and 1796417993 convert to 2026-12-01T12:48:46Z, 2026-12-04T20:34:44Z and 2026-12-04T20:59:53Z, as stated.
- The three *.replay.diff files are byte-identical to `diff` of original/*.cpp against *_replay.cpp. The only changes are the start-second argument, the iteration cap, removal of OpenMP and removal of the time fields, as COMMANDS.md says.
- The code descriptions match the sources: a sample of 32 that doubles after 50000 iterations without improvement (patience/2), tabu of 100 to 199 iterations, perturbations of 1 to 6 words, the thread seed formula, CLUSTERFILL, the .best file written on every new global minimum, exchanges that remove one word and add two, and output sorting.
- Pair count 1857628 = 1928 * 1927 / 2, and the distance distribution in RUN_IT_YOURSELF.md matches my check.
- Credits: Brouwer's table; Peter Adel for the 7800-word A(25,4,6) start code (the table says "Ad: Peter Adel, email 2026-11-09 with 13 new codes", the hosted file has Last-Modified 09 Nov 2026, and arXiv:2611.24958 says its codes are recorded under label Ad (Peter Adel)); the Mea entry ("emails, 2026-11-26,27,28, 2026-12-01") for the compared 1926-word code; Echols and Lysenstøen. Each prior code has its source URL and date.
- Words like "solved", "first ever", "breakthrough" and "world record" do not appear in any package text.
- (a) The package holds no code made by someone else. The 7800-word start code is downloaded by how-we-built-it/rebuild.sh and pinned by URL and sha256. The contributor's own 7891-word code is rebuilt, not copied.

## Problems found

None that affect the claim. Minor points:
1. (b) The 344 s replay time in README.md and COMMANDS.md comes from verify-it-yourself/RECEIPTS.md. logs/rebuild-run.log has no timing line, so this time cannot be checked against the logs. Nothing in the logs contradicts it. "The replay of its 438390 iterations takes a few seconds" is consistent with my 0.66 s stage 4 replay.
2. (d) Some sentences refer to things outside this package: in COMMANDS.md, that the stage 5 file "was read 15 s after the run started and the run was stopped about half a minute later" (not in any log); in RECORD.md, "a copy of the page is kept outside this folder" (my fetch has the same sha256, so nothing depends on that copy); in HOW_WE_FOUND_IT.md, the "derived-code closure ... rebuilt 2026-12-05", the runs listed under "What did not work", and a "panel/" folder. HOW_WE_FOUND_IT.md is headed "contributor text, unverified", and none of these sentences bears on whether the object meets the criterion.
3. The comparison names Echols, Lysenstoen and Iskandar, but not Dzoba arXiv:2610.24025. That paper has no value for this cell, so the claim is unaffected.

## Reasoning

The bank text matches the brief exactly. The object is 1928 distinct weight-5 words of length 24 with minimum distance 4, which I verified with my own all-pairs Python int check. The live table cell (same page as the claimant's snapshot) shows lower bound 1926. The mirror cell is the same entry. 1928 does not exceed the Johnson bound 2011, which I computed from the exact A(23,4,4) = 419. No arXiv paper I found lists this cell at 1928 or above. The scope sentence states exactly what is established, and the counts, overlaps, hashes, iteration numbers and log times I could check are all true. The minor points above are references to unlogged events or to material outside the package, and none of them is used to support the claim.

pass: true
