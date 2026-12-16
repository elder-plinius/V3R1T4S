# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-14T05:05:31Z

## Note on the object file name

The review brief's summary line names the object as object/A-26-6-11-12734words.txt. The package holds only object/A-26-6-11-12741words.txt, and README.md, INDEX.csv and rebuild.sh all name that file. I judged object/A-26-6-11-12741words.txt (12741 words). The 12734-word code in the package is how-we-built-it/start-12734words.txt, the input of the rebuild, and README.md says it is not claimed.

## 1. My own exact check (written from the definition before I read verify-it-yourself/)

My checker (check.py in my scratch folder, Python standard library) reads each non-`#` line and checks that it is 26 characters long and uses only 0/1. It turns each line into a Python int, then asserts popcount == 11, that all words are distinct, and computes popcount(x ^ y) for every pair (all pairs, no sampling). I did not read verify-it-yourself/ before writing it. RUN_IT_YOURSELF.md prints the claimant's expected distance distribution, and mine agrees with it exactly.

Object, object/A-26-6-11-12741words.txt:
- sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207, 344104 bytes; one `#` header line: `# rr 26 6 11 <code> <out> --seed 13 --rounds 11082 --iters 20000 --no-fill | round 11082 M=12741`
- M = 12741, pairs 81160170 (= 12741*12740/2), minimum distance 6
- histogram {6: 987426, 8: 4592201, 10: 14722437, 12: 24490660, 14: 22036202, 16: 11156471, 18: 2815084, 20: 345873, 22: 13816}
- the sha256 and size agree with README.md and INDEX.csv.

Rebuild input, how-we-built-it/start-12734words.txt:
- sha256 5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476, 343915 bytes, header `# rr 26 6 11 <code> <out> --seed 11 --rounds 16297 --iters 20000 --no-fill | round 16297 M=12734`
- M = 12734 distinct words of length 26 and weight 11, 81071011 pairs, minimum distance 6. The sha256 equals the START_SHA in rebuild.sh.

## 2. The table

`curl -s -D andw.headers -o andw.html -w '%{http_code}' https://aeb.win.tue.nl/codes/Andw.html` gave:
- HTTP status 200
- Date: Mon, 14 Dec 2026 04:50:12 GMT
- Last-Modified: Sun, 13 Dec 2026 21:22:48 GMT
- Content-Length: 133358
- body sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d

This is the same page sha256 as the-record-we-beat/RECORD.md.

In the section "Bounds on A(n,6,w)" the columns run w = 4 to 14. Row n = 26 has cells for w = 4 to 13, and its w = 11 cell (eighth cell) reads:
`<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`
The page's reference entries for these labels:
- Ali: "Masoud Alipour, email 2026-12-10 with 4 new codes."
- Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195.

The mirror cell A(26,6,15) is not printed anywhere: row 26 stops at w = 13, and the string `a26.6.15` does not occur in the page. M = 12741 > 12724 (margin 17), and 12741 <= 42017. Both labels and bounds agree with README.md.

## 3. Rebuild

### Bounded replay (I did not repeat the full 11082-round replay)

Machine and compiler: a Linux x86-64 machine (uname -m x86_64), g++ 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.2). I compiled with `c++ -O2 -mpopcnt -std=c++17 -o rr how-we-built-it/rr.cpp`, as rebuild.sh does on x86-64. The copied input had the expected sha256 5c0e1801... I then ran `nohup nice -n 10 ./rr 26 6 11 in-12734.txt rr6-out.txt --seed 13 --rounds 400 --iters 20000 --no-fill`, as one process, from 04:47:42 to about 05:05 UTC. Its complete output (sha256 f85b11f118bf5b3b86dd0e2b3d7bc4c0be884ae9dec4aafd31d9594632f1ed7f):

```
start M 12734 ball 5941 blocker hash
round 100 M 12734 R 918 K 8983 best 12734 ball
round 200 M 12734 R 571 K 1027 best 12734 pattern
round 300 M 12734 R 1043 K 6521 best 12734 pattern
round 400 M 12734 R 481 K 733 best 12734 pattern
RESULT start 12734 best 12734 rounds 400
```

- The 4 `round` lines are byte-identical (cmp) to the first 4 `round` lines of how-we-built-it/logs/rebuild-run.log and of how-we-built-it/logs/original-rr-seed13-run.log.
- The `start` line is identical as well.
- My run has no `IMPROVE` line, and neither log has one before round 3736, so these lines agree too. Because there was no improvement, no output file was written, as the program intends.
- The result is the same on a different OS, architecture and compiler from the logs (macOS arm64, Apple clang), within these rounds.

