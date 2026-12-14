# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(9,4,4)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:19:21Z

## 1. Own check of the object (written from the definition before reading verify-it-yourself/)

My script (mycheck.py in my scratch folder, Python standard library, run with `-I`) reads object/N-9-4-4-576words.txt, skips the one `#` line, checks length 13, binary alphabet in places 0..8, ternary alphabet in places 9..12, distinctness, and computes the Hamming distance of every pair with a plain loop (no sampling).

```
sha256 5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752
header lines 1 first line is header True
words 576 distinct 576
pairs 165600 expected 165600
histogram {4: 19008, 5: 6912, 6: 37440, 7: 20160, 8: 49824, 9: 14976, 10: 12096, 11: 4032, 12: 1152}
min distance 4
RESULT OK
```

This agrees with README.md (sha256 5da07b29..., 576 words, minimum distance 4, 165600 pairs). Only after this did I run the claimant's verify-it-yourself/run_checks.sh from my copy: it ends in PASS, and its distance distribution is identical to mine; its three planted-bug copies are each rejected.

## 2. The table cell

One plain curl request (default user agent) to https://aeb.win.tue.nl/codes/23codes.html at 2026-12-08T16:14:43Z (my clock before the request):

- HTTP status: 200
- Date: Tue, 08 Dec 2026 16:14:44 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (body 52065 bytes)
- sha256 of the body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

This is the same Last-Modified, length and sha256 as recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Reading the cell: the page defines N(m,n,d) with m binary and n ternary coordinates. The d = 4 section ("Bounds for N(m,n,d) where d=4") has a first table whose header row is `m\n` followed by columns 0 to 7 (the second table holds the higher columns). In the row headed 9 the cells are, in order, columns 0..4: `20`, `40`, `96-100`, `256-272`, `573-768`. So N(9,4,4) has lower bound 573 and upper bound 768. The d = 4 notes say "The bounds N(9,4,4) ≥ 573, N(10,4,4) ≥ 1104, ... are due to" one contributor (no construction or date given), and an earlier note credits "The bound N(9,4,4) ≥ 548 follows by explicit construction ... 2012-05-21". Nothing on the page states a value above 573 for this cell.

Check: 573 < 576 <= 768 holds.

## 3. Rebuild

I copied the package folder into my scratch folder with `cp -R` and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; macOS 27.2.1 on arm64; `python3` on PATH was Python 3.15.2 (Homebrew). No ILS_ variables were set in my environment. Exit status 0. Full output:

```
group file equals how-we-built-it/spec.txt
== search
L=13 N=41472 d=4 maxsize=768 gens=1 seed=1 iters=20000
orbits: 5184, of size <= 768: 5184 (41472 points)
admissible orbits: 4800 (38400 points)
candidates=4800 ball(d-1)=770 mode=pairwise
algorithm=tabu+drop
target reached at it=1281
done: best=576 words=576
CPU seconds of all steps (user+system): 0.5
search output equals the object (without its first line), byte for byte
PASS
```

