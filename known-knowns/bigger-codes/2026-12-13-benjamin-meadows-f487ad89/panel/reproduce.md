# REPRODUCE verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T06:03:57Z
note_2026-12-13: added by the packaging run, not by the reviewer. The replay in section 3 ran on a Linux x86-64 machine of the same type as the one that made original run 14 (not a different machine), with the different compiler setting of rebuild.sh (-O2 -mpopcnt instead of the original -O3 -march=native). This verdict was written on the package text of 2026-12-13 before a credit to Kerem Dilker's 3374-word code was added to README.md, HOW_WE_FOUND_IT.md, how-we-built-it/COMMANDS.md and the-record-we-beat/RECORD.md; the object, how-we-built-it/start-3400words.txt, cwbst.cpp, rebuild.sh and the logs did not change.
note_2026-12-13: added by the packaging run, not by the reviewer. After this verdict, pull request #1347 (3400 words) was merged on 2026-12-13T13:32:50Z, and the table was read again at 2026-12-13T17:27:27Z (Last-Modified Sun, 13 Dec 2026 14:23:30 GMT): the cell still reads 3399 (Fra) to 10460 (KT). README.md, RUN_IT_YOURSELF.md, INDEX.csv, how-we-built-it/COMMANDS.md and the-record-we-beat/RECORD.md were updated to that reading and to the merged 3400 as the best value known, which 3401 exceeds by 1; the object, how-we-built-it/start-3400words.txt, cwbst.cpp, rebuild.sh and the logs did not change.

## 1. Own checker on the object and the start file

I wrote my own checker from the definition (my scratch folder, mycheck.py: words read as Python ints, lines starting with `#` skipped and counted, every other line must be 27 characters of 0/1, weight of every word, distinctness, the distance of every pair with no sampling, full distance histogram). I wrote and ran it before reading anything in verify-it-yourself/, and I did not use the claimant's checker for any result below.

object/A-27-8-12-3401words.txt:

```
sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35 bytes 95722 comment_lines 1 bad_lines 0
M 3401 distinct 3401
weights {12: 3401}
pairs 5781700 expected 5781700
min_distance 8
histogram {8: 640861, 10: 308695, 12: 2417553, 14: 999161, 16: 1122065, 18: 240860, 20: 50318, 22: 899, 24: 1288}
VALID
shared_with how-we-built-it/start-3400words.txt 3361
```

how-we-built-it/start-3400words.txt (the rebuild's input):

```
sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53 bytes 95460 comment_lines 1 bad_lines 0
M 3400 distinct 3400
weights {12: 3400}
pairs 5778300 expected 5778300
min_distance 8
VALID
```

This matches README.md: sha256 prefix f487ad89, 3401 words, length 27, weight 12, minimum distance 8, 5781700 pairs, 3361 words shared with the 3400-word start code, start code sha256 prefix ffb0a04d.

## 2. The table

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body in my scratch folder):

```
http_code 200
date: Sun, 13 Dec 2026 05:29:29 GMT
content-length: 132946
last-modified: Sat, 12 Dec 2026 21:11:27 GMT
5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2  Andw.html
```

Section "Bounds on A(n,8,w)": the header columns are w = 5 to 14. Row n = 27, 8th cell (w = 12), from the page source:

```
<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>
```

Reference entries on the page: "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

Mirror cell A(27,8,15): not printed anywhere. The d8 main table's columns stop at w = 14 (row 27 has cells for w = 5 to 13), the d8 subtables cover only w = 5 to 8, and the page contains no link to a27.8.15. The page lists the cell only once, under w = 12. The Last-Modified date is the same as the one in README.md.

3401 > 3399 and 3401 <= 10460: both hold.

## 3. Rebuild (full replay of run 14)

I copied the package unchanged to a Linux x86-64 machine (g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, `uname -m` x86_64; rebuild.sh compiles with `c++ -O2 -mpopcnt -std=c++17`). From the package folder I ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &`, as one process on one core. The machine was loaded with other work (load average about 16.4 on 16 cores). The complete replay.out (copy in my scratch folder, sha256 3dd55397a439bfd050d108ec150584c768a5f9fc061e3e5aaace6bff8ee61a9c):

```
started 2026-12-13T05:27:05Z
start file sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
padlib size 8 minpen 2 base 3400
RESULT FOUND pen 0 steps 42004113 restarts 42 cpu 2082.8
0m0.000000s 0m0.000000s
34m43.710000s 0m0.200000s
finished 2026-12-13T06:01:49Z
search output equals the object (without its first line), byte for byte
PASS
```

Comparison:
- how-we-built-it/logs/rebuild-run.log has the same lines except the times: `padlib size 8 minpen 2 base 3400`, `RESULT FOUND pen 0 steps 42004113 restarts 42 cpu 2033.3`, `times` second line `33m54.240000s 0m0.240000s`, and the same last two lines. My replay took 2083.9 CPU seconds (2083.71 user + 0.20 system); the claimant's log shows 2034.5. The difference fits a different, loaded machine.
- The step count 42004113 equals chain.tsv step 14, logs/original-runs.tsv (3401, seed 5081, cap 1200, FOUND, 999.5 s, 42004113 steps) and logs/runs-at-3401-and-3402.tsv line 102 (finished 2026-12-12T18:59:03Z). The object's first line ends its chain with `3401/5081/1200/999.5`, which is consistent with these. The step count itself is not written in the object's first line.
- CPU time statements: README.md, RUN_IT_YOURSELF.md, COMMANDS.md and verify-it-yourself/RECEIPTS.md all give 33m54.24s user + 0m0.24s system = 2034.5 CPU seconds, the RESULT line `cpu 2033.3`, and the original 999.5 s. All of these agree with logs/rebuild-run.log. COMMANDS.md gives a wall time of 04:51:52Z to 05:25:47Z, about 34 minutes, which matches the log's started/finished lines.

Code review of how-we-built-it/cwbst.cpp (sha256 b3dd92ead97e784dde31329985fade291cca7ad1489d26ac3c37c66a3dc4c36a, as COMMANDS.md states):
- Randomness: all random choices come from one std::mt19937 seeded with the seed argument. The sample uses a second mt19937 seeded from the first. Both generators are fully specified by the C++ standard. The unordered_set is used only for membership tests, never iterated, so its order cannot affect the output.
- Clock: CLOCK_PROCESS_CPUTIME_ID is read only in the stop test `(steps & 1023) == 0 && elapsed() >= timelimit` and in the printed cpu value. A run that reaches penalty 0 before the limit therefore takes the same path under a 7200 s limit as under 1200 s. The original run finished at 999.5 s, under 1200 s. My replay confirms this: same step count, byte-identical output.
- `#` lines: init_state skips empty lines and lines whose first character is `#`, as COMMANDS.md states. The start file's one `#` line is skipped, and 3400 words are read (`base 3400`).
- Sample size: C(27,12) = 17383860 <= 5e7, but 17383860 x 3400 > 4e9, so the code takes the random-sample branch with `k = (long)min(2e6, 4e9 / basem)`. For basem = 3400 this gives 1176470 (computed: `int(min(2e6,4e9/3400))` = 1176470). This agrees with README.md and COMMANDS.md.
- Restarts reuse the same sample (padlib is built once), as COMMANDS.md states.

