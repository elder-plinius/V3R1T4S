# REPRODUCE verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T11:47:01Z

## 1. Own checker on the object and the rebuild inputs

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads each non-`#` line as exactly 28 characters of 0/1, stores words as Python ints, checks weight, distinctness and the popcount of x^y for every pair (no sampling), and counts shared words with other files.

| file | sha256 | words | weights | distinct | pairs checked | min distance |
|---|---|---|---|---|---|---|
| object/A-28-8-11-3888words.txt | 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb (112843 bytes, one `#` header line) | 3888 | all 11 | yes | 7556328 of 7556328 | 8 |
| how-we-built-it/start-3879words.txt | 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a (112491 bytes, no header) | 3879 | all 11 | yes | 7521381 of 7521381 | 8 |
| how-we-built-it/stage1-3887words.txt | c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8 (112818 bytes, one `#` header line) | 3887 | all 11 | yes | 7552441 of 7552441 | 8 |

Object distance histogram (my checker): `{8: 426681, 10: 814808, 12: 2054221, 14: 2372765, 16: 1317389, 18: 489023, 20: 78199, 22: 3242}`. This equals the distribution in RUN_IT_YOURSELF.md, and the sha256, size and minimum distance equal README.md. No malformed lines in any file. After my own check I also ran the claimant's `sh verify-it-yourself/run_checks.sh`: last line `PASS`, same histogram, all three planted bugs rejected.

## 2. The table cell

One plain curl request at 2026-12-18T11:04:30Z (my clock): HTTP 200, `date: Fri, 18 Dec 2026 11:04:31 GMT`, `last-modified: Thu, 17 Dec 2026 22:40:03 GMT`, `content-length: 133731`, sha256 of the body f008e756501e139ec2053876a3982811dc96ed840f9e9e69646e90023fc2d325 (the same page bytes as the-record-we-beat/RECORD.md lists). Headers and body are saved in my scratch folder.

Section "Bounds on A(n,8,w)", row `<th>28</th>`, seventh cell (header columns w = 5 to 14), read from the source:

```
<td><a href="cwc/d8/a28.8.11.3842H">3842</a><sup>Fra</sup>-11896<sup>KT</sup></td>
```

Lower bound 3842, label Fra ("Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."); upper bound 11896, label KT ("KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."). The mirror cell A(28,8,17) is not printed anywhere: the d = 8 table only has columns w = 5 to 14, and a search of the page for `28.8.17` / `28,8,17` finds nothing. 3842 < 3888 <= 11896 holds. The object also exceeds the public 3879-word start code (not in the table) by 9.

## 3. Rebuild

### (a) Reading how-we-built-it/

- Self-contained: rebuild.sh uses only how-we-built-it/start-3879words.txt, rr.cpp, cwlib.hpp, stage1-3887words.txt and object/, plus a C++17 compiler and python3 (for sha256 only).
- Randomness: one `std::mt19937_64`, seeded from `--seed`. All draws are `rng() % k` (no `uniform_int_distribution`, so the result does not depend on the standard library). No clock, no threads (`thread_local` in `trySwap` is a scratch buffer only). The `unordered_map` in `Blocker` is used only in scan mode, and only for lookups. This cell runs in hash mode (log line `blocker hash`). The open-addressing `CountMap` is used only for count lookups. Every vector that feeds a decision is sorted on unique keys first. I found no decision that depends on hash-container iteration order.
- Header: `write_code` writes `# ` + header as the first line. The header is built in `main` from argv without the file paths, plus ` | round r M=m`. So the object's first line is program output, and the byte-for-byte comparison covers it.
- `--rounds` only bounds `for (r = 1; r <= rounds; r++)` and goes into the header through argv. `read_code` cuts every line at `#`, so the header is ignored on input, as COMMANDS.md says. The code is also sorted after reading.
- rebuild.sh comparisons are honest: the start file's sha256 is checked against 360fc647...943a; the stage-1 output is checked both by sha256 (c787ac5f...c1f8) and with `cmp -s` against how-we-built-it/stage1-3887words.txt; stage 2 runs on the freshly built stage-1 output (not on the included file), and its output is compared with `cmp -s` against object/A-28-8-11-3888words.txt. Each failure path prints FAIL and exits 1.

### (b) My replays

I compiled how-we-built-it/rr.cpp myself on a Linux x86-64 machine with `c++ -O2 -mpopcnt -std=c++17` (`c++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0`, `uname -m` = x86_64). I then ran one nohup/nice 10 shell: stage 2 in full (seed 5, 180 rounds, from a copy of stage1-3887words.txt), then stage 1 for 300 rounds (seed 1, from a copy of start-3879words.txt). Real output (replay.out, copied to my scratch folder):

