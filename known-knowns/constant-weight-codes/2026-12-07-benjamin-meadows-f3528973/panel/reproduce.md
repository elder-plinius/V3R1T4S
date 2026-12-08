# REPRODUCE verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T03:24:12Z

## 1. Own check of the object (written from the definition before reading verify-it-yourself/)

My checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) reads object/A-28-8-11-3838words.txt, skips the one `#` header line, parses each word as a Python int, and checks length 28, alphabet {0,1}, weight 11, distinctness, and the Hamming distance of every pair (no sampling). Output:

```
sha256 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7
header lines 1 blank/empty lines 1 (trailing newline gives one)
words 3838 distinct 3838
pairs 7363203 expected 7363203
histogram 8:412283 10:810268 12:1962612 14:2359385 16:1252274 18:488482 20:75248 22:2651
min distance 8
OK
```

`shasum -a 256` gives the same hash. Word count, minimum distance, the pair count and the full distance histogram are identical to README.md / RUN_IT_YOURSELF.md. Mutation check of my checker: a copy with a near-duplicate word appended (distance 2) and a copy with one word's weight changed both end in `FAIL`.

Only after this did I read verify-it-yourself/check_cw.py; it checks the same properties exhaustively. I did not need to run it.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-08T03:21:26Z (headers and body in my scratch folder):

