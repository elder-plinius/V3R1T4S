# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T19:34:59Z

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library) from the definition before reading anything in verify-it-yourself/. It skips lines starting with `#`, requires every other line to have length 14 with 0/1 in the first 3 places and 0/1/2 in the last 11, checks distinctness, and computes the Hamming distance of every pair by a plain double loop (no sampling).

```
$ shasum -a 256 object/N-3-11-7-126words.txt
2c58b9a6ecf75c45ec21371ebc48b76e7620ee3c0ed45ffbc52bba0a3dc41d3b
$ python3 -I mycheck.py object/N-3-11-7-126words.txt 3 11 7
words: 126
distinct: 126
alphabet/length errors: 0
pairs: 7875 expected: 7875
min distance: 7
histogram: 7:2313 8:1917 9:198 10:1764 11:1458 12:63 13:162
OK
```

The sha256, the word count (126), the minimum distance (7) and the distance histogram all agree with README.md and RUN_IT_YOURSELF.md. The file has one `#` description line followed by 126 words. Afterwards I also ran the claimant's `sh verify-it-yourself/run_checks.sh`, and it ends in `PASS` with the same distribution.

## 2. The live table

One plain curl request to https://aeb.win.tue.nl/codes/23codes.html, with headers and body saved in my scratch folder:

- fetched: 2026-12-08T18:55:17Z (`date -u` just before the request)
- HTTP status 200
- Date: Tue, 08 Dec 2026 18:55:17 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (52065 bytes saved)
- ETag "cb61-6621f2015b144"
- sha256 of body 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

These are the same Last-Modified, length, ETag and sha256 as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant fetched it.

The cell, read from the page source: section `<a name="d7">d = 7</a>` contains one table (my parser counted `tables in section: 1`). Its header row is `m\n, 0, 1, ..., 14`, so rows are m (binary places) and columns are n (ternary places). Row `<th>3</th>` has 12 cells, n = 0..11: `1 1 1 1 2 3 4 7 16-18 30-48 57-112 108-288`. The cell for n = 11 is `<td>108-288</td>`, so the lower bound is 108 and the upper bound is 288. I also read it by eye from the source lines.

Notes on the page:
- "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162."
- "The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11."

The README quotes both notes correctly. The check 108 < 126 <= 288 holds, with a margin of 18.

## 3. The rebuild

I copied the package to a work folder on a Linux x86-64 machine (gcc "cc (Debian 14.2.0-19) 14.2.0", x86_64, Python 3.13.5 with numpy 2.5.5 and networkx 3.7). From the copy, with the venv's bin directory first on PATH, I ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1`. rebuild.out matches logs/rebuild-run.log line for line, except the CPU-time line:

```
< CPU seconds of all steps (user+system): 1817.6      (logs/rebuild-run.log)
> CPU seconds of all steps (user+system): 1560.9      (my replay)
```

It ends with `step H output equals the object (without its first line), byte for byte` and then `PASS`. My replay reproduced every intermediate sha256 (A be5e8a67..., B fce49e47..., D fd8f0e9a..., E e9aebffa..., F 340f76a8..., G 4846f772..., H d3d1408e...). A second copy of the script, run at the same time to keep the intermediate files (see section 4), also ended in PASS, with 1535.7 CPU seconds. The difference in CPU time is ordinary run-to-run and load variation. The 1817.6 seconds stated in README.md and COMMANDS.md is exactly the figure in logs/rebuild-run.log.

Comparison with the original run logs: for steps A, D, F and H, every line of logs/original-stepX.log after the first (the command) is identical to the program output of my replay (`diff` empty, checked both on rebuild.out and on the kept per-step logs). For step E, the three lines of logs/original-stepE.log after its comment line equal the replay's lines (`free points: 3`, `max addable set: 3`, `wrote 168`).

The rebuild uses only package files. It needs a C compiler and `python3` with numpy and networkx, and it makes no network access. rebuild.sh compiles how-we-built-it/orbit_ils.c, regenerates both group files and compares them with `cmp` (both equal), and runs the steps on the package's group files and on trivial-group files written by `printf`. The final comparison is honest: `grep -v '^#' object/N-3-11-7-126words.txt | cmp -s - stepH.txt`. The object has exactly one `#` line, so this is the object without its first line. I also checked separately: `tail -n +2 object/N-3-11-7-126words.txt | sha256sum` gives d3d1408e76b62484ea73aeca623a3aec125f8e2301a81556d1ceda000ad5840a, the same as the replay's stepH.txt.

The program against COMMANDS.md (reading orbit_ils.c):
- Group file format and image rule `y[p_j] = map_j[x_j]`: implemented through `T[g][j][a] = hm[g][j][a]*wt[hp[g][j]]`. Permutations and symbol maps are checked to be bijections. `H 0` gives the trivial group. Orbits come from union-find with the smallest point as root. An orbit is admissible when its representative is at distance >= d from the orbit's other points.
- The three moves (ILS_ALG=3) are as described:
  1. Add a non-tabu orbit with no conflicts, of the largest size, ties broken by `rnd()`.
  2. Otherwise, the best swap with an orbit that conflicts with exactly one code orbit P. The program finds these through the count, id-sum and hash test, and allows a tabu orbit only when `cur+dl > best`.
  3. Otherwise, remove a random code orbit. When the code is empty, the program falls back to a forced insert. That branch cannot do anything in the logged runs and is not mentioned in COMMANDS.md.