- Ends in PASS.
- Dependence on the package only: rebuild.sh compiles how-we-built-it/orbit_ils.c, runs how-we-built-it/transfam_tw.py (which imports only the standard library and how-we-built-it/transfam.py), and reads only how-we-built-it/spec.txt and object/...; it writes only to a `mktemp -d` folder removed on exit. Nothing outside the package is read.
- Logs: the replay's program lines are identical (diff empty) to logs/original-run.log apart from its first line (the command). They are identical to logs/rebuild-run.log except the CPU line (0.7 there, 0.5 here). The stated 0.7 CPU seconds in README.md and COMMANDS.md agrees with logs/rebuild-run.log.
- Further replays: with my own build of orbit_ils.c, `ILS_ALG=3 ILS_STALL=8000 ./orbit_ils how-we-built-it/spec.txt SEED 60000 OUT 769` for SEED 1 and 2 prints output identical (diff empty) to logs/seed1-60000steps.log and logs/seed2-60000steps.log, as COMMANDS.md says.
- Group file regeneration: running how-we-built-it/transfam_tw.py 9 4 4 768 573 DIR 1 --nu 2 --tt 1 myself wrote 930 group files (COMMANDS.md says 930), and spec_b4-4_t2-2_w123.txt is byte-identical to how-we-built-it/spec.txt. (Run with `-I` the script cannot import its sibling transfam.py; I ran it with `-s -E` instead, which keeps the script's own folder on the import path. rebuild.sh runs it plainly and is unaffected.) how-we-built-it/groupord.py prints order 8 for spec.txt.
- Program against COMMANDS.md (read orbit_ils.c in full): with ILS_ALG=3 each step (1) adds a non-tabu conflict-free candidate of the largest orbit size, ties broken by the random generator; else (2) the best swap with a candidate whose conflicts all come from one code orbit P (detected by count, id sum and a random 64-bit hash), by largest size gain, a tabu candidate allowed only if the result beats the global best; else (3) removes a random code orbit. Removed orbits get tabu length 7 + random in [0, 20] (7 to 27), or [0, 5] (7 to 12) when there are at most 1000 candidates. A restart (back to the empty code, or the ILS_INIT start code if set) happens once more than S steps pass without improving the run's best. It stops at STEPS or as soon as the best reaches TARGET, and writes the best code as point indices sorted ascending, which with the mixed-radix encoding (last place least significant) is lexicographic order of the word strings. The random state is a 64-bit xorshift initialised only from the SEED argument; the program calls no clock and no other random source. ILS_INIT is read only when that variable is set; rebuild.sh does not set it. Admissibility compares the orbit's smallest point with all other points of the orbit, and conflicts compare a candidate's representative with the points of code orbits; both are sufficient because the group acts by isometries. All of this matches COMMANDS.md.
- Honesty of the comparison: rebuild.sh compares `grep -v '^#' object/N-9-4-4-576words.txt` with the program's output file using `cmp -s`, i.e. byte for byte against the object without its first line. I repeated it independently: a run with 1281 steps (target 769) in my scratch folder gives a file that `cmp` finds equal to the object without its header.

## 4. Group, orbits and intermediate code (own code)

My script (mygroup.py in my scratch folder, `-I`) implements the map g exactly as README.md describes it: b0→b1→b2→b3→b0, b4→b5→b6→b7 and b7→b4 with the bit flipped, b8 fixed, t0↔t1 with the symbol moving t1→t0 negated mod 3, t2↔t3 with the symbol moving t3→t2 negated. Separately it applies the single generator of how-we-built-it/spec.txt by the image rule y[p_j] = map_j[x_j] (read from orbit_ils.c). Output:

```
space size 41472
generators in file 1
file generator equals README map on all points: True
bijection: True
order of g (README map): 8
orbits 5184 sizes {8: 5184}
admissible orbits 4800 points 38400
object words 576
closed under g (README): True
closed under file generator: True
object orbits 72 sizes {8: 72}
object orbits not admissible: 0
```

- The group file encodes exactly the generator README.md describes (equal on all 41472 points); H is cyclic of order 8 (non-trivial).
- 5184 orbits, 4800 admissible with 38400 points: matches README.md and the program's log.
- The object is closed under the generator, so it is a union of full orbits: 72 orbits, all of size 8 (72 x 8 = 576), all admissible.
- Intermediate code: README.md says the step that crosses 574 reaches 576. Rerunning single commands in my scratch folder, seed 1 with 1280 steps (target 769) ends at best 568 words (my checker: 568 distinct words, minimum distance 4) and with 1281 steps at best 576, equal to the object. So step 1281 goes from below 574 to 576, as stated.

## Problems found

none that affect the claim. One wording point: COMMANDS.md says the first line of each original log has names "replaced by the names used in this package and in the commands above"; the first line of logs/original-run.log reads `./orbit_ils spec.txt 1 20000 code.txt 574` (bare `spec.txt`), while the commands above use `how-we-built-it/spec.txt`. It is the same file, and the remaining lines match the replay exactly.

## Reasoning

The object is a 576-word code in {0,1}^9 x {0,1,2}^4 with minimum distance 4, checked exhaustively by my own code. The live table cell N(9,4,4), read by me from the page source with the axes checked against the header row, is 573-768, so 576 beats the lower bound by 3 and respects the upper bound. The rebuild runs only from package contents, ends in PASS, reproduces the object byte for byte, and its program output matches the original logs. The program does what COMMANDS.md says, and the group, orbit counts, closure and the intermediate step all check out with independent code. Every check in the REPRODUCE role holds.

pass: true