```
Fri Dec 18 11:02:08 UTC 2026
start M 3887 ball 119868 blocker hash
round 100 M 3887 R 151 K 163 best 3887 pattern
IMPROVE round 180 M 3888
RESULT start 3887 best 3888 rounds 180
Fri Dec 18 11:18:49 UTC 2026
start M 3879 ball 119868 blocker hash
round 100 M 3879 R 145 K 166 best 3879 pattern
round 200 M 3879 R 147 K 154 best 3879 pattern
round 300 M 3879 R 150 K 156 best 3879 pattern
RESULT start 3879 best 3879 rounds 300
Fri Dec 18 11:46:42 UTC 2026
```

- s2out.txt: sha256 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb, and `cmp` with object/A-28-8-11-3888words.txt reports no difference. My stage-2 replay reproduces the object byte for byte, header line included.
- Stage 2 lines: start line, round 100 and `IMPROVE round 180 M 3888` are identical to logs/original-rr-seed5-run.log lines 1 to 3 and to the stage-2 lines of logs/rebuild-run.log. Only the RESULT line differs from the original log (`rounds 180` against `rounds 20000`), as expected. It is identical to the rebuild log's stage-2 RESULT line.
- Stage 1 lines: start line and rounds 100, 200, 300 are identical to logs/original-rr-seed1-run.log lines 1 to 4 and to the first four stage-1 lines of logs/rebuild-run.log. My RESULT line (`best 3879 rounds 300`) differs, as expected for a 300-round run; no output file was written because the code did not grow.
- Stage 1 for its full 18086 rounds was not run by me (the brief excludes it). So the stage-1 output's byte equality with how-we-built-it/stage1-3887words.txt rests on the logged rebuild run and on the matching first 300 rounds. The object itself does not depend on it: stage 2 from the included 3887-word file reproduces the object.

### (c) logs/rebuild-run.log against the original logs

My script cmplogs.py compares every `start`, `round` and `IMPROVE` line:
- Stage 1: 189 lines in the rebuild, 189 expected lines from original-rr-seed1-run.log up to round 18086, 0 mismatches. IMPROVE rounds 3202, 3940, 11624, 13381, 16069, 17749, 18056, 18086 (M 3880 to 3887) appear in both.
- Stage 2: 3 lines in the rebuild, 3 expected lines from original-rr-seed5-run.log up to round 180, 0 mismatches.
- The rebuild log says `stage 1 output sha256 c787ac5f...c1f8, equals how-we-built-it/stage1-3887words.txt byte for byte`. Its last lines are `equals the object, byte for byte` and `PASS`.
- Times: started 2026-12-17T07:36:55Z, after stage 1 2026-12-18T10:33:53Z, after stage 2 2026-12-18T10:50:56Z. That is 27 h 14 min wall time, so "about 27.2 hours" is correct. The `times` line `1609m6.540000s 24m49.850000s` sums to 98036.39 s (computed), which matches the 98036.4 CPU seconds stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md. All three documents agree with the log.

## 4. Start code from the public source

One curl request for the VerifyHash raw file returned HTTP 200, 112491 bytes, sha256 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a. That is the value rebuild.sh pins. `cmp` with how-we-built-it/start-3879words.txt reports no difference. My checker on the download: 3879 distinct words, all weight 11, 7521381 pairs, minimum distance 8, valid.

Shared words (my checker): the object shares 3702 of its 3888 words with the 3879-word start code and 3811 with how-we-built-it/stage1-3887words.txt. Both counts match README.md. stage1-3887words.txt shares 3701 words with the start code.

## Problems found

None in the scope of this role. One limit, stated rather than counted as a problem: I did not replay stage 1 beyond round 300, as the brief instructs. Comparisons with arXiv papers belong to another reviewer's role and were not checked here.

## Reasoning

The object is a valid A(28,8,11) code of 3888 words, minimum distance 8, checked exhaustively by my own checker. It is strictly above the table's lower bound 3842 (Fra) that I read from the live page, and below the upper bound 11896 (KT). The program is deterministic given its seed and inputs. My independent compile and replay of stage 2 reproduces the object byte for byte. The first 300 rounds of stage 1 match the original and rebuild logs exactly. The rebuild log agrees line for line with both original logs and with the stated times. The included start code is byte for byte the public VerifyHash file, with the pinned sha256.

pass: true