- Tabu length: `tmin=7`, `tmax=7+(nc>1000?20:5)`, giving 7 to 27 (7 to 12 when there are at most 1000 candidates), as stated.
- Restart: after more than S steps without improving the run's best, the program goes back to the ILS_INIT start code (or the empty code). The global best is kept.
- Stopping: after STEPS steps, or as soon as `best >= target`. Output: the best code's points sorted by index. With the most significant place first, this is lexicographic order of the words.
- Randomness: a 64-bit xorshift seeded only from the SEED argument. There are no clock or time calls (the program includes only stdio, stdlib, string and stdint).
- ILS_INIT: words are read in order. A word whose orbit is not a candidate is skipped. An orbit goes in if it is not yet in and its representative has no code point within distance d-1, which is equivalent to the stated rule because the group maps keep distances. The start code is the initial best and the restart point.
- The `mode=` choice (`8*ball <= nc` gives ball updates, otherwise pairwise) matches the logged modes. The logged ball sizes 165075, 175044 and 138168 equal my own radius-6 ball computations for 3^13, 2^2 x 3^12 and 2^3 x 3^11.

The helper scripts do what COMMANDS.md and README.md say:
- vec3spec.py writes the identity permutation with symbol maps 012, 120, 201 for vector symbols 0, 1, 2.
- tern2bin.py writes place J as MAP[symbol], puts the pair first and sorts.
- mkvecspec.py asserts V[J] = 0, drops place J, uses `01` on the binary places and translation maps on the rest.
- freepoints.py does an exhaustive numpy scan, then a networkx `max_weight_clique(G, weight=None)` on the compatibility graph, and writes CODE plus the clique, sorted.
- mixderive.py keeps the words with place J in AB, writes AB.index(symbol) as a new binary place after the M binary places, removes place J and sorts.

## 4. Independent check of every statement about the steps

I ran a copy of rebuild.sh with the `trap` line removed and the temporary folder printed. That run ended in PASS and produced the same hashes. I copied its stepA..stepH files into my work folder and checked them with my own script (steps_check.py in my scratch folder: standard library, plus numpy only for the exhaustive scan). Results:

- spec-stepA.txt: alphabet 3^13. Both generators are the identity permutation with maps that read as translations by 1011100011122 and 0100011122111. The generated group (closure of the generator maps) has order 9. **Confirmed.**
- spec-stepC.txt: alphabet 2^2,3^12, one generator: identity on b0 and b1, plus 111111110200 on the ternary places. Group order 3. **Confirmed.**
- C2 has 9 words, and its nonzero words have weight 9 (6 words) or 12 (2 words). 1111111100200 (= sum of the two generators) is in C2 with 0 in place 8. Removing place 8 gives 111111110200. Removing t10 from that gives 11111111020. **Confirmed.**
- Step A: 162 distinct words, minimum distance 7, closed under C2, a union of 18 cosets. Target reached at step 3722 (replay log). **Confirmed.**
- Step B: equals my own rewrite of step A (place 8 written as 00/01/11 and put first, sorted). 162 words, minimum distance 7, a union of 54 orbits of the step C group. **Confirmed.**
- Step D: 165 words, minimum distance 7, a union of 55 orbits of size 3, no word in common with step B. Start code of 162 words in 54 orbits, target 163, stopped at step 6141 holding 165 words (replay log). **Confirmed.**
- Step E: my own exhaustive numpy scan of all 2125764 words of {0,1}^2 x {0,1,2}^12 finds exactly 3 words at distance >= 7 from every step D word: 11002102120210, 11110210200110 and 11221021010010. Their mutual distances are 9, 9 and 9. Step E equals step D plus these 3 words, sorted: 168 words, minimum distance 7. **Confirmed.**
- Step F: 171 words, minimum distance 7. It shares 165 words with step E and 0 with step B, and it is closed under the step C translation with 57 orbits of size 3. Its best was first reached at step 6 and the run went all 20000 steps (replay log `it=20000 ... best=171 (at 6) restarts=4`). **Confirmed.**
- Step G: equals my own derivation from step F (place 12 = t10, keep symbols 1 and 2 as 0 and 1, moved to the end of the binary block). 117 words, minimum distance 7, every pairwise distance equal to that of the source words. Over all 12 ternary places and 3 symbol pairs, the largest number of kept words is 117, reached by (place 12, 12), (place 12, 02), (place 10, 02) and (place 10, 01). The statement "no other ternary place and pair of symbols keeps more than 117 words" is therefore true, with ties. **Confirmed.**
- Step H: 126 words, minimum distance 7. It shares 108 words with step G and is closed under +11111111020 on the 11 ternary places, with 42 orbits of size 3. First reached at step 593 (replay log). The words equal the object's words in order. **Confirmed.**

## Problems found

None that affect the claim. Minor documentation points:
- The Logs section of how-we-built-it/COMMANDS.md says "for steps E and J", but this package has no step J. It means step E.
- In COMMANDS.md the rule "else (3) removes a random orbit" is accurate except when the code is empty: then orbit_ils.c falls back to a forced insert of a candidate. This never matters for the logged runs.

Process note: I ran one read-only `git status` in the package folder by mistake. It printed nothing and changed nothing. Nothing else was written outside my scratch folders and this verdict file. No processes of mine are left running on the Linux machine, and the kept temporary folder there was removed after I copied its files.

## Reasoning

The object is exactly what the claim says: 126 distinct words in {0,1}^3 x {0,1,2}^11 with minimum distance 7, checked exhaustively by my own code. The live table cell N(3,11,7) reads 108-288 from a page identical to the claimant's fetch, so 108 < 126 <= 288. The package's own rebuild reproduces the object byte for byte on a Linux x86-64 machine with output identical to the recorded logs (apart from CPU time). Every intermediate statement in README.md checked out against my own recomputation.

pass: true