rebuild.sh comparison: it uses `grep -v '^#' object/A-27-8-12-3401words.txt | cmp -s - out-3401.txt`. This drops every `#` line, not only the first line. The object has exactly one `#` line (its first; my checker counted comment_lines 1), so the comparison is byte for byte against the object without its first line, and the test is honest. The script also pins the start file by sha256 and requires the exact RESULT prefix `RESULT FOUND pen 0 steps 42004113 `.

Dependence: the rebuild needs only how-we-built-it/start-3400words.txt, how-we-built-it/cwbst.cpp and object/, all in the package, plus a C++17 compiler and python3 (for one sha256). It makes no network access.

What is and is not replayed: README.md, RUN_IT_YOURSELF.md and COMMANDS.md each state plainly that only run 14 is replayed, and that runs 1 to 13 are listed but not replayed here and are replayed in the package of pull request #1347.

Pull request #1347 package (one request each, raw URLs at commit 0aa00e81fea143ffd1335996a4e8de046eda16ff, all HTTP 200):
- object/A-27-8-12-3400words.txt: sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53. `cmp` against how-we-built-it/start-3400words.txt reports them identical (byte for byte).
- how-we-built-it/logs/rebuild-run.log: it checks the 3387-word download's sha256 (8e2143cf...), starts from 3387 words, and lists 13 steps, all `RESULT FOUND pen 0`. Its seeds and step counts are 5001/16231030, 1011/1229560, 5001/21031063, 1004/2202685, 5001/18185807, 1017/2240188, 5035/21564836, 5003/13697, 5019/7010489, 5001/4075161, 1005/2004901, 5039/26104279, 5037/29022137, the same as runs 1 to 13 of this package's chain.tsv. It ends with `search output equals the object (without its first line), byte for byte` and `PASS`.
- how-we-built-it/chain.tsv: its 13 rows are identical to rows 1 to 13 of this package's chain.tsv.
- how-we-built-it/cwbst.cpp: sha256 b3dd92ead97e784dde31329985fade291cca7ad1489d26ac3c37c66a3dc4c36a, matching COMMANDS.md and this package's copy.

I read that log but did not re-run the replay of runs 1 to 13. This review only confirms that its log shows what COMMANDS.md says.

## 4. Hosted 3387-word code, decoded independently

One curl request to https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H (HTTP 200, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT). I decoded it with my own script (my scratch folder, hexcheck.py: a `$BASE=16` directive, then one hexadecimal word per line):

```
sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe bytes 27105
directive $BASE=16
M 3387 distinct 3387
weights {12: 3387}
min_distance 8 pairs 5734191
shared_msb_first 3038
shared_reversed 3
```

It is a valid 3387-word (27,8,12) code, and its sha256 matches COMMANDS.md. Reading the hexadecimal value most significant bit first as the 0/1 string (this reproduces the object's first word from the first hex word, 2AE64C8), it shares 3038 words with the object, as the package says.

## Problems found

None that affect the claim. One minor point: rebuild.sh strips every `#` line rather than only the first line. This is equivalent here because the object has exactly one such line.

## Reasoning

The object is exactly what README.md describes: 3401 distinct weight-12 words of length 27, minimum distance 8, every pair checked. The live table's cell is 3399 (Fra) to 10460 (KT), and the mirror cell is not printed separately, so 3399 < 3401 <= 10460 holds. My full replay of run 14 from the pinned start file, on a different machine and compiler setting, reached penalty 0 after exactly the recorded 42004113 steps and reproduced the object byte for byte (PASS). The program's determinism, its use of the clock, its `#` handling and the sample size match the documentation. The start file is byte-identical to the pull request #1347 object, whose hosted log replays runs 1 to 13 with the same seeds and step counts, and the hosted 3387-word code decodes as stated, sharing 3038 words with the object.

pass: true
