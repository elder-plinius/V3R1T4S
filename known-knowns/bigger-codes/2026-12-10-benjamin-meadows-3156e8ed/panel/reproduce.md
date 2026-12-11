# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T12:43:48Z
note_2026-12-11: added by the packaging run, not by the reviewer. This verdict read Brouwer's table on 2026-12-10, when the A(26,6,11) cell read 12504 (Mea) to 42017 (Mo). At the 2026-12-11T00:00:15Z reading the cell reads 12724 (label Ali: Masoud Alipour, email 2026-12-10) to 42017, the size of the open claim #1396 that this verdict already compares against; the object's 12726 words exceed it by 2. README.md, RECORD.md, INDEX.csv, RUN_IT_YOURSELF.md, verify-it-yourself/ and HOW_WE_FOUND_IT.md were updated on that date for the new reading; the object, the programs, the logs and the rebuild did not change.
note_2026-12-11b: added by the packaging run, not by the reviewer. This verdict's remarks on the full-chain replay refer to the earlier text, which said the replay was running and would be added later. On 2026-12-11 the finished replay was added as how-we-built-it/logs/full-chain-replay.sh and full-chain-replay.log (it ends in PASS; its CPU time was not recorded), and README.md, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md and COMMANDS.md were reworded to describe it. The object, rebuild.sh and the other logs did not change.

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads every non-`#` line as a word, requires length 26 and alphabet {0,1}, converts each word to a Python int, checks the weight of every word, distinctness, and the Hamming distance (popcount of XOR) of every pair, no sampling.

object/A-26-6-11-12726words.txt:

```
sha256 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
bytes 343696
header lines 1 ['# rr 26 6 11 <code> <out> --seed 4 --rounds 9751 --iters 20000 --no-fill | round 9751 M=12726']
bad lines (length/alphabet) 0
words 12726
weights {11: 12726}
distinct 12726
pairs 80969175 expected 80969175
distance histogram {6: 986443, 8: 4583096, 10: 14693808, 12: 24434478, 14: 21980798, 16: 11126108, 18: 2805886, 20: 344860, 22: 13698}
min distance 6
VALID
```

This agrees with README.md: sha256 3156e8ed..., 12726 words of length 26 and weight 11, minimum distance 6, 80969175 pairs.

