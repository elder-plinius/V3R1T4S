# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T09:22:33Z

## 1. The object, checked with my own checker

(In the quoted header lines below, the program's two file arguments, which the files write as the words code and out in angle brackets, are shown as [code] [out].)

I wrote my own checker from the definition before reading verify-it-yourself/. It reads the words as Python ints and checks length 26, alphabet {0,1}, weight 11, distinctness, and the distance of every pair (no sampling); `#` lines are headers. Output on object/A-26-6-11-12729words.txt:

```
sha256 cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0 bytes 343779
header line 1 : # rr 26 6 11 [code] [out] --seed 7 --rounds 18105 --iters 20000 --no-fill | round 18105 M=12729
header lines 1 words 12729 distinct 12729
pairs 81007356 expected 81007356
min distance 6
histogram 6:986724 8:4584830 10:14699963 12:24446291 14:21991114 16:11131946 18:2807553 20:345265 22:13670
```

The sha256, the word count, the minimum distance and the histogram are the same as in README.md and RUN_IT_YOURSELF.md.

The same checker on how-we-built-it/start-12717words.txt (the rebuild's input):

```
sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b bytes 343455
header line 1 : # rr 26 6 11 [code] [out] --seed 2 --rounds 20000 --iters 20000 --no-fill | round 19932 M=12717
header lines 1 words 12717 distinct 12717
pairs 80854686 expected 80854686
min distance 6
```

The sha256 equals START_SHA in how-we-built-it/rebuild.sh. I read verify-it-yourself/check_cw.py and run_checks.sh only afterwards. They do the same exact all-pairs check, and the bounds they compare with match what I read from the page.

## 2. The table cell

I made one curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-13T08:25:46Z, and saved the headers and body in my scratch folder:

- HTTP status 200
- Date: Sun, 13 Dec 2026 08:25:46 GMT
- Last-Modified: Sat, 12 Dec 2026 21:11:27 GMT
- Content-Length: 132946
- sha256 of the body: 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2 (the same as the-record-we-beat/RECORD.md)

In section "Bounds on A(n,6,w)", the columns run w = 4 to 14. In row n = 26 the eighth cell, column w = 11, reads:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

The page's reference entries for these labels:

- "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."
- "Mo: B. Mounits, T. Etzion & S. Litsyn, ... Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) ≤ 42017."

The mirror cell A(26,6,15) is not printed anywhere: no column above w = 14, and no `a26.6.15` link. The comparison holds: 12724 < 12729 ≤ 42017.

## 3. The rebuild

### Bounded replays

Machine: a Linux x86-64 machine. Compiler: g++ (Debian 14.2.0-19), x86_64. I compiled how-we-built-it/rr.cpp with `-O2 -mpopcnt -std=c++17`, as rebuild.sh does on x86-64.

Before each start, the last line of the machine's heat-guard log read "hold", not at the floor and still hot. I ran exactly one replay at a time, each with nohup at nice 10. I did not repeat the full replay of 18662 + 18105 rounds; only the two bounded replays below were run.

**Replay 1**

- Command: `rr 26 6 11 in-12717.txt rr3-out.txt --seed 4 --rounds 400 --iters 20000 --no-fill`, on a copy of how-we-built-it/start-12717words.txt (sha256 6695194e...162b checked on the copy).
- Started 2026-12-13T08:25:24Z; finished before 08:53:52Z.
- Output (bounded3.out, sha256 fcc4ffb20f409e687511e8bef8a75595cb15f6a7f1ed3296021cc2ecb8a31eda):

```
start M 12717 ball 5941 blocker hash
round 100 M 12717 R 1361 K 6090 best 12717 pattern
round 200 M 12717 R 1044 K 3465 best 12717 pattern
round 300 M 12717 R 792 K 9581 best 12717 ball
round 400 M 12717 R 877 K 8931 best 12717 ball
RESULT start 12717 best 12717 rounds 400
```

**Replay 2**

- Command: `rr 26 6 11 in-12728.txt rr4-out.txt --seed 7 --rounds 400 --iters 20000 --no-fill`.
- Input: a copy of the 12728-word object of pull request #1445. I downloaded it once from that pull request's head commit. Its sha256 is 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161, as required. My checker found 12728 distinct words of weight 11, minimum distance 6, and header `# rr 26 6 11 [code] [out] --seed 4 --rounds 18662 --iters 20000 --no-fill | round 18662 M=12728`.
- Started 2026-12-13T08:54:01Z; finished before 09:22:29Z.
- Output (bounded4.out, sha256 223b999dd2b265154de6aebbc82d2e55deb08efdd662aa93caee69e298740ce5):

```
start M 12728 ball 5941 blocker hash
round 100 M 12728 R 793 K 9743 best 12728 ball
round 200 M 12728 R 886 K 9226 best 12728 ball
round 300 M 12728 R 788 K 9864 best 12728 ball
round 400 M 12728 R 929 K 9562 best 12728 ball
RESULT start 12728 best 12728 rounds 400
```

**Comparison with the logs** (my own script, comparing the start, IMPROVE and round lines up to round 400):

- Replay 1 against the stage-3 part of how-we-built-it/logs/rebuild-run.log: 5 vs 5 lines, identical.
- Replay 1 against how-we-built-it/logs/original-rr-seed4-run.log: 5 vs 5 lines, identical.
- Replay 2 against the stage-4 part of how-we-built-it/logs/rebuild-run.log: 5 vs 5 lines, identical.
- Replay 2 against how-we-built-it/logs/original-rr-seed7-run.log: 5 vs 5 lines, identical.

Neither stage has an IMPROVE line in its first 400 rounds (the first is round 836 in stage 3, and the only one is round 18105 in stage 4). So the bounded replays agree on the round lines: code size, ruin size R, candidate count K and ruin kind. As expected, no output file was written, because the code did not grow.

These values depend on the whole random path. So this is evidence that the program behaves the same way on a different platform and compiler (the package's rebuild log came from macOS arm64), but only for the first 400 rounds.

### Logs checked against each other, full length

- The stage-3 part of how-we-built-it/logs/rebuild-run.log equals how-we-built-it/logs/original-rr-seed4-run.log in all 198 start/IMPROVE/round lines up to round 18662.
- The stage-4 part equals how-we-built-it/logs/original-rr-seed7-run.log in all 183 such lines up to round 18105.
- The IMPROVE rounds are the ones listed in README.md.

### Source

**Randomness, clock and threads.** rr.cpp and cwlib.hpp draw all randomness from one std::mt19937_64 seeded with `--seed`. They read no clock and start no threads. The only `thread_local` is a scratch buffer. The hash containers are never iterated for a decision: CountMap is only counted and looked up, and the `unordered_map` in the blocker's scan mode is used only for lookups. Sorts are on distinct keys.

**`--rounds`.** `o.rounds` appears only as the loop bound, in the RESULT line, and in the header, which is built from the arguments. So a run with `--rounds 18662` or `--rounds 18105` makes the same rounds as a `--rounds 20000` run up to that round, and differs only in the header number and the RESULT line. This agrees with how-we-built-it/COMMANDS.md.

**Reading a code file.** `read_code` cuts every line at `#`, and `main` sorts the code after reading it. So the original stage-4 input (header `--rounds 20000`) and the 12728-word code of pull request #1445 (header `--rounds 18662`), whose bodies the package says are equal, start the same run. My replay 2 start line `start M 12728` and its round lines equal those of the original seed-7 log.

**Output header.** The output header is `# rr 26 6 11 [code] [out]` followed by the options in order, then ` | round r M=m`. For the stage-4 command this gives exactly the object's first line.

**-mpopcnt.** It changes only the popcount instruction, not the result.

**Self-containment.** The rebuild depends only on files in the package: how-we-built-it/start-12717words.txt, rr.cpp, cwlib.hpp, the object for the comparison, a C++17 compiler, and Python 3 for the sha256 checks.

**The comparison in rebuild.sh** is `cmp -s object/A-26-6-11-12729words.txt "$T/rr4-out.txt"`, which is byte for byte against the object file and therefore honest.

### rebuild-run.log, times and statements

The log ends:

```
IMPROVE round 18105 M 12729
RESULT start 12728 best 12729 rounds 18105
after stage 4, 2026-12-13T08:18:16Z; times:
0m0.006s 0m0.015s
631m11.244s 0m24.771s
equals the object, byte for byte
PASS
```

That is what rebuild.sh prints for a run that ends with the object. The CPU times work out as stated:

- Total: 631m11.244s + 0m24.771s = 37896.015 s, which matches the "37896.0 CPU seconds, about 10.5 hours" in README.md, RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.
- Stage 3: 333m51.454s + 0m13.909s = 20045.363 s, which matches COMMANDS.md's 20045.4.

The package says plainly in README.md, RUN_IT_YOURSELF.md and COMMANDS.md that rebuild.sh replays stages 3 and 4 only, and that stages 1 and 2 are described but not replayed here.

### The full-chain replay of pull request #1425

I read once the log at the pinned URL in how-we-built-it/COMMANDS.md (HTTP 200, sha256 906c1d3095d5b9e70831efd353051407c4060178c662618a79e4a20af9e94f46):

- Its four tabu outputs have sha256 92f12fe0..., dfa5f7c3..., f44b4be0... and 2fa97572..., each marked "as recorded". These are the four values in how-we-built-it/chain.tsv.
- Its stage-2 output has sha256 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, the value named in COMMANDS.md.
- I wrote how-we-built-it/start-12717words.txt with `--rounds 20000` in its header changed to `--rounds 19932`; the result has sha256 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, and the word lines are unchanged. The statement holds.
- Its stage-2 IMPROVE lines equal those of how-we-built-it/logs/original-rr-seed2-run.log, and its stage-3 IMPROVE lines up to round 9751 equal those of original-rr-seed4-run.log.
- That log has no round lines. Its "CPU seconds so far" lines all read 0.0, so its CPU accounting is not usable. That log belongs to the other package and is not used for any time stated in this package.

I also read how-we-built-it/seed_to_rows.py and how-we-built-it/cwbst.cpp. cwbst.cpp reads only the process CPU-time clock, and only for its stop limit, as COMMANDS.md states.

## 4. The 12504-word code, decoded myself

I downloaded https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H once:

- HTTP 200, Last-Modified Tue, 01 Dec 2026 17:14:12 GMT, Content-Length 100041
- sha256 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130

I decoded it after its `$BASE=16` line, reading each hexadecimal number's binary expansion, padded on the left to 26 digits, as the word:

- 12504 distinct words, each below 2^26 and of weight 11
- minimum distance 6
- 10125 of the object's 12729 words are in it, as README.md states

## Problems found

None in this package.

Minor and outside this package: the full-chain replay log of pull request #1425 reports 0.0 CPU seconds throughout.

## Limits of this review

- I did not repeat the full replay of stages 3 and 4 (18662 and 18105 rounds). The two bounded replays of 400 rounds each agree line for line with the rebuild log and the original logs.
- Rounds 401 onward are supported only by the claimant's logs, which agree with each other and with the source.

## Reasoning

- The object is what README.md says, checked exhaustively by my own checker.
- It exceeds the lower bound I read from the live table, 12724, and stays at or below the upper bound 42017. The mirror cell is not printed.
- The source supports every statement the package makes about determinism, `--rounds`, header handling and the byte-for-byte comparison.
- The CPU times agree with the log.
- The package is plain about what it replays.
- My bounded replays, on a different platform and compiler, agree line for line with both logs.

pass: true
