# REPRODUCE verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T01:41:23Z

## 1. Own check of the object (written from the definition before reading verify-it-yourself/)

I wrote my own checker (scripts/mycheck.py in my scratch folder, sha256 432d1ba297a57ef4770519bac43af45056d43250f2ab17d7accc541a51915d83). It reads every non-`#` line, requires length 25, alphabet {0,1}, weight 6, turns each word into a Python int, checks distinctness and computes popcount(x ^ y) for every pair (no sampling). Run with /opt/homebrew/bin/python3 -I.

object/A-25-4-6-7956words.txt:

```
sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b
bytes 206987
header lines 1 ['# rebuild: python3 src/merge2.py 25 6 run/m7955.tmp run/test/ch25tabd.final cells/cw-25-4-6.txt | exact bipartite merge alpha=7956']
words 7956
pairs 31644990 expected 31644990
hist 4:510010 6:3402407 8:10430823 10:12441788 12:4859962
min distance 4
VALID
```

This agrees with README.md, RUN_IT_YOURSELF.md and INDEX.csv (sha256 28ba1226..., 7956 words, 31644990 pairs, the same distance histogram, minimum distance 4). Only after this did I read verify-it-yourself/check_cw.py and RECEIPTS.md; the checker does the same full pair check and its recorded output matches mine.

how-we-built-it/start-own-7891words.txt (rebuild input):

```
sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
bytes 205211
header lines 1 ['# walk_d4_guided improved n=25 w=6 size=7891']
words 7891
pairs 31129995 expected 31129995
hist 4:502468 6:3347696 8:10259366 10:12237670 12:4782795
min distance 4
VALID
```

Its sha256 equals the value pinned in how-we-built-it/rebuild.sh and COMMANDS.md.

## 2. The table cell

One plain curl request at 2026-12-15T01:40:14Z (headers and body saved in my scratch folder):

```
http_code 200 size 133358
date: Tue, 15 Dec 2026 01:40:14 GMT
content-length: 133358
last-modified: Sun, 13 Dec 2026 21:22:48 GMT
etag: "208ee-6628a86df06be"
sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d
```

Same Last-Modified, ETag, length and sha256 as the-record-we-beat/RECORD.md.

From the page source, section `<h1><a name="d4">Bounds on A(n,4,w)</a></h1>` (followed by "For now, lower bounds only."), header columns w = 3 to 15, row `<th>25</th>`: the fourth cell (w = 6) is

```
<td><a href="cwc/d4/a25.4.6.7954H">7954</a><sup>Ali</sup></td>
```

Reference entry for the label (section "References for labels"): `Ali: Masoud Alipour, email 2026-12-10 with 4 new codes.` The cell prints a lower bound only; no upper bound. The mirror cell A(25,4,19) is not printed anywhere (the d = 4 table stops at column w = 15; no match for 25.4.19 in the page), so the cell to compare is the w = 6 one.

Johnson bound, recomputed: floor(21/2) = 10, floor(22*10/3) = 73, floor(23*73/4) = 419, floor(24*419/5) = 2011, floor(25*2011/6) = 8379 (my script printed `Johnson bound A(25,4,6) recursive 8379`). So 7954 < 7956 <= 8379: strict improvement by 2, below the Johnson bound.

## 3. Rebuild

