# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(3,10,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:20:48Z

## 1. The object, checked with my own code

I wrote my own checker (my scratch folder, mycheck.py, standard-library Python run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads object/N-3-10-5-767words.txt, sets aside the one `#` line, checks each word's length (13), that places 1-3 are in {0,1} and places 4-13 in {0,1,2}, distinctness, and the Hamming distance of every pair by a plain double loop (no sampling).

Output:

```
sha256 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78
header lines 1 first line is header True
words 767 bad (length/alphabet) 0
distinct 767
pairs 293761 expected 293761
min distance 5
histogram {5: 25810, 6: 37752, 7: 25261, 8: 80641, 9: 65557, 10: 34847, 11: 18214, 12: 5144, 13: 535}
OK
```

`shasum -a 256` on the file gives the same hash. This agrees with README.md and INDEX.csv: sha256 1f420d0b..., 767 words, minimum distance 5, 293761 pairs. Only afterwards I read and ran verify-it-yourself/run_checks.sh on my copy of the package; its distance distribution is identical to mine and it ends in PASS (its three planted bugs are each rejected).

## 2. The live table

One plain curl request, headers and body saved in my scratch folder:

- request made at 2026-12-08T16:14:41Z (from `date -u`), HTTP status 200
- Date: Tue, 08 Dec 2026 16:14:42 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (body 52065 bytes)
- ETag: "cb61-6621f2015b144"
- sha256 of the body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

This is the same Last-Modified, ETag, length and sha256 as recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Reading the cell: the section `<h2><a name="d5">d = 5</a></h2>` ("Bounds for N(m,n,d) where d=5.") has two tables with header cell `m\n` (rows m = binary places, columns n = ternary places; the page states this orientation for d = 3: "with m indexing the rows and n indexing the columns"). The first table's header row is n = 0..7; the second table's header row is `<th>8</th> <th>9</th> <th>10</th> <th>11</th> ...`. In the second table, row `<th>3</th>` reads `<td>216</td><td>486-...601</td><td>736-<font color="purple">1519</font></td>`, so column n = 10 is `736-1519`. Sanity check of the axes: row m = 0 of the second table has 243 at n = 10 (= 3^5, the pure ternary case), consistent with n being the column.

Note on the page that names this cell: "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, N(7,5,5) ≥ 104, N(5,8,5) ≥ 513, N(3,10,5) ≥ 736 are due to Oscar Sanchez." No other mention of N(3,10,5) appears on the page (grep), including the Errors, Improvements and Additions sections.

Bounds: 736 < 767 <= 1519 holds (margin 31 over the lower bound).

## 3. Rebuild

I copied the package folder into my scratch folder with `cp -R` and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy. Toolchain: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0, macOS 27.2.1, arm64, `python3` on the PATH is Python 3.15.2. Exit status 0; wall time 45.85 s, user 42.76 s, sys 1.12 s (`/usr/bin/time -p`). Output (abridged to the lines that decide the result):

```
group file equals how-we-built-it/spec-step1.txt
group file equals how-we-built-it/spec-step2.txt
group file equals how-we-built-it/spec-step3.txt
== step 1
...
target reached at it=2964
done: best=738 words=738
step 1 code: 738 words, sha256 0beedddad12d9a403dcae9103eacc89ba0514030753eb2d9cc9394132c612e6d
== step 2
...
init: 738 words read, 0 not in a candidate orbit, start code 738 words in 247 orbits
it=40000 cur=743 best=764 (at 27378) restarts=2
step 2 code: 764 words, sha256 77f8ab3b44d58495e10ce44146c67bb2e712ab050e422682bbce4767126bac8d
== step 3
...
init: 764 words read, 0 not in a candidate orbit, start code 764 words in 428 orbits
it=40000 cur=765 best=765 (at 14322) restarts=8
step 3 code: 765 words, sha256 c8a6977269b68eed35d49c8ab2f4894b521b9352709535f4ca4f0513c1e66dea
== step 4
...
init: 765 words read, 0 not in a candidate orbit, start code 765 words in 429 orbits
it=40000 cur=765 best=767 (at 11299) restarts=9
done: best=767 words=767
CPU seconds of all steps (user+system): 43.9
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS.

Comparison with the logs:
- `diff` of my rebuild.out against how-we-built-it/logs/rebuild-run.log differs in one line only: the CPU time (43.9 here, 52.6 in the log). Everything else, including all program output and all three intermediate sha256 values, is identical.
- For each step, the program's output lines in my replay are identical to how-we-built-it/logs/original-step1.log ... original-step4.log after their first line (the command); checked with `diff`, all four equal.
- The stated CPU time (52.6 CPU seconds, README.md and COMMANDS.md) agrees with logs/rebuild-run.log. My own replay took 43.9 CPU seconds, within "at most about a minute".

Self-containment: rebuild.sh uses only files in the package (how-we-built-it/orbit_ils.c, mk_pslq.py, subgroups.py, the three spec files, object/N-3-10-5-767words.txt), a C compiler and Python 3; it writes only to a `mktemp -d` folder removed on exit; no network access. It regenerates the group files with mk_pslq.py and subgroups.py and compares them with the package's spec files (equal), then runs the search on the package's spec files. The final comparison is honest: `grep -v '^#' object/N-3-10-5-767words.txt | cmp -s - code.txt`, i.e. byte for byte against the object without its one `#` line; I also confirmed separately that the step 4 output equals the object's word list.

Program against COMMANDS.md (read how-we-built-it/orbit_ils.c in full):
- Orbits: union-find over the generators with image rule y[p_j] = map_j[x_j]; admissible orbit = all points at distance >= d from the smallest point (the root). Matches.
- Move 1: among non-tabu orbits outside the code with no conflict (cnt = 0), the largest size; ties by the random generator. Matches.
- Move 2: swap a code orbit P for an outside orbit that conflicts only with P ("1-tight", detected by count, id sum and a random 64-bit hash), chosen by largest size gain; a tabu orbit only if `cur+dl > best`. Matches. The 1-tight test is probabilistic (hash); a false positive could in principle produce an invalid intermediate state, but the written object is checked independently above, so this does not affect the claim.
- Move 3 (ILS_ALG=3): remove a random code orbit and make it tabu. Matches.
- Tabu length: tmin 7, tmax 7+20 = 27 when more than 1000 candidates, 7+5 = 12 otherwise; removed orbit tabu for 7..27 (or 7..12) steps. Matches.
- Restart: when `it - lastimp > ILS_STALL` (run best not improved), clears the code and tabu list and restarts from the ILS_INIT start code (empty without it); global best kept. Matches ("after S steps", strictly after more than S, a negligible wording difference).
- Stop: after STEPS iterations or once best >= TARGET. Matches (step 1 stops at 738 >= 737).
- ILS_INIT: reads words in order, puts in each word's candidate orbit if not in and conflict-free (cnt = 0 against the representative, enough because the group preserves distance), skips words in no candidate orbit, prints counts; best starts at the start code. Matches.
- Randomness: a 64-bit xorshift seeded only from the SEED argument; no clock, time or rand() calls in the file. Matches.
- Output: the best code's point indices sorted ascending, decoded with place 1 most significant, which is lexicographic order of the digit strings. Matches.

COMMANDS.md says the original runs without ILS_INIT used an earlier build lacking that option; I cannot verify that, but the current source reproduces every output line of the original logs, so it does not matter for the object.

## 4. Groups, orbits and intermediate codes (my own code)

My script (my scratch folder, mygroups.py) encodes a, g, b from README.md's cycle notation (b0..b2 = places 0..2, t0..t9 = places 3..12, cycle (x y z) sends x to y), applies them with y[p_j] = x_j, and computes orders by closure. Output:

```
README generator a as place map p (y[p_j]=x_j): 1 0 2 3 12 5 11 7 9 8 10 6 4
README generator g as place map p (y[p_j]=x_j): 1 0 2 9 6 4 10 7 3 8 11 12 5
README generator b as place map p (y[p_j]=x_j): 1 0 2 3 11 10 12 7 8 9 5 4 6
order <a,g> = 12  order <a,b> = 4  order <b> = 2
b in <a,g>: True  <a,b> subset of <a,g>: True
a order 2 g order 6 b order 2
ab == ba: True
spec-step1.txt: ... 2 generators, symbol maps identity: True, ... generators equal README a,g in order: True, generated group equals <a,g>: True, order 12
spec-step2.txt: ... 2 generators, symbol maps identity: True, ... generators equal README a,b in order: True, generated group equals <a,b>: True, order 4
spec-step3.txt: ... 1 generators, symbol maps identity: True, ... generators equal README b in order: True, generated group equals <b>: True, order 2
object under <b>: 767 words, closed under generators: True, orbits: 430, orbit sizes: {1: 93, 2: 337}
object words fixed by b: 93
step1 under <a,g>: 738 words, closed under generators: True, orbits: 116, orbit sizes: {1: 9, 2: 9, 3: 19, 6: 49, 12: 30}
step2 under <a,b>: 764 words, closed under generators: True, orbits: 258, orbit sizes: {1: 30, 2: 89, 4: 139}
step3 under <b>: 765 words, closed under generators: True, orbits: 429, orbit sizes: {1: 93, 2: 336}
step4 under <b>: 767 words, closed under generators: True, orbits: 430, orbit sizes: {1: 93, 2: 337}
step4 equals object word list: True
step1 -> step2: kept 459, removed 279, added 305
step2 -> step3: kept 647, removed 117, added 118
step3 -> step4: kept 653, removed 112, added 114
fixed points of b in whole space: 8748
```

- Each group file encodes exactly the generators README.md describes (same permutations, in the same order, all symbol maps the identity, so "none of the maps changes symbols" holds). Group orders 12, 4, 2 match README.md and COMMANDS.md.
- The object is closed under b, the generator of the last step's group: a union of 430 orbits of <b>, 93 fixed words and 337 swapped pairs (93 + 674 = 767), exactly as README.md states. (It is not closed under a, consistent with the last step using <b> only.)
- Intermediate codes (from my own rerun of the four commands in my scratch folder, sha256 0beeddda..., 77f8ab3b..., c8a69772..., same as recorded): step 1 is a union of <a,g>-orbits, step 2 of <a,b>-orbits, step 3 and step 4 of <b>-orbits, sizes 738, 764, 765, 767 as README.md states. Each later step changes the previous code (it is not a superset), as expected of a tabu search started from it.
- Cross-checks of the program's printed counts with my own: step 1 code under <a,b> = 247 orbits and step 2 code under <b> = 428 orbits (by my orbcount.py), and step 3 code under <b> = 429 orbits, matching the logs' "start code ... in 247 / 428 / 429 orbits". The 8748 words fixed by b in the whole space give (472392 + 8748)/2 = 240570 orbits, the count the program prints for <b>.

## Problems found

none. (Minor and without effect on the claim: the 1-tight test in the search is hash-based; the claim that the original non-ILS_INIT runs used an earlier build cannot be checked but is immaterial since the current source reproduces the original logs.)

## Reasoning

The object is what README.md says: 767 distinct words of 3 binary then 10 ternary places, minimum distance 5 over all 293761 pairs, with the stated sha256. The live table, fetched once and unchanged since the claimant's fetch, gives 736-1519 for N(3,10,5), read from the second d = 5 table at row m = 3 under header column 10; 736 < 767 <= 1519. The package rebuilds the object byte for byte from its own files with a seeded, clock-free program whose behaviour matches COMMANDS.md, and the replay reproduces every original log line and intermediate hash. The groups in the group files are the ones README.md describes, with the stated orders, and the object is a union of 430 <b>-orbits as stated. Every check in the REPRODUCE role holds.

pass: true
