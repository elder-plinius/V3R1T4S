# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T22:15:33Z
note_2026-12-12: added by the packaging run, not by the reviewer. This verdict was written on the package text of 2026-12-12 before two changes made that day: (1) the table reading in README.md, RECORD.md and INDEX.csv was moved to the fetch of 2026-12-12T21:58:55Z (Last-Modified Sat, 12 Dec 2026 21:11:27 GMT; the A(26,6,11) cell unchanged at 12724, label Ali, to 42017, label Mo), with the 14:21:09Z reading kept in RECORD.md as an earlier reading, and the claims on the cell were re-read at 2026-12-12T21:59:23Z (unchanged); (2) how-we-built-it/logs/original-rr-seed4-run.log now holds the whole original stage-3 run (all 20000 rounds, ending `RESULT start 12717 best 12728 rounds 20000`) instead of its first 198 lines; its lines up to round 18662 are unchanged, and COMMANDS.md and HOW_WE_FOUND_IT.md were reworded to say so. The object, the programs, rebuild.sh and logs/rebuild-run.log did not change.

## 1. Own check of the object and of the rebuild's input

I wrote my own checker (check.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads each non-`#` line as a Python int and asserts: length 26, alphabet {0,1}, weight 11, all words distinct. It then computes the distance of every pair, with no sampling.

object/A-26-6-11-12728words.txt:

```
sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161
bytes 343752
header_lines 1 '# rr 26 6 11 <code> <out> --seed 4 --rounds 18662 --iters 20000 --no-fill | round 18662 M=12728'
M 12728
pairs 80994628 expected 80994628
min_distance 6
hist {6: 986289, 8: 4583293, 10: 14695843, 12: 24441146, 14: 21989411, 16: 11131896, 18: 2807875, 20: 345144, 22: 13731}
```

The sha256, word count, minimum distance and full distance histogram equal those in README.md and RUN_IT_YOURSELF.md.

how-we-built-it/start-12717words.txt:

```
sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b
bytes 343455
header '# rr 26 6 11 <code> <out> --seed 2 --rounds 20000 --iters 20000 --no-fill | round 19932 M=12717'
M 12717, pairs 80854686 (all), min_distance 6
```

This is a valid 12717-word (26,6,11) code. Its sha256 equals the value pinned in how-we-built-it/rebuild.sh.

## 2. Table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html returned HTTP 200 with these headers: Date Sat, 12 Dec 2026 21:48:27 GMT; Last-Modified Sat, 12 Dec 2026 21:11:27 GMT; Content-Length 132946. The body is 132946 bytes with sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2. This Last-Modified is later than the one in the-record-we-beat/RECORD.md (Fri, 11 Dec 2026 12:42:13 GMT), but the cell has not changed.

Section "Bounds on A(n,6,w)", row n = 26, column w = 11, from the page source:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

The page's reference entries for the two labels:
- "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."
- "Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) ≤ 42017."

Mirror cell: the table's columns end at w = 14, and the strings "26.6.15" and "26,6,15" appear 0 times on the page. A(26,6,15) is therefore not printed separately; it is the same cell under complement symmetry.

12724 < 12728 ≤ 42017, so the size bound holds: the object beats the lower bound by 4 words and stays under the upper bound. This role did not check the arXiv papers named in the criterion; README.md reports them.

## 3. Rebuild

### Bounded replay (I did not repeat the full 18662-round replay)

I copied the package as a tar file to a Linux x86-64 machine (Debian, `c++ (Debian 14.2.0-19) 14.2.0`, architecture x86_64). I compiled how-we-built-it/rr.cpp exactly as rebuild.sh does on x86-64 (`c++ -O2 -mpopcnt -std=c++17`). The sha256 of start-12717words.txt there was 6695194e...7162b. I ran the rebuild's command on a copy of that file with only the round count changed:

`nohup nice -n 10 ./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 400 --iters 20000 --no-fill`

The heat guard's last line before the start ended in "hold". The run started at 2026-12-12T21:48:13Z and its output file was last written at 22:14:58Z. It was the only replay process. Its output, bounded.out (sha256 fcc4ffb20f409e687511e8bef8a75595cb15f6a7f1ed3296021cc2ecb8a31eda):

```
start M 12717 ball 5941 blocker hash
round 100 M 12717 R 1361 K 6090 best 12717 pattern
round 200 M 12717 R 1044 K 3465 best 12717 pattern
round 300 M 12717 R 792 K 9581 best 12717 ball
round 400 M 12717 R 877 K 8931 best 12717 ball
RESULT start 12717 best 12717 rounds 400
```

Comparison with the logs:
- The four `round` lines are byte-identical to the first four `IMPROVE`/`round` lines of how-we-built-it/logs/rebuild-run.log (macOS arm64) and of how-we-built-it/logs/original-rr-seed4-run.log (Linux x86-64). `cmp` reported no difference for either.
- The bounded replay had no `IMPROVE` line. This is consistent with both logs, whose first `IMPROVE` is at round 836.
- The `start` line also matches both logs.

So the run reproduces the same trajectory on a third compiler and platform.

### Full logs

The 197 `IMPROVE`/`round` lines of logs/rebuild-run.log are byte-identical to the 197 such lines of logs/original-rr-seed4-run.log. That run was made with `--rounds 20000` and is cut at round 18662. rebuild-run.log ends:

```
IMPROVE round 18662 M 12728
RESULT start 12717 best 12728 rounds 18662
0m0.004s 0m0.008s
339m25.906s 0m13.897s
finished 2026-12-12T19:59:41Z
equals the object, byte for byte
PASS
```

339·60 + 25.906 + 13.897 = 20379.803 CPU seconds. This agrees with the 20379.8 CPU seconds (about 5.7 hours, compiling included) stated in README.md, RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.

### Source reading (rr.cpp, cwlib.hpp, rebuild.sh)

- **Self-contained:** the rebuild depends only on files in the package: rr.cpp, cwlib.hpp, start-12717words.txt and the object. It also needs a C++17 compiler and Python 3, which it uses for one sha256.
- **Randomness:** every random draw comes from one `std::mt19937_64` seeded from `--seed`. This generator is fully specified by the C++ standard.
- **No clock, no threads:** neither file includes the chrono or ctime headers, uses `random_device` or starts threads. The one `thread_local` is a scratch vector.
- **Hash map:** an `unordered_map` exists only in the blocker's scan mode. There it is used for find and erase, never iterated, and the logs show hash mode anyway. The program's own hash multiset is never iterated for decisions either.
- **`--rounds`:** in `main`, `o.rounds` is used only as the loop bound, in the header string and in the `RESULT` line. A `--rounds 18662` run therefore makes the same rounds as a `--rounds 20000` run up to round 18662.
- **Header:** the header of a `--rounds 18662` run is `rr 26 6 11 <code> <out> --seed 4 --rounds 18662 --iters 20000 --no-fill | round 18662 M=12728`. This is the object's first line.
- **The comparison in rebuild.sh** is honest: `cmp -s object/A-26-6-11-12728words.txt "$T/rr2-out.txt"`, byte for byte, with the start file pinned by sha256.
- **Plain statement:** README.md, RUN_IT_YOURSELF.md and COMMANDS.md say plainly that only stage 3 is replayed and that stages 1 and 2 are not replayed by this package.

Earlier stages: I also read seed_to_rows.py, cwbst.cpp and chain.tsv. cwbst.cpp reads the process CPU clock only for its time limit, as COMMANDS.md states. I converted the 12504-word table code to rows myself, writing each word as 26 binary digits padded on the left. The result has sha256 0fa179065ba2c50bf5c9d05dc8c9fbfcb091adbe322ee491ec30e86a1241d462, the value COMMANDS.md gives.

### The replay of stages 1 and 2 in the package of pull request #1425

I fetched the replay log at the pinned commit given in how-we-built-it/COMMANDS.md once (HTTP 200, sha256 906c1d3095d5b9e70831efd353051407c4060178c662618a79e4a20af9e94f46).
- **Tabu runs:** the four tabu outputs have sha256 92f12fe0..., dfa5f7c3..., f44b4be0... and 2fa97572.... Each is marked "as recorded" and each equals its line in how-we-built-it/chain.tsv.
- **Stage-2 output:** its sha256 is 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, the value named in COMMANDS.md.
- **Header check:** I rewrote the first line of start-12717words.txt from `--rounds 20000` to `--rounds 19932`, leaving the body byte-identical. The result has sha256 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, so it matches.
- **`IMPROVE` lines:** that log's stage-2 `IMPROVE` lines equal those of logs/original-rr-seed2-run.log up to round 19932. Its stage-3 `IMPROVE` lines equal those of logs/original-rr-seed4-run.log up to round 9751.
- **A side note:** that log's "CPU seconds" lines all read 0.0. This is a flaw in the other package's log only, not a statement of this package.

## 4. The 12504-word table code

One curl request to https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H returned HTTP 200 with Last-Modified Tue, 01 Dec 2026 17:14:12 GMT and Content-Length 100041; the body has sha256 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130. I decoded it myself (h12504.py in my scratch folder): a `$BASE=16` line followed by 12504 hexadecimal words. They are 12504 distinct weight-11 words below 2^26, with minimum distance 6 over all pairs.

The object shares 10134 words with this code when character 0 of an object line is the most significant binary digit of the hexadecimal number, the convention of seed_to_rows.py. Reading the other way round gives 29 shared words. The 10134 equals the README's figure.

## Problems found

None that affect the claim. The only oddity, the 0.0 CPU-second lines, is in the replay log of the other package (pull request #1425).

## Reasoning

The object is a valid 12728-word (26,6,11) code; my own exhaustive check shows minimum distance 6. Its size is strictly greater than the table's current lower bound 12724 (label Ali) and not above the upper bound 42017.

The bounded replay of 400 rounds agrees line for line with both logs. The source supports every statement the package makes about determinism and about `--rounds`. The full log ends with a byte-for-byte match with the object, and its CPU time matches the stated figure. The package is plain that only stage 3 is replayed. The stage-1 and stage-2 replay it points to shows what it says.

I did not repeat the full 18662-round replay, only the first 400 rounds.

pass: true
