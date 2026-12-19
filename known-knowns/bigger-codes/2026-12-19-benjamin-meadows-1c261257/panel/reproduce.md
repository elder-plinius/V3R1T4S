# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-19T21:26:25Z

## 1. The object, checked with my own checker

I wrote my own checker from the definition (my scratch folder, mycheck.py) before reading verify-it-yourself/. It reads every non-`#` line, requires 26 characters of 0/1, converts to a Python int, requires popcount 11, checks distinctness, and computes the Hamming distance of every pair (no sampling) into a histogram.

object/A-26-6-11-12750words.txt:

```
sha256 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6 bytes 344347
header lines 1 '# rr 26 6 11 <code> <out> --seed 26 --rounds 17200 --iters 20000 --no-fill | round 17200 M=12750'
words 12750 bad lines 0 distinct 12750
pairs 81274875 expected 81274875
min distance 6 histogram {6: 988744, 8: 4597773, 10: 14742335, 12: 24523645, 14: 22068550, 16: 11173632, 18: 2820059, 20: 346329, 22: 13808}
OK
```

This matches README.md (12750 words, sha256 1c261257..., minimum distance 6) and the distance distribution in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md exactly.

how-we-built-it/start-12741words.txt (the rebuild's input):

```
sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207 bytes 344104
words 12741 bad lines 0 distinct 12741
pairs 81160170 expected 81160170
min distance 6
OK
```

The object shares 12220 words with the start code (`comm` count), as README.md states. After my own checks I read verify-it-yourself/check_cw.py and run_checks.sh; they check the same properties from the definition.

## 2. The table cell

One curl of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-19T20:46:38Z: HTTP 200, Date Sat, 19 Dec 2026 20:46:39 GMT, Last-Modified Sat, 19 Dec 2026 14:10:04 GMT, Content-Length 133775, sha256 b8be30a89af2dc1690d91407935b800d234400475881efe62bf1b2f3a9dae07d (the same page sha256 and Last-Modified as the-record-we-beat/RECORD.md).

Section "Bounds on A(n,6,w)" (columns w = 4 to 14), row n = 26, eighth cell (w = 11), from the page source:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

Reference entries on the page: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." and "Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195". The mirror cell A(26,6,15) is not printed: the d = 6 table has columns only up to w = 14 and lists w at most n/2. 12750 > 12724 (margin 26) and 12750 <= 42017.

## 3. Start code and pull request #1460

The pinned file of COMMANDS.md (section "Start code") downloaded once: HTTP 200, sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207, `cmp` reports it identical byte for byte to how-we-built-it/start-12741words.txt.

The API record of pull request #1460 (HTTP 200): state closed, merged true, merged_at 2026-12-16T13:06:03Z, merge_commit_sha 0b8cb9d4b51cde82fa46454c5dbb20adaff1e03e, title "[claim] constant-weight-codes: A(26,6,11) >= 12741 (table 12724)". This agrees with the package (merged 2026-12-16T13:06:03Z, merge commit 0b8cb9d4).

From the #1460 package at the pinned commit (section "Stages 1 to 6"): its how-we-built-it/logs/rebuild-run.log (HTTP 200) ends with `equals the object, byte for byte` and `PASS`; its rr.cpp has sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and its cwlib.hpp fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same as how-we-built-it/rr.cpp and how-we-built-it/cwlib.hpp here and as COMMANDS.md states.

## 4. Rebuild

### Bounded replay (I did not repeat the full replay)

On a Linux x86-64 machine with g++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0, I compiled how-we-built-it/rr.cpp exactly as rebuild.sh does on x86-64 (`c++ -O2 -mpopcnt -std=c++17 -o rr how-we-built-it/rr.cpp`) and ran, on a copy of start-12741words.txt, the stage 7 command with `--rounds 400` in place of `--rounds 7784` (`./rr 26 6 11 in-12741.txt rr7-out.txt --seed 15 --rounds 400 --iters 20000 --no-fill`, nice 10, one process). It started at 20:44:12 UTC (`date -u` on that machine) and had finished by my poll at 21:26:14 UTC on 2026-12-19; the machine was loaded by other work. Full output:

```
start M 12741 ball 5941 blocker hash
round 100 M 12741 R 782 K 9558 best 12741 ball
round 200 M 12741 R 1110 K 3674 best 12741 pattern
round 300 M 12741 R 844 K 1992 best 12741 pattern
round 400 M 12741 R 930 K 9178 best 12741 ball
RESULT start 12741 best 12741 rounds 400
```

My comparison script (my scratch folder, cmplogs.py) reports the `start M` and `round` lines up to round 400 identical to stage 7 of how-we-built-it/logs/rebuild-run.log and to how-we-built-it/logs/original-rr-seed15-run.log. None of the three has an `IMPROVE` line up to round 400 (the first is at round 7784), so the comparison rests on the four `round` lines, which carry the region size, candidate count and ruin kind of those rounds. The RESULT line (best 12741, no output file written) is what the source predicts when no improvement occurs. This replay used a different compiler, standard library and architecture (GCC/libstdc++ on x86-64) from the claimant's runs (Apple clang 21.0.0 on macOS arm64), and still agreed line for line.

### The full rebuild log against the original logs

By program, for each stage I compared every `start M`, `round` and `IMPROVE` line of how-we-built-it/logs/rebuild-run.log with the matching original log, up to that stage's last round:

```
stage 7 seed 15 rounds 7784 compared lines 79 79 identical
  RESULT ['RESULT start 12741 best 12742 rounds 7784'] last IMPROVE IMPROVE round 7784 M 12742
stage 8 seed 18 rounds 11802 compared lines 122 122 identical
  RESULT ['RESULT start 12742 best 12745 rounds 11802'] last IMPROVE IMPROVE round 11802 M 12745
stage 9 seed 21 rounds 7117 compared lines 73 73 identical
  RESULT ['RESULT start 12745 best 12746 rounds 7117'] last IMPROVE IMPROVE round 7117 M 12746
stage 10 seed 26 rounds 17200 compared lines 177 177 identical
  RESULT ['RESULT start 12746 best 12750 rounds 17200'] last IMPROVE IMPROVE round 17200 M 12750
ALL STAGES IDENTICAL
```

Each stage's RESULT line agrees with its rounds and with its last IMPROVE line, and each stage's start size equals the previous stage's best. The original logs end with `RESULT ... rounds 20000` and have no IMPROVE line past the stage's last round, as COMMANDS.md says. The IMPROVE rounds match the table in COMMANDS.md.

Each stage's sha256 line in rebuild-run.log (2e7d53e9..., 7c764c2b..., aa9a67d7..., 1c261257...) and the start sha256 (5c2342dc...) each occur exactly once in rebuild.sh, in COMMANDS.md and in the log. The stage 10 sha256 is the object's sha256.

### Source reading (how-we-built-it/rr.cpp, cwlib.hpp, rebuild.sh)

- Randomness: one std::mt19937_64 seeded with `--seed`, used only through raw `rng()` calls with `%` (no std distributions, no shuffle), so the stream is the same across standard libraries. There are no clock calls and no threads. An unordered_map in the Blocker is used only for lookup and erase, never iterated. The only `thread_local` is a scratch vector. This agrees with COMMANDS.md.
- `--rounds` is used only as the loop bound in `main` and, through argv, in the header string. Nothing else reads it. So a `--rounds 7784` run makes the same rounds as a `--rounds 20000` run up to round 7784.
- `read_code` cuts every line at `#`, and `main` sorts the code after reading. So files that differ only in the header's `--rounds` number start the same run.
- The header is the fixed text "rr", n, d, w and the two literal path markers the program writes in place of the file names (rr.cpp, `main`), then the arguments after the paths, then " | round" with the round number and "M=" with the size. For the stage 10 command with `--rounds 17200`, saved at round 17200 with 12750 words, that is exactly the object's first line.
- The output file is written only when the code grows past every earlier size. That fits the bounded replay writing no file.
- The rebuild depends only on the package: the start file, rr.cpp, cwlib.hpp, the object (for the final `cmp`), a C++17 compiler and python3 for sha256. rebuild.sh checks the start file's sha256, checks each stage output's sha256 against a pinned value and fails otherwise, and compares the stage 10 output with the object using `cmp -s`. These checks are honest.
- Times: rebuild-run.log starts 2026-12-19T05:04:57Z and ends at stage 10, 2026-12-19T20:32:46Z (15 h 27 min 49 s, "about 15.5 hours"). Its last `times` line is 924m26.874s user + 0m50.384s system = 55517.258 s, matching 55517.3 CPU seconds (about 15.4 hours) in README.md, RUN_IT_YOURSELF.md, verify-it-yourself/RECEIPTS.md and COMMANDS.md. The log's final lines are `equals the object, byte for byte` and `PASS`.
- What is replayed: README.md, RUN_IT_YOURSELF.md and COMMANDS.md each say plainly that only stages 7 to 10 are replayed here and that stages 1 to 6 are replayed in the #1460 package (whose rebuild log I checked above).

## 5. The table's hosted 12724-word code

https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H, one curl: HTTP 200, sha256 b83cad4c7b8a7cdad209ec93268bd359405c6dbec39a5f38fed4718fde0ad59b (as in RECORD.md). My own decoder (my scratch folder, hexcheck.py) skips the `$BASE=16` line, reads each hexadecimal word and writes it as its 26-digit binary expansion: 12724 words, all below 2^26, all weight 11, all distinct, minimum distance 6 over all 80943726 pairs. It is a valid (26,6,11) code of 12724 words. 9032 of the object's 12750 words are in it (as README.md and RECORD.md state). With the coordinates reversed the overlap is 24.

## Problems found

None.

## Reasoning

The object is a valid A(26,6,11) code of 12750 words. That is strictly above the table's lower bound 12724 (label Ali) that I read from the live page, and within the upper bound 42017 (label Mo). The start file is byte for byte the merged object of #1460. The source supports every statement COMMANDS.md makes about determinism, `--rounds`, header handling and the output header. The full rebuild log agrees line for line with the four original logs, and its hashes and times agree with the package's documents. My bounded 400-round replay of stage 7, on a different compiler and architecture, agreed line for line with both logs. The package is plain that stages 1 to 6 are replayed elsewhere, and that package's rebuild log ends in PASS with identical program files. I did not repeat the full 15-hour replay of stages 7 to 10. For those stages I rely on the bounded replay, the line-for-line log agreement and the source reading, as this role allows.

pass: true
