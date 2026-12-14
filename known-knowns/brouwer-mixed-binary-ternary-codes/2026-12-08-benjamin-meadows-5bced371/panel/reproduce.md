# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T19:35:03Z

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library) from the definition before reading anything in verify-it-yourself/. It skips the `#` description line, checks every word has 4 binary places then 10 ternary places, checks distinctness, and computes the Hamming distance of every one of the pairs (no sampling). I did not run or use the claimant's checker.

Output on object/N-4-10-7-108words.txt:

```
sha256 5bced371de9179b93be1883fc09b644d4bee06b62ef364238aff359719367916
words 108 distinct 108
pairs 5778
histogram {7: 1890, 8: 1458, 9: 108, 10: 1080, 11: 1134, 13: 108}
min distance 7
OK
```

`shasum -a 256` of the file gives the same hash. The file has 109 lines (one `#` line, 108 words). The file without its `#` line has sha256 bce80e7191a824e8de47bbe07193da419eaaaf5d8748aa9947b9f35afb98a8bf, which is the step J hash recorded in how-we-built-it/COMMANDS.md and rebuild.sh. Sha256, word count (108), alphabets and minimum distance (7) all agree with README.md.

## 2. The live table

One curl request to https://aeb.win.tue.nl/codes/23codes.html (headers and body saved in my scratch folder):

```
http_code=200 size=52065
date: Tue, 08 Dec 2026 18:57:32 GMT
last-modified: Tue, 08 Dec 2026 13:14:42 GMT
content-length: 52065
sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7
```

This is the same Last-Modified, Content-Length and sha256 as the-record-we-beat/RECORD.md records, so the page has not changed since the claimant's fetch.

I read the cell with my own HTML parser (cell.py in my scratch folder) from the single table of the `d = 7` section. Header row: `m\n, 0, 1, ..., 14`; column "10" is the 12th cell. Row m = 4 has 12 cells, the last of which sits under column n = 10:

```
row ['4', '1', '1', '1', '2', '2', '3', '6', '14', '24-36', '48-96', '86-224']
cell N(4,10,7) = 86-224
```

The raw source of that row ends with `<td>86-224</td>`. The notes on the page say "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." and "The bound N(4,10,7) ≥ 86 is due to" the claimant, 2026-11-22. So the lower bound is 86, and the 86 comes from an explicit construction that follows the earlier 84. Check: 86 < 108 <= 224 holds.

I also read N(2,12,7) = 162-432 and N(3,11,7) = 108-288. Those match the step B statement (162 = the present lower bound for N(2,12,7)) and the targets 432 and 288 used in steps F and H. The page note "18 cosets of <1011100011122,0100011122111> due to spaik" matches the group README.md names for step A.

## 3. Rebuild

I copied the package folder to a Linux x86-64 machine (Debian 13.8, gcc "cc (Debian 14.2.0-19) 14.2.0", Python 3.13.5, numpy 2.5.5, networkx 3.7) and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy, with the venv first on PATH. It ends in `PASS`. Its output is identical, line for line, to how-we-built-it/logs/rebuild-run.log except for the CPU-time line: mine is `CPU seconds of all steps (user+system): 1555.5`, the package's is 1825.1. All nine intermediate sha256 values match, both group files are regenerated identically, and the final line before PASS is `step J output equals the object (without its first line), byte for byte`. The machine was shared with other jobs. CPU time is not wall time, and differences of this size between runs are expected. The 1825.1 stated in README.md and COMMANDS.md is the number in logs/rebuild-run.log, so the stated time agrees with that log.

**Uses only the package.** rebuild.sh reads only how-we-built-it/ (orbit_ils.c, the five helper scripts, the two group files) and object/. It writes only into a `mktemp -d` folder, which is removed by the `trap`. It uses no network and no files outside the package. The trivial-group files for steps F and H are written by `printf` inside the script.

**Original logs against the replay.** Lines 2 onward of logs/original-stepA.log, -stepD, -stepF and -stepH are identical (`diff` empty) to the log files of my kept replay. The step E and J original logs (`free points: 3 / max addable set: 3 / wrote 168` and `free points: 9 / max addable set: 9 / wrote 108`) match the replay output.

**The program against COMMANDS.md** (I read all of orbit_ils.c):
- Group-file format: `alph`, `d`, `maxsize`, `H g` with lines of L image places and L symbol maps, image rule `y[p_j] = map_j[x_j]` (line 78 builds exactly this). Generators are checked to be permutations and bijections. Orbits come from union-find over the generators. The orbit representative is the smallest point. An orbit is admissible when every point is at distance >= d from the representative. This is sufficient because the maps keep distances.
- Moves (ILS_ALG=3): (1) a non-tabu orbit with zero conflicts, largest size, random tie-break. (2) The best swap with an orbit whose conflicts all come from one code orbit P (detected by count, id-sum and a random 64-bit hash sum), chosen by the largest gain in words; a tabu orbit is allowed only if `cur+dl > best`. (3) Otherwise removal of a random code orbit, which becomes tabu. All as described.
- Tabu length: `tmin=7`, `tmax=7+(nc>1000?20:5)`, so 7..27, or 7..12 for at most 1000 candidates. As described.
- Restart when `it-lastimp > stall` (the run best has not improved for S steps), back to the ILS_INIT start code or empty. Stop at STEPS or as soon as best >= TARGET. Writes the best set. As described.
- ILS_INIT: reads the words in order and puts in a word's orbit if it is not in yet and its representative has no code point within d-1. By group invariance this is the same as the orbit having no point within d-1 of the code. Words in no candidate orbit are counted and skipped. It prints the counts, and best starts as the start code. As described.
- Randomness: xorshift64 seeded only from argv SEED. No clock or other entropy source is read.
- Output order: point indices are mixed-radix with place 0 most significant, sorted with qsort, then decoded. That is lexicographic order of the words.
- Mode choice `8*ball <= nc` gives `ball`, otherwise `pairwise`, as the log line shows.

