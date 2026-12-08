# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(5,8,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:16:45Z

## 1. The object, checked with my own checker

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads the file and accepts one `#` line only as the first line. Every other non-empty line must be 13 characters: 5 in {0,1}, then 8 in {0,1,2}. It then checks that the words are distinct and computes the Hamming distance of every pair, with no sampling.

Output on object/N-5-8-7-40words.txt:

```
sha256 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863
words 40 distinct 40
pairs 780 expected 780
hist 7:376 8:248 9:36 10:48 11:36 12:20 13:16
min distance 7
OK
```

The sha256 matches the brief and README.md. The size (40), the minimum distance (7) and the distribution match README.md and RUN_IT_YOURSELF.md. After my own check I ran the claimant's verify-it-yourself/run_checks.sh on my copy. It printed the same distribution, `minimum distance: 7`, rejected all three planted bugs, and ended in `PASS`.

## 2. The live table cell

I fetched the page once with curl (default user agent). Headers and body are saved in my scratch folder (headers.txt, 23codes.html).

- request time (`date -u`): 2026-12-08T16:14:39Z
- HTTP status: 200
- Date: Tue, 08 Dec 2026 16:14:39 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (file is 52065 bytes)
- sha256 of body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

These are the same Last-Modified, ETag and sha256 as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

I read the cell myself from the page source. The d = 7 section ("Bounds for N(m,n,d) where d=7.") has one table. Its header row `m\n` lists columns 0 to 14. Row `<th>5</th>` reads, in column order: 1, 1, 2, 2, 3, 6, 12, `<font color="red">21</font>-28`, `39-72`, `73-<font color="purple">174</font>`. Column n = 8 is therefore `<td>39-72</td>`: lower bound 39, upper bound 72. As a check on the axes, the neighbouring cells in the same row (columns 7 and 9) match the page's notes: N(5,7,7) >= 21 and N(5,9,7) >= 73.

Two notes on the page name this cell:
- "The bounds N(4,8,7) ≥ 24, N(5,8,7) ≥ 36 follow by explicit construction due to Pucho, 2011-03-13."
- "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, ... are due to Oscar Sanchez."

No note gives a value above 39, and the page's Errors section does not mention this cell. 39 < 40 <= 72 holds.

## 3. Rebuild

I copied the package into my scratch folder with `cp -R` and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy. It exited 0. Output:

```
group file equals how-we-built-it/spec.txt
== search
L=13 N=209952 d=7 maxsize=1000000 gens=1 seed=1 iters=8000
orbits: 53136, of size <= 1000000: 53136 (209952 points)
admissible orbits: 5184 (19584 points)
candidates=5184 ball(d-1)=46128 mode=pairwise
algorithm=tabu+drop
target reached at it=1730
done: best=40 words=40
CPU seconds of all steps (user+system): 2.0
search output equals the object (without its first line), byte for byte
PASS
```

Toolchain: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; arm64; macOS 27.2.1; Python 3.15.2.

