# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T01:49:52Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python 3 standard library, run with `-I`) from the definition before opening anything in verify-it-yourself/. It reads each non-`#` line, requires exactly 26 characters from {0,1}, stores the word as a Python int, checks the weight of every word, distinctness, and the distance of every pair (no sampling), and builds the distance histogram.

Output on object/A-26-6-11-13920words.txt:

```
sha256 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee
headers ['# rr 26 6 11 <code> <out> --seed 201 --rounds 227 --iters 20000 --no-fill --ruin pattern | round 227 M=13920']
words 13920
words with weight != 11 : 0
distinct 13920
pairs 96876240 expected 96876240
min distance 6
histogram {6: 1200005, 8: 5393973, 10: 17439590, 12: 29304580, 14: 26145659, 16: 13601715, 18: 3352736, 20: 421631, 22: 16351}
VALID (26,6,11) code with 13920 words
```

This matches README.md (13920 words, length 26, weight 11, minimum distance 6, sha256 1db9969f...) and the histogram printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md, which I read only after my own run. I did not run the claimant's checker.

## 2. The table page

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder): HTTP status 200, Date Wed, 23 Dec 2026 01:30:58 GMT, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 133813 (body 133813 bytes), body sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf.

In the section "Bounds on A(n,6,w)" (columns w = 4 to 14), row n = 26, the eighth cell (w = 11) is, from the source:

```
<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>
```

Lower bound 13887, label Smi; upper bound 42017, label Mo. Reference entry for Smi: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." The Mo entry (B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195) states A(26,6,11) <= 42017. The mirror cell A(26,6,15) is not printed anywhere on the page: the d = 6 table has columns up to w = 14 only, and the strings "26,6,15" do not occur. These values agree with README.md. 13887 < 13920 <= 42017: strict improvement of 33 words, within the upper bound.

## 3. Start code

The hosted file https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H was downloaded exactly once, with curl on the Linux machine used for the replay (so that the replay and this check use the same bytes; the copy was then transferred into my scratch folder, no second request). Status 200, Date Wed, 23 Dec 2026 01:09:33 GMT, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 111105, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422. This equals HOSTED_SHA in how-we-built-it/rebuild.sh and the sha256 in how-we-built-it/COMMANDS.md.

My own decoding (first line `$BASE=16`, each later line a hex number written as its 26-digit binary expansion) and checker:

```
words 13887
words with weight != 11 : 0
distinct 13887
pairs 96417441 expected 96417441
min distance 6
VALID (26,6,11) code with 13887 words
```

Overlap with the object (overlap.py in my scratch folder): 13597 object words are in the hosted code as written; 28 with the coordinates reversed. README.md's 13597 (and so 323 new, 290 removed) is confirmed; the "as written" orientation is the one rr.cpp uses (character i is coordinate i, and hex_to_rows.py writes the most significant bit first).

## 4. Rebuild

Bounded replay, on a Linux x86-64 machine, g++ (Debian 14.2.0-19) 14.2.0, Python 3.13.5. I copied the package there as a tar file, converted the downloaded start code with how-we-built-it/hex_to_rows.py (output `a26.6.11.13887H: 13887 words of length 26`; sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, equal to ROWS_SHA in rebuild.sh), compiled with `c++ -O2 -mpopcnt -std=c++17 -o rr how-we-built-it/rr.cpp` (as rebuild.sh does on x86-64), and ran once, in the background at nice 10:

```
./rr 26 6 11 start-13887.txt bounded1-out.txt --seed 106 --rounds 400 --iters 20000 --no-fill --ruin pattern
```

Started 2026-12-23T01:09:39Z; the output file's modification time gives about 15 minutes of wall time. Last line `RESULT start 13887 best 13911 rounds 400`; its output file has header `# rr 26 6 11 <code> <out> --seed 106 --rounds 400 --iters 20000 --no-fill --ruin pattern | round 310 M=13911` and my checker finds a valid (26,6,11) code of 13911 words.

By program (cmplogs.py in my scratch folder), the 21 `start M`, `IMPROVE` and `round` lines of my bounded replay (rounds 1 to 400) are equal, line for line, to those of stage 1 in how-we-built-it/logs/rebuild-run.log and to those of how-we-built-it/logs/original-rr-seed106-run.log up to round 400:

```
bounded vs rebuild stage 1 up to round 400: 21 vs 21 lines, equal=True
bounded vs original seed106 up to round 400: 21 vs 21 lines, equal=True
```