### Logs compared with each other (all rounds up to 11082)

I took every `IMPROVE` and `round` line of logs/rebuild-run.log (117 lines: 110 `round` lines, 7 `IMPROVE` lines). I also took the lines of logs/original-rr-seed13-run.log with round <= 11082. The two lists are byte-identical (cmp).

The IMPROVE rounds are 3736, 5611, 5689, 6263, 6601, 10933 and 11082, giving sizes 12735 to 12741, as COMMANDS.md states. The seed-13 log has no IMPROVE after round 11082, and its last line is `RESULT start 12734 best 12741 rounds 20000`.

### Source against the package's statements (rr.cpp, cwlib.hpp)

- **Randomness.** All of it comes from one std::mt19937_64 seeded with `--seed` and used as `rng() % k`. There are no std distributions or std::shuffle, so the results do not depend on the standard library implementation.
- **Clock and threads.** There is no clock, time or random_device call, and no threads. The only `thread_local` is a scratch vector.
- **Hash container.** The one unordered_map (scan-mode Blocker) answers only membership questions and is never iterated in a way that affects decisions. The runs logged "blocker hash" in any case.
- **`--rounds`.** It is used only as the loop bound (`for r = 1..rounds`), in the RESULT line, and in the header, which is built from argv. So a `--rounds 11082` run makes the same rounds as a `--rounds 20000` run up to round 11082, and its output file differs only in that header number. The identical log lines above confirm this.
- **Header handling.** read_code (cwlib.hpp) truncates every line at `#`, and main sorts the code after reading. So input files that differ only in the header line give the same run.
- **Output header.** The header is written as `# ` + "rr 26 6 11 <code> <out>" + the options as given + " | round r M=m". For the rebuild's command line at round 11082 with M = 12741, this is exactly the object's first line. The words are written sorted.
- **Dependencies.** The rebuild depends only on files in the package (rr.cpp, cwlib.hpp, start-12734words.txt, the object for the comparison), a C++17 compiler and Python 3 for the sha256 check.
- **Earlier stages.** cwbst.cpp (stage 1) reads the clock only for its CPU-second stop (clock_gettime of process CPU time) and uses std::mt19937, as COMMANDS.md says. seed_to_rows.py writes the hexadecimal words as binary padded on the left to n digits, as stated.

### logs/rebuild-run.log against a run that ends with the object

- It starts at 2026-12-14T00:56:56Z, checks the start file's sha256 5c0e1801..., and gives the IMPROVE sequence above.
- It then prints `RESULT start 12734 best 12741 rounds 11082` and finishes at 2026-12-14T04:42:17Z.
- Its `times` lines are `0m0.004s 0m0.008s` and `221m9.788s 0m11.448s`, followed by `equals the object, byte for byte` and `PASS`.
- 221*60 + 9.788 + 11.448 = 13281.236 CPU seconds, which agrees with the 13281.2 CPU seconds (about 3.7 hours) stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md. The wall time of 3 h 45 min agrees with "about 3.8 hours".
- rebuild.sh compares with `cmp -s object/A-26-6-11-12741words.txt "$T/rr6-out.txt"`, which is a byte-for-byte comparison against the object file itself, header included. The comparison is honest.

### Is the package plain about what it replays?

Yes. README.md, RUN_IT_YOURSELF.md and COMMANDS.md each say that rebuild.sh replays stage 6 only and that stage 5 was replayed separately. They also say that stages 1 to 4 are not replayed by this package, and they point to the packages of pull requests #1448 (stages 3 and 4) and #1425 (stages 1 and 2).

### Stage 5