**Helper scripts** (all read): vec3spec.py writes identity permutations with maps 012/120/201 for v_j = 0/1/2, which is x + v mod 3. tern2bin.py puts MAP[symbol of place J] first and then the other places, sorted. mkvecspec.py asserts v[J] = 0, drops place J and leaves the M binary places with map 01. freepoints.py scans the whole space in numpy blocks, then runs networkx `max_weight_clique(G, weight=None)` (exact) when there are 1 to 3000 free points, and writes CODE plus the clique, sorted. mixderive.py keeps the words with place J in AB, maps AB[0] to 0 and AB[1] to 1, moves that place to the end of the binary block, and sorts. All match COMMANDS.md and README.md.

**Is the comparison honest?** rebuild.sh does `grep -v '^#' object/N-4-10-7-108words.txt | cmp -s - "$T/stepJ.txt"`. The object has exactly one `#` line, so this is a byte-for-byte comparison of the object without its first line. Independently, my sha256 of the object without that line equals the recorded step J hash.

Compiler and architecture used: gcc 14.2.0 (Debian 14.2.0-19) as `cc -O2`, x86_64.

## 4. Independent checks of the step statements

I ran a copy of rebuild.sh with only two changes: the `trap` line removed and the temporary folder printed. It also ended in `PASS`, with the same hashes. I kept its intermediate codes and ran my own script (steps_check.py in my scratch folder, written from the definitions, numpy used only for the exhaustive scans) on them with the package's two group files. My script recomputes the derivation steps itself rather than calling the claimant's helpers. Output:

```
CONFIRMED spec-stepA encodes translations by 1011100011122, 0100011122111; group order 9
CONFIRMED spec-stepC: binary places fixed, adds 111111110200 to ternary places; order 3
CONFIRMED C2 has 9 words, nonzero weights {9,12}
CONFIRMED 1111111100200 in C2, 0 in place 8, deleting place 8 gives 111111110200
CONFIRMED step A: 162 words, d>=7, union of 18 cosets of C2 :: n=162 md=7 closed=True orbits=18 sizes=[9]
CONFIRMED step B = my recomputation of tern2bin(A, place 8, 00/01/11); 162 words, d>=7 :: equal=True md=7
CONFIRMED step B is a union of orbits of the step C group :: orbits=54 sizes=[3]
CONFIRMED step D: 165 words, d>=7, 55 orbits of size 3, no word in common with B :: overlapB=0
CONFIRMED step E scan: total=2125764 free=3 md(free)=9 E==D+free:True md(E)=7
CONFIRMED step F: 171 words, d>=7, shares 165 with E and 0 with B, closed under v, 57 orbits of size 3
CONFIRMED step G = my derivation (place 12, symbols 1,2); 117 words, d>=7; no other place/pair keeps more than 117 :: max-other=117 best=(117, (10, '01'))
CONFIRMED step H: 126 words, d>=7, shares 108 with G, closed under +11111111020, 42 orbits of size 3
CONFIRMED step I = my derivation (place 11, symbols 1,2); 99 words, d>=7; t8 pairs 81/72/99; max over all 99 :: best=(99, (11, '12'))
CONFIRMED step J scan: total=944784 free=9 md(free)=7 J==I+free:True md(J)=7
CONFIRMED step J code is maximal (no word of the space can be added) :: free=0
CONFIRMED step J closed under +1111111120, 36 orbits of size 3
```

My script computed group orders by closing the generators as maps on points. The two group files generate groups of order 9 and order 3, made of the translations README.md describes. The step-number statements (target reached at 3722 and 6141; best first reached at steps 6 and 593; 4 restarts) appear in both the original logs and my replay.

One detail: in step G, place 10 (t8) with symbols {0,1} also keeps 117 words, a tie with the chosen place 12. README.md says "No other ternary place and pair of symbols keeps more than 117 words", which is true as worded.

## Problems found

None. The only difference from the package's replay is the CPU time (1555.5 s here, 1825.1 s there). That is expected: CPU time is not part of the output being reproduced, and the stated number matches the package's own log.

## Reasoning

From the definition alone, the object is 108 distinct words in {0,1}^4 x {0,1,2}^10 with minimum distance 7, checked over all 5778 pairs. The live table cell, read from page source unchanged since the claimant's fetch, is 86-224, so 86 < 108 <= 224. The package's rebuild uses only its own files. Run here with a different load, it reproduces every intermediate code by sha256 and the object byte for byte, and its program output matches the original logs. Every statement README.md makes about steps A to J is confirmed by my own independent computation on the kept intermediate codes. The search program and helpers do what COMMANDS.md says.

pass: true