Full rebuild log against the original logs, every `start M`, `IMPROVE` and `round` line up to each stage's last round:

```
stage 1: rebuild 31 lines, original up to round 991 31 lines, equal=True
  result: ['RESULT start 13887 best 13918 rounds 991']
stage 2: rebuild 5 lines, original up to round 227 5 lines, equal=True
  result: ['RESULT start 13918 best 13920 rounds 227']
```

The stage sha256 lines in logs/rebuild-run.log (d8d9e48d... for 13918 words, 1db9969f... for 13920 words) equal the values pinned in rebuild.sh and the table in COMMANDS.md, and the final object sha256 equals what I measured on the object. I did not repeat the full replay (991 + 227 rounds); my replay covers the first 400 rounds of stage 1 only.

Source reading (rr.cpp, cwlib.hpp, hex_to_rows.py, rebuild.sh; sha256 of rr.cpp dcfb8fcc... and cwlib.hpp fb12f3d5..., as stated in COMMANDS.md):

- Randomness: one std::mt19937_64 seeded with `--seed`. No clock, no time limit, no threads (the only `thread_local` is a static scratch buffer), no `random_device`. The `unordered_map` in the blocker is used only for lookup and erase in scan mode; the run uses hash mode (`blocker hash` in all logs), whose own table is only queried for counts. No decision reads a container's iteration order.
- `--rounds` is used only as the loop bound in `main` and is copied, with all other options, into the header string; nothing else reads it. So a run with `--rounds 991` or `--rounds 227` makes the same rounds as the original `--rounds 20000` run up to that round, which my bounded replay and the log comparison bear out.
- `read_code` cuts every line at `#`, and `main` sorts the code after reading, so input files differing only in the header's `--rounds` number start the same run.
- The output header is `"rr " n d w " <code> <out>"` plus the options plus `" | round r M=m"`, written at each new best size. For stage 2 with `--rounds 227`, the last improvement is in round 227 (the last round), giving exactly the object's first line.
- logs/rebuild-run.log is consistent with a run ending in the object: stage 1 ends with an improvement in its last round 991, stage 2 in its last round 227, sha256 checks of both stages, `equals the object, byte for byte`, `PASS`. Wall time from `started 2026-12-22T23:59:56Z` to `2026-12-23T01:06:52Z` is 66 min 56 s; the last `times` line 66m41.640000s user + 0m12.600000s system = 4014.24 s, matching "4014.2 CPU seconds" in README.md, RUN_IT_YOURSELF.md and COMMANDS.md, and the times copied in verify-it-yourself/RECEIPTS.md.
- rebuild.sh checks are honest: it checks the sha256 of the downloaded file, of the converted start file, of each stage's output, and compares the stage 2 output with object/A-26-6-11-13920words.txt by `cmp -s`; every failure prints FAIL and exits.
- Dependencies: the rebuild uses only files in the package plus the pinned hosted file; the package holds no copy of the start code.
- The package is plain about what is replayed: README.md and COMMANDS.md say both stages are replayed from the hosted file, that the original runs used `--rounds 20000` and that the original logs were copied while those runs were still going (no RESULT line), which the logs show.

## 5. Maximality of the hosted code

My own C program (maxcheck.c in my scratch folder, standard library only; compiled with gcc 14.2.0 on the same Linux x86-64 machine) uses the fact that two weight-11 words are at distance below 6 exactly when they share at least 9 ones, stores every 9-subset of every code word, and tests every one of the C(26,11) weight-11 words:

```
code words 13887
weight-11 words enumerated 7726160
blocked 7726160
free 0
```

As a check that the program can find a free word, the same run on the hosted code with its last word removed gives `blocked 7726159`, `free 1`. So the hosted 13887-word code is maximal, as COMMANDS.md states (logs/original-fill-check-run.log: `fill: 0 free words`).

## Problems found

none

## Reasoning

The object is a valid (26,6,11) code of 13920 words by my own exhaustive check, strictly above the table's lower bound 13887 (label Smi) and below its upper bound 42017. The start code downloads with the pinned sha256, decodes to a valid 13887-word code that is maximal, and converts to the pinned start file. A bounded replay of the first 400 rounds of stage 1 with the package's own program agrees line for line with both the rebuild log and the original log, the full rebuild log agrees with the original logs up to each stage's last round, and the source supports the package's statements on determinism, `--rounds`, header handling and the rebuild checks. The full replay was not repeated by me.

pass: true