- **Script.** logs/stage5-replay.sh is rebuild.sh adapted to stage 5: a sha256 check of start-12729words.txt against cd966cf3..., then `./rr 26 6 11 in-12729.txt rr5-out.txt --seed 11 --rounds 16297 --iters 20000 --no-fill`, then cmp against object/A-26-6-11-12734words.txt. Its comment still says "sh how-we-built-it/rebuild.sh", a harmless leftover. COMMANDS.md explains that it ran in a folder where the 12734-word code was the object.
- **Log.** logs/stage5-replay-run.log runs from 2026-12-13T17:18:11Z to 22:28:34Z. It shows IMPROVE at rounds 383, 6733, 7311, 12684 and 16297, then `RESULT start 12729 best 12734 rounds 16297`, times `310m3.621s 0m14.766s` (= 18618.387 CPU seconds, matching the stated 18618.4, about 5.2 hours), `equals the object, byte for byte` and `PASS`. This is consistent with a run of that script that ends with a file equal to start-12734words.txt, whose header matches that command line at round 16297 with M = 12734.
- **Line comparison.** Its 167 `IMPROVE` and `round` lines are byte-identical to the lines of logs/original-rr-seed11-run.log with round <= 16297. That log ends with `RESULT start 12729 best 12734 rounds 20000`.
- **Repeat commands.** I downloaded the 12729-word object once from the pinned URL in COMMANDS.md (HTTP 200). Its sha256 is cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0, as stated. My checker finds 12729 distinct words of length 26 and weight 11 with minimum distance 6, and its header is `... --seed 7 --rounds 18105 ... | round 18105 M=12729`. The repeat commands (mkdir s5, curl, sha check, compile ../how-we-built-it/rr.cpp, run, `cmp rr5-out.txt ../how-we-built-it/start-12734words.txt`) are correct as written. I did not run stage 5.

### Earlier replays (read once at the pinned commits, through raw.githubusercontent.com at the same commit and path, all HTTP 200)

- **Pull request #1448 (commit 82bfb28b...).** Its how-we-built-it/logs/rebuild-run.log ends with `631m11.244s 0m24.771s`, `equals the object, byte for byte`, `PASS`. Its rr.cpp and cwlib.hpp have sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same as the files here. Its chain.tsv also equals the one here (sha256 aa2d76bf...).
- **Pull request #1425 (commit 2a100113...).** Its logs/full-chain-replay.log starts from the 12504-word download (sha256 3a9312aa...). The four tabu outputs have sha256 92f12fe0..., dfa5f7c3..., f44b4be0... and 2fa97572..., which equal the four sha256 values in how-we-built-it/chain.tsv. The stage-2 output sha256 is 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, as named in COMMANDS.md, and the log ends `PASS`. Side note: that log prints "CPU seconds ... 0.0" for every step, so it gives no timing. This concerns that earlier package, not this claim.

## 4. Overlap with the hosted 12504-word code (independent of the claimant's scripts)

`curl` of https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H gave HTTP 200, sha256 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130. The first line is `$BASE=16`, followed by 12504 hexadecimal words. My decoder (hex.py in my scratch folder) finds all words below 2^26, of weight 11 and distinct, with minimum distance 6 over all 78168756 pairs: a valid 12504-word (26,6,11) code.

I wrote each word as its binary expansion padded on the left to 26 digits. With that reading, 10025 of the object's 12741 words are in it, which agrees with README.md and RECORD.md. With the reversed digit order, only 29 are, so the left-padded reading is the one the construction used.

## Problems found

None that affect the claim. Minor points:
- The review brief's summary names the object with "12734words" in the file name; the package's object is the 12741-word file.
- logs/stage5-replay.sh carries a usage comment copied from rebuild.sh.

## Outside this role

I checked the table cell and its bounds. I did not check the arXiv papers (Echols, Lysenstoen, newer) that the criterion also names; README.md says they list no value above 12504 for this cell, and that is for the other reviewers to confirm.

## Reasoning

- **The object.** It is a valid code of 12741 words for (26,6,11) by my exhaustive check. It beats the table's lower bound 12724 (label Ali), which I read from the live page, and it stays within the upper bound 42017.
- **Stage 6.** My bounded 400-round replay on a different architecture and compiler agrees line for line with both the rebuild log and the original seed-13 log. The rebuild log and the original seed-13 log agree line for line up to round 11082. The source supports every statement in the package about randomness, the clock, threads, `--rounds`, header handling and the output header. The stated CPU times match the logs.
- **Stage 5 and earlier.** The stage-5 log is consistent and matches its original log, and the 12729-word input checks out. The pinned earlier replays say what COMMANDS.md claims.
- **What was not done.** I did not repeat the full replay: my bounded replay covered rounds 1 to 400 of 11082 (no IMPROVE event occurs in that range). The byte-for-byte reproduction of the object therefore rests on the claimant's log, which is consistent with the source and with my bounded replay.

pass: true
