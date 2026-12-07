# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:54:05Z

## 1. Own check of the object (written from the definition, before reading verify-it-yourself/)

I wrote mycheck.py in my scratch folder (Python 3 standard library, run with `-I`) from the definition only: drop lines starting with `#`, each word must have length 14, places 1-4 in {0,1}, places 5-14 in {0,1,2}, all words distinct, and the Hamming distance of every pair counted directly (no sampling, no shortcuts). Output on object/N-4-10-7-89words.txt:

```
sha256 c1059f1e64583aa60391bd93af0a339cb085d88ffce4c6f22dbdbb894508fac2
header lines 1 word lines 89
words 89 distinct 89 pairs 3916 expected pairs 3916
min distance 7
histogram {7: 1150, 8: 834, 9: 814, 10: 470, 11: 394, 12: 194, 13: 60}
```

This agrees with README.md (89 distinct words, 4 binary then 10 ternary places, minimum distance 7, 3916 pairs, sha256 c1059f1e...). Only after this did I run the claimant's verify-it-yourself/run_checks.sh (on a copy in my scratch folder); it reported the same distribution (7:1150 8:834 9:814 10:470 11:394 12:194 13:60), minimum distance 7, three planted bugs rejected, last line PASS.

## 2. The live table

One plain curl request, headers and body saved in my scratch folder (fetch started 2026-12-07T20:53:03Z by `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Mon, 07 Dec 2026 20:53:04 GMT |
| Last-Modified | Tue, 01 Dec 2026 17:15:54 GMT |
| Content-Length | 51986 (bytes received 51986) |
| ETag | "cb12-66195adca8180" |
| sha256 of body | c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1 |

The sha256, Last-Modified and ETag equal those in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Reading the cell: in section "d = 7" the header row is `m\n` followed by 0..14, so rows are m (binary places) and columns are n (ternary places). My parser (cell.py in my scratch folder) gives row m = 4 as `0:1 1:1 2:1 3:2 4:2 5:3 6:6 7:14 8:24-36 9:48-96 10:86-224`, so N(4,10,7) is `86-224`. I also read the raw source by eye: row `<th>4</th>` ends with `<td>86-224</td>` as its eleventh cell. Notes on the page about this cell: "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." and "The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22." No note gives a larger lower bound.

Check: 86 < 89 <= 224 holds.

## 3. Rebuild

I copied the package to a Linux x86-64 machine (folder lanes/cw-panel-1207/N-4-10-7-reproduce/ under the remote home) and ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 < /dev/null &` from the package folder. Toolchain there: `cc (Debian 14.2.0-19) 14.2.0` (gcc), architecture `x86_64`, `Python 3.13.5`. The full rebuild.out (copied to my scratch folder):

```
group file equals how-we-built-it/spec.txt
L=14 N=944784 d=7 maxsize=224 gens=1 seed=1 iters=8000
orbits: 47270, of size <= 224: 47270 (944784 points)
admissible orbits: 7116 (141866 points)
candidates=7116 ball(d-1)=108336 mode=pairwise
algorithm=tabu+drop
target reached at it=110
done: best=89 words=89
CPU seconds of all steps (user+system): 1.9
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS.

- Agreement with logs/original-run.log: I diffed the original log without its first line (the command) against the search program's lines of my replay (rebuild.out without the four rebuild.sh lines); `diff` printed nothing, so they are identical, including "target reached at it=110" and "done: best=89 words=89".
- CPU time: logs/rebuild-run.log states 2.1 CPU seconds; my replay measured 1.9 on a different machine. Same order, consistent with the stated figure; the claim does not depend on it.
- Depends only on the package: rebuild.sh compiles how-we-built-it/orbit_ils.c (standard C library only), regenerates the group file with how-we-built-it/transfam_tw.py (imports only sys, os, random, itertools, argparse and the package's transfam.py, which imports only standard modules), compares it with spec.txt, runs the search on spec.txt and compares the output with the object minus its first line using `cmp`. No downloads, no files from outside the package. The search is run on the package's spec.txt rather than on the regenerated file, but the two were checked equal first.
- Honest comparison: `grep -v '^#' object/N-4-10-7-89words.txt | cmp -s - code.txt` is a byte-for-byte comparison of the object without its comment line against the program's output; the success branch is reached only when cmp exits 0.
- Program versus COMMANDS.md (orbit_ils.c, ILS_ALG=3 branch):
  - move 1: among non-tabu conflict-free orbits outside the code, those of the largest size, one chosen by the random generator. Matches.
  - move 2: a "1-tight" orbit (all its conflicts with one code orbit P) replaces P, chosen by the largest size gain, ties random; a tabu orbit is allowed only if `cur+dl > best` (new best). Matches. The 1-tight test uses a count, an id sum and a random 64-bit hash sum, so it is probabilistic; a hash collision could admit a bad swap, but that would only matter for the search, not for the output, which is checked independently above.
  - move 3: with ILS_ALG=3, remove a random code orbit and make it tabu. Matches.
  - tabu length: tmin = 7, tmax = 7 + 20 = 27 when there are more than 1000 candidates (7116 here), length drawn uniformly in 7..27. Matches "7 to 27 steps".
  - restart: when `it - lastimp > stall`, i.e. after more than S steps without improving the run's best, all orbits are removed and tabu cleared; the global best is kept. Matches (strictly "more than S").
  - stop: after STEPS steps or once best >= TARGET. Matches.
  - randomness: xorshift64 seeded only from the seed argument (`rs = 0x9E37... ^ seed * 0xD1B5...`); no call to time, clock, getpid or /dev/urandom in the source (checked with grep). The Python group writer uses `random.Random(seed)`. Matches.
  - output order: the best set's point indices are sorted with qsort, and the index is the mixed-radix value with place 0 most significant, so the words come out in lexicographic order. Matches.
  - admissibility: representative (smallest point) against the other points of its orbit, and conflicts checked representative against code points; both are sufficient because H preserves distance. Matches COMMANDS.md.

## 4. Group H, independently

From README.md alone I coded g: binary places b_i -> b_(i+1 mod 4); ternary t_i -> t_(i+1) for i < 9 and t9 -> t0 with x -> -x mod 3. Results (mycheck.py):

```
order of g (= |H|) 20
orbits of H on whole space 47270
closed under g: True
orbits in object 7 sizes [20, 20, 20, 20, 4, 4, 1] sum 89
admissible orbits, points (7116, 141866)
```

So |H| = 20, the object is closed under the generator (a union of 7 full H-orbits: four of size 20, two of size 4, one fixed point), and the orbit counts 47270 and 7116 admissible orbits with 141866 points agree with README.md and the program's log.

spec.txt encoding: `alph 2^4,3^10`, `d 7`, `maxsize 224`, `H 1`, permutation `1 2 3 0 5 6 7 8 9 10 11 12 13 4`, maps `01` x4, `012` x9, `021` on place 13. With the image rule y[p_j] = map_j[x_j] (orbit_ils.c, the T table: hm[g][j][a] placed at position hp[g][j]) this is y[1]=x[0], y[2]=x[1], y[3]=x[2], y[0]=x[3]; y[5..13]=x[4..12]; y[4] = negation of x[13]. That is exactly the g described in README.md and the map I coded.

## Problems found

none. (Notes only: the 1-tight swap test is hash-based and so probabilistic, which does not affect the validity of the output; my replay's CPU time is 1.9 s against the stated 2.1 s on another machine.)

## Reasoning

The object is 89 distinct words of the right shape with minimum distance 7 by an exhaustive pair count I wrote myself; the live table cell for N(4,10,7) is 86-224 (axes checked from the header row), so 86 < 89 <= 224; the rebuild from the package alone reproduces the object byte for byte and the search log line for line; the program does what COMMANDS.md says; and the group, its order, the orbit structure of the object and the spec encoding all agree with README.md. The literature-search part of the criterion is outside this role.

pass: true
