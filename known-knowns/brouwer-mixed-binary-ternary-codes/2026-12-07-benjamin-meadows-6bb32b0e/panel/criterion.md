# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(5,9,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:54:45Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-07T20:52:40Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder walked the JSON for id `brouwer-mixed-binary-ternary-codes` (1 hit) and compared the fields with the brief's quoted text by string equality:

```
hits 1
sc equal True
vm equal True
```

The success_criterion and verification_method match the brief character for character.

## 2. Own all-pairs check (written from the definition before I read verify-it-yourself/)

My script reads object/N-5-9-7-78words.txt, skips the `#` description line and blank lines, and checks length 14, symbols in {0,1} for places 1-5 and in {0,1,2} for places 6-14, distinctness, and the Hamming distance of every pair (no sampling). Output:

```
sha256 6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b
non-word lines 2 [(0, '# N(5,9,7) >= 78: 78'), (79, '')]
M 78 alphabet/length violations 0 distinct 78
pairs 3003 min distance 7 hist {7: 1092, 8: 528, 9: 504, 10: 456, 11: 264, 12: 87, 13: 72}
```

The sha256 matches the claim. M = 78, all distinct, minimum distance 7, and m = 5 >= 1, n = 9 >= 1. After that I ran `sh verify-it-yourself/run_checks.sh`. It printed the same sha256 and the same distance distribution, rejected all three planted bugs, and ended with `PASS`.

## 3. Live table and literature

One curl request to https://aeb.win.tue.nl/codes/23codes.html at 2026-12-07T20:52:42Z: HTTP 200, 51986 bytes, sha256 c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1. This is byte-identical to the page sha256 recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

A parser in my scratch folder read the "d = 7" table. Header row: `m\n, 0, 1, ..., 14` (rows are m binary places, columns are n ternary places). Row m = 5:

```
row m=5 cells by n: [(0, '1'), (1, '1'), (2, '2'), (3, '2'), (4, '3'), (5, '6'), (6, '12'), (7, '21-28'), (8, '39-72'), (9, '73-174')]
N(5,9,7) cell: '73-174'
```

The page source has `<td>73-<font color="purple">174</font></td>`. The notes that name this cell are "The bound N(5,9,7) ≥ 69 follows by explicit construction due to spaik, 2011-06-11." and "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, N(2,9,7) ≥ 19, N(3,9,7) ≥ 30, N(5,9,7) ≥ 73, N(2,11,7) ≥ 77 are due to Oscar Sanchez." So 78 > 73 holds strictly, and 78 <= 174 also holds. The page's d-tables all stop at m + n = 14 (checked by program), so RECORD.md's statement about the m + n = 15 neighbours is true.

Literature search, one request at 2026-12-07T20:53:12Z to the arXiv API (`abs:"mixed binary" AND abs:ternary AND abs:code*`, sorted by submission date, descending): HTTP 200, sha256 1e4bf8e558b2adb37905de7c4bd13e47db6146dc53a7a9b436212e44d027f59f, totalResults 1. The single hit (2026-04-13) is an unrelated quantum-hardware paper. I found no reported value of N(5,9,7) at or above 78. This query was narrow. A journal search beyond arXiv was not part of my role's single search.

## 4. Package statements

Every count and setting below was compared with the logs and also recomputed independently:
- Orbits. My own Python enumeration of {0,1}^5 x {0,1,2}^9 under g1 and g2 as described gives `points 629856 orbits 52668 sizes {3: 36, 12: 52326, 6: 306} admissible 15732 points 187596`. Admissibility was checked over all pairs inside each orbit, so "whose points are pairwise at distance at least 7" is exact. This agrees with README.md, COMMANDS.md, logs/original-run.log and logs/rebuild-run.log.
- Group. Orbits of size 12 exist, and g1, g2 commute with orders 4 and 3, so H has order 12, as stated. The object is closed under g1 and g2 and is a union of 7 orbits (sizes 6 and 12 x 6).
- Group file. Running how-we-built-it/mkspec.py with the generators in rebuild.sh reproduces how-we-built-it/spec.txt byte for byte. spec.txt's permutation line matches the described cycles.
- Search run. I compiled how-we-built-it/orbit_ils.c in my scratch folder and ran it with ILS_ALG=3 ILS_STALL=8000, seed 1, 30000 steps, target 74. Output: `target reached at it=1359`, `done: best=78 words=78`, and the output equals the object without its first line, byte for byte. This matches the logs: seed 1, 30000 steps, step 1359, 78 words, and ball(d-1)=84368, which I recomputed as 84368.
- Code description. The description in COMMANDS.md matches the code: tabu tenure 7..27 for nc > 1000, aspiration rule, drop move, restart after S stalled steps, stop at >= TARGET, lexicographic output, xorshift seeded only from SEED, no clock read.
- Other runs. HOW_WE_FOUND_IT.md and COMMANDS.md summarize them as "15 to 66 words, except g9 (78)" and "h1 and h4 stop at 78 with both seeds; the others give 3 to 54". Both agree with logs/other-groups-seed1.txt and logs/other-runs-seeds2-3.txt. h4 is h1 with the second ternary 4-cycle reversed, as stated.
- (b) Run times. The only stated run time is 6.7 CPU seconds for the replay, in README.md, RUN_IT_YOURSELF.md and COMMANDS.md. It equals the line in logs/rebuild-run.log. The statement that the original logs record no times is true.
- (a) The package holds no code made by someone else (only the claimant's object).
- (d) Every log and file referred to is in the package.
- (e) A grep over the package found no AI system, model or company name, no host name and no absolute path.
- Credits. Oscar Sanchez is credited for the present lower bound 73, and the page's note is quoted in RECORD.md with the page as source. The table's author A. E. Brouwer is credited. The 1998 IEEE Trans. Inform. Theory reference matches the page.
- Wording. None of "solved", "first ever", "breakthrough" or "world record" appears.
- Scope. The scope sentence under "## What" claims exactly 78 distinct words in the stated alphabets with minimum distance 7, above 73 and not above 174 in the cell as fetched. All of that is established above. The "## Not claimed" section rules out optimality, maximality, derived cells and a new method.

## Problems found

None material. Minor notes:
- README.md's "the group and the run are what is new here" is a novelty remark that I could not establish, because the page gives no construction for the 73-word code. It does not change the claimed bound.
- how-we-built-it/other-groups-g.txt separates generators with `|`, while mkspec.py takes generators as separate arguments, so the file needs splitting before mkspec.py can use it.
- The Last-Modified and Date headers in RECORD.md were not re-read by me (one request only). My page hash equals the recorded hash.
- The replay environment (Linux x86-64, gcc 14.2, Python 3.13) is stated, not logged.

## Reasoning

The object has 78 distinct words in {0,1}^5 x {0,1,2}^9 with minimum distance 7, checked exhaustively by my own script. 78 is strictly greater than the live table's lower bound 73 for N(5,9,7) and does not exceed the upper bound 174. The bank criterion text is verbatim as briefed. My arXiv search on the day found no value at or above 78. Every checkable statement in the package agrees with the object, the logs, the code's actual output and the live page, and the package does not overstate the result.

pass: true
