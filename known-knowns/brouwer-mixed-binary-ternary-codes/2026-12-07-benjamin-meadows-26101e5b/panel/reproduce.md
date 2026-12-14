# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(10,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:54:35Z

## 1. Own check of the object (written from the definition before reading verify-it-yourself/)

My checker (mycheck.py in my scratch folder, Python 3 standard library, run with `-I`) reads object/N-10-4-5-244words.txt, sets aside the one `#` header line, and checks every word for length 14, the alphabet {0,1} in places 1 to 10 and {0,1,2} in places 11 to 14, distinctness, and the Hamming distance of every pair. It uses no sampling. Output:

```
sha256 26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6
header_lines 1 word_lines 244
distinct 244
pairs 29646 expected 29646
histogram {5: 3892, 6: 6332, 7: 3072, 8: 4702, 9: 7096, 10: 3316, 11: 912, 12: 204, 13: 24, 14: 96}
min_distance 5
RESULT OK
```

The sha256, the 244 words and the minimum distance 5 agree with README.md. After my own check I ran the claimant's verify-it-yourself/run_checks.sh, with its temporary files sent to my scratch folder. It ended in PASS, and its distance distribution is identical to mine. All three planted bugs were rejected.

## 2. The table cell, fetched live

One plain curl request:
- fetched at 2026-12-07T20:53:01Z (from `date -u`)
- HTTP status 200
- Date: Mon, 07 Dec 2026 20:53:02 GMT
- Last-Modified: Tue, 01 Dec 2026 17:15:54 GMT
- Content-Length: 51986
- sha256 of the body: c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1

Headers and body are saved in my scratch folder. Last-Modified, Content-Length, ETag and sha256 are the same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant fetched it.

Axes: the section "d = 5" has the header row `m\n`, with columns n = 0..7 and rows m = 0..14. Two known values confirm the orientation:
- row 10, column 0 is 12, which is the binary A(10,5)
- row 0, column 7 is 10, which is the ternary A3(7,5)

Row m = 10 reads `12 | 24 | 48-61 | 128-158 | 235-390`, so the cell at n = 4 is `<td>235-<font color="purple">390</font></td>`. Lower bound 235, upper bound 390. A note on the page reads: "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, ... are due to Oscar Sanchez." It gives no construction for this cell. Check: 235 < 244 <= 390 holds.

## 3. Rebuild

I copied the package to a Linux x86-64 machine (cc (Debian 14.2.0-19) 14.2.0, x86_64, Python 3.13.5) and ran how-we-built-it/rebuild.sh unchanged under nohup and nice. The full output, also saved as rebuild.out in my scratch folder:

```
group file equals how-we-built-it/spec.txt
L=14 N=82944 d=5 maxsize=390 gens=2 seed=6 iters=60000
orbits: 14016, of size <= 390: 14016 (82944 points)
admissible orbits: 8352 (48960 points)
candidates=8352 ball(d-1)=3506 mode=pairwise
algorithm=tabu+drop
it=20000 cur=210 best=244 (at 7324) restarts=1
it=40000 cur=230 best=244 (at 7324) restarts=3
it=60000 cur=204 best=244 (at 7324) restarts=5
done: best=244 words=244
CPU seconds of all steps (user+system): 52.6
search output equals the object (without its first line), byte for byte
PASS
```

- **Ends in PASS:** yes.
- **Agreement with the original run:** the search lines are identical, per `diff`, to how-we-built-it/logs/original-run.log without its first line (the command line).
- **Agreement with the claimant's replay:** the only line that differs from how-we-built-it/logs/rebuild-run.log is the CPU time. Mine was 52.6 s; the log says 56.9 s. The stated 56.9 s does appear in that log, and my time is of the same size.
- **Depends only on the package:** yes. rebuild.sh compiles how-we-built-it/orbit_ils.c, which uses only the C standard library. It regenerates the group file with how-we-built-it/transfam.py, which uses only the Python standard library and `random.Random(seed)` with seed 1, and the regenerated file equals spec.txt. It then runs the search and compares `grep -v '^#' object/...` with the program's output using `cmp`. Nothing outside the package is read. The comparison is byte for byte against the object without its header line, so it is honest.
- **Program against COMMANDS.md:** I read orbit_ils.c, run with ILS_ALG=3. It does what COMMANDS.md says:
  - **Move 1:** add a free, non-tabu orbit of the largest size, with ties broken at random.
  - **Move 2:** otherwise, make the swap with the largest gain in words. The new orbit must conflict only with one code orbit P. A candidate conflicts with P alone when the conflict counter, the id sum and a 64-bit hash sum all point to P. A tabu orbit is allowed only if the swap gives a new best.
  - **Move 3:** otherwise, drop a random code orbit and make it tabu.
  - **Tabu length:** 7 to 27 steps (tmin = 7, tmax = 7 + 20 because there are more than 1000 candidates).
  - **Restart:** from the empty code once `it - lastimp > ILS_STALL`. The global best is kept.
  - **Stopping:** after STEPS steps, or as soon as best >= TARGET.
  - **Randomness:** only a 64-bit xorshift seeded from argv. Grepping for time, clock, rand(), srand, getpid and urandom finds nothing.
  - **Output order:** the point indices of the best code are sorted. The index is mixed radix with the last place least significant, so the output is in lexicographic order.
  - **Admissibility:** tested from the orbit's smallest point against every other point of the orbit. Because H preserves distances, this is the same as testing every pair, and my own pairwise count confirms 8352 orbits.

## 4. The group H, checked independently

I wrote my own code for README.md's description. g1 cycles the places (b0 b1 b2)(b3 b4 b5)(t0 t1 t2). g2 adds the pattern 1111111010 to b0..b9. My code builds both maps as permutations of all 82944 words and closes them into a group:

```
order_H 6
g1g2==g2g1 True
space_size 82944 orbits 14016 orbit_size_hist {2: 288, 6: 13728}
candidate_orbits(internal dist>=5) 8352 points 48960
closed_g1 True closed_g2 True
object_orbits 46 sizes {2: 8, 6: 38}
```

- **Order of H:** 6, as README.md states.
- **Orbit counts:** 14016 orbits and 8352 candidate orbits with 48960 points, as in README.md and the program log.
- **Closure:** the object is closed under both generators, so it is a union of 46 full H-orbits (8 of size 2 and 38 of size 6; 8×2 + 38×6 = 244).
- **spec.txt:** I parsed how-we-built-it/spec.txt with the image rule from orbit_ils.c, y[p_j] = map_j[x_j], which line 78 implements as `T = hm*wt[hp]`. specgen.py in my scratch folder applies both generators to all 82944 words:

```
spec_gen1==README_g1 True
spec_gen2==README_g2 True
```

So spec.txt encodes exactly the generators that README.md describes.

## Problems found

None that affect the claim.

One cosmetic point: the docstring of how-we-built-it/transfam.py describes only ternary translations. The binary flip pattern comes from its `--nu` option, which COMMANDS.md describes correctly. This does not change anything in the rebuild.

## Reasoning

- The object is what README.md says: 244 distinct words in {0,1}^10 x {0,1,2}^4 with minimum distance 5. I checked every pair with my own code.
- 244 is strictly between the live table's lower bound 235 and its upper bound 390, read from the page source with the axes checked.
- The object is a union of orbits of the stated group of order 6, and spec.txt encodes that group.
- The package rebuilds the object byte for byte from its own sources on a second machine, with output identical to the original log.

Every check in my role holds. The arXiv and journal search that the criterion also needs belongs to another role and was not part of this one.

pass: true