- HTTP status 200; Date: Tue, 08 Dec 2026 03:21:27 GMT; Last-Modified: Mon, 07 Dec 2026 21:39:50 GMT; Content-Length: 131793; ETag "202d1-6621210caa598"
- sha256 of the body: 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596 (identical to the hash in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

Section "Bounds on A(n,8,w)", header columns w = 5..14, row header 28, seventh data cell (w = 11):

```
<td><a href="cwc/d8/a28.8.11.3832H">3832</a><sup>Cha</sup>-11896<sup>KT</sup></td>
```

Reference entries on the page: "Cha: Jiang Chang, A new upper bound for A(19,6,8), arXiv:2611.00173. New upper bounds for A(18,6,7), A(19,6,7), A(19,6,8), email 2026-11-05. Several upper and lower bounds, including A(64,10,6) = 128, email 2026-11-10." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012." Label g: "code with specified group of automorphisms". The page's comment: "A(28,8,11) ≥ 2688 (g) yielded the entries for (n,w)=(28,11), (27,11)."

Mirror cell A(28,8,17): the d = 8 table only has columns w <= 14 = n/2, and a search of the page source for "28,8,17", "a28.8.17" and "i28.17" finds nothing, so it is not printed anywhere; its value is the w = 11 cell by complement.

3832 < 3838 <= 11896 holds (margin 6).

## 3. Rebuild

The package was packed with `COPYFILE_DISABLE=1 tar --no-xattrs -czf` and unpacked on a Linux x86-64 machine (uname -m: x86_64; compiler `c++ (Debian 14.2.0-19) 14.2.0`, Python 3.13.5); the object's sha256 there was f3528973... as above. `nohup nice -n 10 sh how-we-built-it/rebuild.sh` from the package folder; rebuild.out (copy in my scratch folder):

```
start file sha256 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9
start words: 2688, sha256 a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540
tree subsets nodes 7448729 status 0
MODE tree complete 1
FREE 33348
RESULT start 2688 final 3838 added 1150
CPU seconds of all steps (user+system): 14.0
output file equals the object, byte for byte
PASS
```

It ends in PASS.

- Inputs: rebuild.sh uses only how-we-built-it/orbit_rows.py, maxcheck.cpp, cwlib.hpp (included by maxcheck.cpp), the object file for the final comparison, and one download (cwc/d8/i28.11) checked against a pinned sha256, plus the expanded rows checked against a second pinned sha256. Nothing else is fetched or read.
- Against logs/rebuild-run.log: identical except the CPU line (14.0 here, 14.6 there); the stated 14.6 CPU seconds agree with that log and with my replay's order of magnitude.
- Against logs/original-run.log: identical counts (7448729 tree nodes, status 0, MODE tree complete 1, FREE 33348, RESULT start 2688 final 3838 added 1150); the only difference is the label `tree nodes` vs `tree subsets nodes`, which COMMANDS.md discloses. The original log records no time, as stated.
- Comparison with the object: `cmp -s object/A-28-8-11-3838words.txt "$T/out.txt"`, byte for byte, header line included. Honest.
- Randomness: one `std::mt19937_64` seeded from `--seed` (default 1); no clock, no threads, no `random_device` in maxcheck.cpp or cwlib.hpp. Decision loops run over sorted vectors and CSR adjacency lists; the `unordered_map` in Blocker is used only in scan mode, not on this path. Consistent with COMMANDS.md.
- Exactness of the addable-word list (tree mode): t = w - d/2 + 1 = 8. The walk builds words in increasing coordinate order and, when adding coordinate p, tests every t-subset made of p and t-1 earlier coordinates against a hash multiset of all 8-subsets of the 2688 code words. Every 8-subset of a full word is tested when its largest coordinate is added, so a word is reached iff it shares at most 7 ones with every code word. Status 0 means no node budget or cap was hit. So the list is exact, as stated.
- Independent-set search: build_graph links free words sharing >= 8 ones (grouping equal 8-subsets); ILS does (1,2)-swaps, forced insertion of the oldest of four random non-solution vertices as perturbation, and an undo log back to the best solution; it returns the best set. This matches COMMANDS.md. It is a heuristic, and the claim says so.

## 4. Independent expansion of the start code

One curl request to https://aeb.win.tue.nl/codes/cwc/d8/i28.11 at 2026-12-08T03:22:22Z: HTTP 200, Last-Modified Mon, 19 Apr 2010 00:40:13 GMT, Content-Length 199, sha256 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9 (same as pinned). Content: `$EXEC orbit`, two generators in cycle notation, `..`, one representative.

My own expansion (my scratch folder, myorbit.py: cycles (a,b,...) map a to b, orbit of the representative's support under the generated group), output:

```
left (char i = coordinate i) | words 5376 | min distance 4 | ... | in object 80
right (char i = coordinate n-1-i) | words 2688 | min distance 8 | hist {8: 208320, 10: 405888, 12: 897792, 14: 1212288, 16: 645120, 18: 188160, 20: 53760} | in object 2688
```

Numbering the coordinates from the right gives the 2688-word code with minimum distance 8; numbering from the left gives 5376 words with minimum distance 4. My sorted 2688 rows have sha256 a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540, the same as the pinned rows hash. All 2688 are in the object.

The other 1150 words of the object are at distance >= 8 from all 2688 start words; this follows from step 1 (all pairs of the object are at distance >= 8). As a separate check of the claimed exact free-word count, my own C program (my scratch folder, freecount.c, gcc 14.2.0 -O2, run on the same Linux x86-64 machine) marks the distance-<= 6 ball of every start word in a bitmap over all C(28,11) words:

```
C(28,11)=21474180 code=2688 free=33348 object=3838 object_words_free_wrt_code=1150
```

This agrees with FREE 33348, and all 1150 added words are among the free words.

## Problems found

None. Minor and disclosed: the original-run log's tree label differs from the current program's wording; my replay's CPU time (14.0 s) differs slightly from the recorded 14.6 s, as expected across runs.

## Reasoning

The object is exactly what README.md says (hash, 3838 words, weight 11, length 28, minimum distance 8, histogram identical). The table cell read from today's page source is 3832-11896, and the page is byte-identical to the claimant's fetch, so 3832 < 3838 <= 11896. The mirror cell is not printed separately. The rebuild from the package plus the one pinned download reproduces the object byte for byte on a Linux x86-64 machine, and the program's determinism, the exactness of the free-word list and the independent-set search match COMMANDS.md on reading the source. My own orbit expansion and free-word count confirm the start code, its numbering and the 33348 count. The comparison against the arXiv papers named in the criterion belongs to another role and was not part of this one.

pass: true