how-we-built-it/start-12717words.txt (the rebuild's input):

```
sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b
bytes 343455
header lines 1 ['# rr 26 6 11 <code> <out> --seed 2 --rounds 20000 --iters 20000 --no-fill | round 19932 M=12717']
words 12717
weights {11: 12717}
distinct 12717
pairs 80854686 expected 80854686
min distance 6
VALID
```

Its sha256 equals START_SHA in how-we-built-it/rebuild.sh and the value in COMMANDS.md. After my own checks I read verify-it-yourself/check_cw.py; it performs the same exhaustive checks and adds the size and bounds test.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

```
HTTP status 200 (fetched 2026-12-10T12:14:10Z)
date: Thu, 10 Dec 2026 12:14:09 GMT
last-modified: Thu, 10 Dec 2026 11:51:57 GMT
content-length: 132065
sha256 2b5f0f5640e1cb664dbb167bd1657dc1dfed07c9c85cbd5e8ebe6e1a3d01ba6e
```

The page has been modified since the claimant's fetch (RECORD.md gives Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, length 132066, a different sha256), but the cell is unchanged. Section "Bounds on A(n,6,w)", row n = 26; the header columns run w = 4 to 14, and the eighth cell (w = 11) reads in the source:

```
<td><a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup></td>
```

The page's reference entries for those labels:

- Mea: "Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)."
- Mo: "B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195, show A(19,6,7) ≤ 519, A(22,6,11) ≤ 5033, A(26,6,11) ≤ 42017."

Mirror cell A(26,6,15): not printed anywhere. The d = 6 table stops at column w = 14, and a search of the source finds no `a26.6.15` file and no "26,6,15". The page lists only w ≤ n/2, so A(26,6,15) = A(26,6,11) has the same bounds.

Check: 12504 < 12726 ≤ 42017 holds, with a margin of 222 over the lower bound.

## 3. Rebuild

### Bounded replay (not the full replay)

I did not repeat the full 9751-round replay. I ran a bounded replay of 400 rounds on a Linux x86-64 machine, using GCC `c++ (Debian 14.2.0-19) 14.2.0` on `x86_64`. The package was copied there as a tar file. I compiled it exactly as how-we-built-it/rebuild.sh does on x86-64 (`c++ -O2 -mpopcnt -std=c++17 -o rr how-we-built-it/rr.cpp`). The input was a copy of how-we-built-it/start-12717words.txt, which had sha256 6695194e... there too. The command was `nohup nice -n 10 ./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 400 --iters 20000 --no-fill`. It started at 12:13:55 UTC and its RESULT line appeared by 12:43:31 UTC. Its full output (my scratch folder, bounded.out, sha256 fcc4ffb20f409e687511e8bef8a75595cb15f6a7f1ed3296021cc2ecb8a31eda):

```
start M 12717 ball 5941 blocker hash
round 100 M 12717 R 1361 K 6090 best 12717 pattern
round 200 M 12717 R 1044 K 3465 best 12717 pattern
round 300 M 12717 R 792 K 9581 best 12717 ball
round 400 M 12717 R 877 K 8931 best 12717 ball
RESULT start 12717 best 12717 rounds 400
```

I compared every `IMPROVE` and `round` line up to round 400 with how-we-built-it/logs/rebuild-run.log and with how-we-built-it/logs/original-rr-seed4-run.log (diff): IDENTICAL with both. That is 4 `round` lines. Neither log has an `IMPROVE` line at or before round 400 (the first is `IMPROVE round 836 M 12718`), and the bounded run printed none. The `start` line is also identical. As expected, no output file was written, because the code did not grow within 400 rounds. Rounds 401 to 9751, including all nine IMPROVE lines and the final code, are therefore not checked by my replay.

### The source against the package's statements

- Dependencies: rr.cpp includes only cwlib.hpp, and cwlib.hpp includes only standard headers (algorithm, cstdint, cstdio, cstdlib, cstring, fstream, random, string, unordered_map, vector). The rebuild reads only how-we-built-it/start-12717words.txt, how-we-built-it/rr.cpp, how-we-built-it/cwlib.hpp and object/ (for the comparison). It depends only on what is in the package.
- Randomness, clock, threads: all random draws come from one `mt19937_64` seeded with `--seed` (`s.rng.seed(s.o.seed)`). A grep of rr.cpp and cwlib.hpp finds no clock or time call, no `random_device`, no `rand`/`srand`, and no thread creation. The only "thread" hit is a `static thread_local` scratch vector, which is storage and not a thread. The `unordered_map` in `Blocker` is used only in scan mode, for lookups and never iterated. For this cell the program runs in hash mode, and both my run and the logs print "blocker hash". COMMANDS.md's statement ("reads no clock and uses no threads") is supported.
- `--rounds`: it is parsed into `o.rounds` and used only as the bound of the round loop in `main` and in the `RESULT` line. The header string is built from argv, so the value also appears in the header line. Nothing else reads it, and the `every`-100 progress lines depend on `r`, not on `--rounds`. A `--rounds 9751` run therefore makes the same rounds as the original `--rounds 20000` run up to round 9751. My 400-round run matching the logs is consistent with this.
- Header: for `--rounds 9751`, the header is `rr 26 6 11 <code> <out>` plus the arguments after the file paths, plus ` | round 9751 M=12726`. `write_code` writes it as `# ...`, which is exactly the object's first line.
- how-we-built-it/logs/rebuild-run.log: 112 lines. Its first 107 lines are byte-identical to logs/original-rr-seed4-run.log (diff). They are followed by `RESULT start 12717 best 12726 rounds 9751`, the two `times` lines `0m0.000000s 0m0.000000s` and `828m39.010000s 2m31.830000s`, then `equals the object, byte for byte` and `PASS`. This is consistent with a run ending in the object. 828m39.01s + 2m31.83s = 49870.84 CPU seconds (computed), which matches the 49870.8 CPU seconds, about 13.9 hours, stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md. logs/replay-script.sh differs from rebuild.sh only in taking the start file as an argument and not checking its sha256, as COMMANDS.md states.
- Comparison: rebuild.sh uses `cmp -s object/A-26-6-11-12726words.txt "$T/rr2-out.txt"`, a byte-for-byte comparison against the object file, header included. The input's sha256 is checked first. This is honest.
- Plainness: README.md ("What the rebuild replays", "Not claimed"), RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md and COMMANDS.md all state that rebuild.sh replays stage 3 only. They say stages 1 and 2 are described with their commands, seeds and original logs but not replayed, and that a full-chain replay is to follow.
- Earlier stages (read, not replayed): seed_to_rows.py decodes `$BASE=16` hex words, MSB-first and padded to n. cwbst.cpp seeds `mt19937` from its argument and reads the process CPU clock only for its stop limit, as COMMANDS.md says. chain.tsv and logs/original-tabu-runs.tsv list four runs, 12505 to 12508. logs/original-rr-seed2-run.log ends `IMPROVE round 19932 M 12717` ... `RESULT start 12508 best 12717 rounds 20000`, consistent with the header of start-12717words.txt.

## 4. The hosted 12504-word code, decoded independently

One curl request to https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H: HTTP 200 at 2026-12-10T12:14:34Z, Last-Modified Tue, 01 Dec 2026 17:14:12 GMT, Content-Length 100041, sha256 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130. This sha256 matches COMMANDS.md and RECORD.md. I decoded it with my own script (hosted.py in my scratch folder):

```
first line $BASE=16
hosted words 12504 distinct 12504 max bitlen 26
weights {11: 12504}
hosted min distance 6 pairs 78168756
object words 12726
overlap, string read MSB-first 10157
overlap, string read LSB-first 29
```

It is a valid 12504-word (26,6,11) code. Reading the object's 0/1 rows as the hex number's binary expansion, padded on the left (the convention seed_to_rows.py states), 10157 of the object's 12726 words are in it. This matches README.md and RECORD.md.

## Problems found

None in the object or the package's statements. Notes:
- The table page changed after the claimant's fetch (Last-Modified 2026-12-10 11:51:57 GMT), but the A(26,6,11) cell still reads 12504 (Mea) - 42017 (Mo).
- My replay covers rounds 1 to 400 only. The claim that rounds 401 to 9751 reproduce the object rests on the package's log and on the source being deterministic. I did not re-run those rounds.

## Reasoning

The object is exactly what README.md says: 12726 distinct weight-11 words of length 26, minimum distance 6 over all pairs, with the stated sha256. It lies strictly between the current table bounds 12504 and 42017. The rebuild input is valid and pinned by sha256.

The source contains no clock, threads or hash-order dependence. `--rounds` affects only the loop bound, the header and the RESULT line. The header of a `--rounds 9751` run is the object's first line. The rebuild compares byte for byte, and the rebuild log and its CPU time agree with every document.

My bounded 400-round replay, built with the package's own compile line, matched both logs line for line. The package is plain that only stage 3 is replayed. I did not repeat the full 9751-round replay.

pass: true