I copied the package (tar made with COPYFILE_DISABLE=1 tar --no-xattrs, sha256 aadec52f2c531d9e97bef08f1fdf1d5bfa438871b1289fd49b5a40b94fce1355) to a Linux x86-64 machine (x86_64-linux-gnu, c++ = g++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0, Python 3.12.3; heavily loaded by other work) and ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` from the package folder, one process, started before my other steps. The path /work/data (the optional adjacency cache) does not exist there, so the adjacency table was computed fresh. replay.out is in my scratch folder (sha256 514b350d91c2609632dd56ff9ea26191c5ea62e98f4b38385af1f8a663e88831). Key lines:

```
started 2026-12-15T01:38:51Z
table code downloaded from https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H (sha256 82ca0052cc8ec3c40e0c336989dbbafce120b6ae2a202621f8414d5f4000563f)
start code, table (a25.4.6.7954H decoded): sha256 3a07b4c8... (equals the original run's file)
start code, ours (pull request #1348): sha256 644da944... (equals the original run's file)
round 1 IMPROVE 7947 overlap 7573
round 2 IMPROVE 7949 overlap 7719
round 10 size 7949 overlap 7717 best 7949
RESULT best 7949 final 7949 rounds 12
step 1 output (best code, 7949 words): sha256 of the words dcd8bf3d... (equals the original run's)
core 6496 Aex 1458 Bex 1453 edges 5979 matching 1452 alpha 7955 gainA 1 gainB 6
step 2 output (7955 words): sha256 f05104c6... (equals the original run's file)
round 1 size 7954 overlap 7732 best 7954
round 10 size 7954 overlap 7747 best 7954
RESULT best 7954 final 7954 rounds 10
step 3 output (final code, 7954 words): sha256 of the words 8c764615... (equals the original run's)
core 7468 Aex 487 Bex 486 edges 1683 matching 485 alpha 7956 gainA 1 gainB 2
0m18.520000s 0m0.520000s
finished 2026-12-15T01:39:11Z
step 4 output equals the object, byte for byte (sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b)
PASS
```

Comparison with how-we-built-it/logs/rebuild-run.log: after removing the start/finish lines, the `== step` lines (which carry clock times) and the `times` lines, `diff` reports no difference (exit 0). The only differing lines are those times and dates and the `times` CPU figures (for example 0m20.030000s 0m0.550000s in the log against 0m18.520000s 0m0.520000s in my run). Every line of logs/original-step1-b_100_3.err (5 lines) and logs/original-step3-ch25tabd.err (4 lines) appears verbatim in my replay.

What I read and found in how-we-built-it/:

- Inputs: rebuild.sh uses only the package files (chainarw.cpp, cwlib.hpp, merge2.py, start-own-7891words.txt, object/ for the final comparison) plus the one download of a25.4.6.7954H, in a mktemp folder. The one outside path is the optional cache /work/data/adj_25_6.bin, which only stores the computed adjacency; it was absent in my run and the result was the same.
- Randomness: chainarw.cpp seeds one std::mt19937_64 from the command-line seed and passes it to the ILS class of cwlib.hpp; all random choices are raw `rng() % k` (no library distributions). A grep of chainarw.cpp, cwlib.hpp and merge2.py found no clock, time, random_device, getpid, threads, OpenMP or async; the one `thread_local` is a scratch vector in a single-threaded program. merge2.py is deterministic (sorted orders, Hopcroft-Karp with sorted iteration). The `clk` counter in ILS is an operation counter, not a clock.
- First line of the object: merge2.py writes `# rebuild: python3 src/merge2.py` plus its arguments and `| exact bipartite merge alpha=N` itself, so the byte-for-byte comparison covers the header too.
- Comparisons in rebuild.sh: both start files are checked by full-file sha256; steps 1 and 3 are checked by sha256 of the non-`#` lines (COMMANDS.md explains the original files' headers name machine paths); steps 2 and 4 by full-file sha256; the final check is `cmp -s` of the step-4 output against object/A-25-4-6-7956words.txt, byte for byte, and FAIL otherwise. My replay reproduced every pinned value (dcd8bf3d..., f05104c6..., 8c764615..., and the final 28ba1226...). The original run's intermediate files are not in the package, so I cannot confirm the pinned values are theirs beyond the claimant's word; this does not affect the result, since the replay derives the object deterministically from the two start codes.
- Logs against COMMANDS.md: the step-1 lines (IMPROVE 7947, IMPROVE 7949, RESULT best 7949 final 7949 rounds 12), the step-3 lines (7954 every printed round, RESULT best 7954 final 7954 rounds 10) and the merge counts (common 6496, exclusive 1458/1453, matching 1452, alpha 7955; common 7468, exclusive 487/486, matching 485, alpha 7956) agree across COMMANDS.md, the original logs, rebuild-run.log and my replay. COMMANDS.md says openly that the merge lines come from the rebuild, not the original runs.
- CPU time: README.md and RUN_IT_YOURSELF.md state 20.6 CPU seconds, compiling included; the last `times` line of logs/rebuild-run.log is 0m20.030000s user + 0m0.550000s sys = 20.58 s for the children (compiler and programs), which rounds to 20.6. My run took 19.04 s by the same measure.
- Compiler and architecture used by me: g++ 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.2), invoked as c++ -O2 -std=c++17 by rebuild.sh, on x86_64-linux-gnu.

## 4. Independent decode of the table's code

One curl request at 2026-12-15T01:40:35Z: HTTP 200, 63641 bytes, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, raw sha256 82ca0052cc8ec3c40e0c336989dbbafce120b6ae2a202621f8414d5f4000563f (same as RECORD.md and the replay). My own decoder (scripts/decode_compare.py in my scratch folder, sha256 fbdba657cf5fbf4dcaa027c0964032b5fe38eeee93c741018613f89bb9fe3ca0) skips the `$BASE=16` line, reads 7954 distinct hex rows (largest value 25 bits), writes each as its 25-digit binary expansion, sorted, newline after each:

```
decoded sha256 3a07b4c81e3e41a58d729533b6bdf4942b7b693186a7bad7407e7dad33572f4f
object words in table code 7504
object words in own 7891 6737
```

The decoded sha256 equals the value rebuild.sh pins. My checker on the decoded file: 7954 words, 31629081 pairs (all), histogram 4:509760 6:3400735 8:10425544 10:12435451 12:4857591, minimum distance 4, VALID. So it is a valid 7954-word code for the cell, and 7504 of the object's 7956 words are in it, as README.md states (6737 shared with the 7891-word code, also as stated).

## Problems found

None that affect the claim. Not verified by me (side figures, not needed for the criterion): README.md's "7708 words in common with the table's" for the step-3 code and COMMANDS.md's "shares 7627 words with the object", since rebuild.sh deletes its temporary folder; and the overlaps with the 7951-word and 7800-word codes, which other files would be needed to check.

## Reasoning

The object is a valid binary constant-weight code with n = 25, w = 6, d = 4 and M = 7956, checked over every pair by my own program. The current table prints 7954 (label Ali) for A(25,4,6) and nothing for the mirror cell, so 7956 is a strict improvement of 2 and lies below the Johnson bound 8379, which I recomputed. The package's rebuild reran in full on a Linux x86-64 machine from the included 7891-word code and a fresh download of the table's 7954-word code, reproduced every pinned intermediate hash and the object byte for byte, matched the logged run line for line apart from times, and its programs take randomness only from the command-line seeds. My own decode of the table's code matches the pinned hash and the stated overlap.

pass: true