- **Depends only on the package:** yes. rebuild.sh uses only how-we-built-it/orbit_ils.c, how-we-built-it/mk_pslq.py, how-we-built-it/spec.txt and the object file, plus a C compiler and python3. mk_pslq.py uses only the standard library (sys, os, random, itertools). Nothing is downloaded.
- **Agreement with the original logs:** the seven program lines of rebuild.out equal how-we-built-it/logs/original-run.log after its first line (the command), checked with `diff`. I also ran the steps separately in my scratch folder: compiled, wrote the 12 group files (spec_pgl7_o4_4-4_b1_1.txt is byte-identical to spec.txt), and ran the search with ILS_INIT unset. The log again equalled original-run.log after its first line, and code.txt equalled the object without its `#` line (`cmp`). As an extra check, I replayed seed 2 with 40000 steps. Its output equals logs/seed2-40000steps.log after the first line.
- **Stated CPU time:** README.md and logs/rebuild-run.log give 1.9 CPU seconds. My replay printed 2.0, which agrees within timing noise.
- **Honest comparison:** rebuild.sh compares `grep -v '^#' object/N-5-8-7-40words.txt` with the program's output using `cmp -s`. The object has exactly one `#` line (the first), so this is a byte-for-byte comparison of the object without its first line. The output is written by the program and is not copied from the object.
- **Program vs COMMANDS.md:** I read orbit_ils.c. The three moves are there.
  1. Add a non-tabu, conflict-free candidate orbit of the largest size, with ties broken by the random generator.
  2. Otherwise, the best swap with a "1-tight" outside orbit, meaning its conflicts all come from one code orbit P. P is detected by count, id-sum and a random 64-bit hash. Swaps are ranked by gain in words. A tabu orbit is allowed only if the swap gives a new best.
  3. Otherwise, with ILS_ALG=3, drop a random code orbit.
  - **Tabu length:** tmin = 7 and tmax = 7 + 20 when there are more than 1000 candidates (7 to 27; here there are 5184), else 7 + 5 (7 to 12), as stated.
  - **Restart:** after ILS_STALL steps without improving the run's best, the code is cleared (or reset to the ILS_INIT start code) and the global best is kept.
  - **Stopping:** after STEPS steps, or as soon as the best reaches TARGET.
  - **ILS_INIT:** read only when the variable is set. It is not used here.
  - **Randomness:** xorshift64 seeded only from argv seed. The program has no clock or time call.
  - **Output order:** sorted by point index, and the highest place weight is on the first place, so this is lexicographic order of the digit strings.
  - **Validity of the orbit shortcut:** admissibility compares an orbit's smallest point with every other point of its orbit. Conflicts are counted against candidate representatives only. Both are valid because the group maps preserve distance. The output is also validated independently in step 1.

## 4. The group, checked with my own code

My script (my scratch folder, mygroup.py) builds g directly from README.md's words: ternary places t0 to t7 are places 5 to 12; t0 -> t5 -> t6 -> t4 -> t0 and t1 -> t7 -> t3 -> t2 -> t1; b0 is flipped. It applies g with the image rule y[p_j] = map_j[x_j], read from orbit_ils.c. Output:

```
spec alph 2^5,3^8 d 7 generators 1
spec generator equals README generator: True
group order 4
object words 40
closed under generator 0 : True
object orbits 12 sizes {2: 4, 4: 8}
space points 209952 orbits 53136 orbit sizes {2: 1296, 4: 51840}
admissible orbits 5184 points 19584
ternary permutation [5, 7, 1, 2, 0, 6, 4, 3] Mobius matrices giving it: 6 [(1, 3, 5, 2)]
```

- how-we-built-it/spec.txt encodes exactly the generator README.md describes. My order is 4, which agrees with groupord.py (`4`) and README.md.
- The object is closed under the only generator of the group of the (single) search step. It is a union of 12 full orbits: 4 of size 2 and 8 of size 4, for 8 + 32 = 40 words. README.md states no orbit count for the object, so there was nothing to compare.
- My independent orbit count over the whole space gives 53136 orbits and 5184 admissible orbits with 19584 points, equal to the counts in README.md and the program log.
- PGL(2,7) claim: mk_pslq.py labels t_i as field element i for i < 7 and t7 as infinity. Under that labelling, the ternary permutation is the Mobius map x -> (x+3)/(5x+2) over GF(7), which has determinant 1*2 - 3*5 = -13, nonzero mod 7. It has 6 scalar multiples, as expected for one element of PGL(2,7). Its order is 4.
- There is one search step and no intermediate code, so README.md makes no claim about how an intermediate code differs, and there was nothing of that kind to check.

## Problems found

None that affect the claim. One procedural note: early in the review I ran one read-only `git rev-parse` in my scratch folder to confirm it is outside a repository (it answered "not a git repository"). It wrote nothing. No other git command was run.

## Reasoning

These all hold:
- The object is a valid 40-word code in {0,1}^5 x {0,1,2}^8 with minimum distance 7, checked exhaustively by my own code.
- The live table cell (row m = 5, column n = 8 of the single d = 7 table) is 39-72, so 39 < 40 <= 72.
- The rebuild depends only on the package. It reproduces the object byte for byte with a program that does what COMMANDS.md says, and it agrees line for line with the original logs.
- The group, its order, the orbit counts and the object's invariance all match README.md.

pass: true
