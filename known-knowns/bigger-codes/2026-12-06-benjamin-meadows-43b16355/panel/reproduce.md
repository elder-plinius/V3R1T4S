# REPRODUCE verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:37:17Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library) from the definition before I opened verify-it-yourself/. It reads every non-comment line as a Python int, checks length 22, alphabet {0,1}, weight 7, distinctness, and computes the distance of every one of the M(M-1)/2 pairs (no sampling). Output on object/A-22-4-7-8356words.txt:

```
sha256 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3
comment lines 1 ['# fixedsize_d4otf n=22 w=7 size=8356 iter=26960613']
lines with bad length/alphabet/weight 0
words 8356 distinct 8356
pairs 34907190 expected 34907190
histogram 4:514225 6:3173677 8:9856549 10:12858894 12:7185344 14:1318501
min distance 4
PASS
```

sha256 (also from `shasum -a 256`), word count 8356, minimum distance 4 and the distance histogram all agree with README.md and RUN_IT_YOURSELF.md. Only after that did I read and run verify-it-yourself/check_cw.py; it prints the same histogram and PASS.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body kept in my scratch folder):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sun, 06 Dec 2026 14:19:22 GMT |
| Last-Modified | Sun, 06 Dec 2026 10:58:03 GMT |
| Content-Length | 131381 |
| sha256 of body | 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d |

Same Last-Modified, length and sha256 as the-record-we-beat/RECORD.md. In section "Bounds on A(n,4,w)" ("For now, lower bounds only"), the column headers are w = 3..15 and the row `<th>22</th>` reads `73.`, `385.`, `1386.`, `3927`, `8338<sup>p</sup>`, ..., so column w = 7 is `<td>8338<sup>p</sup></td>`. The table lists only w <= n/2, so the mirror cell A(22,4,15) is this same entry; it is not printed separately. The cell carries no link to a code file.

No upper bound is printed for d = 4, so I computed the Johnson bound myself (johnson.py: both recursions minimised, and the nested chain floor(22/7 floor(21/6 floor(20/5 floor(19/4 floor(18/3 floor(17/2))))))): 10032 for A(22,4,7) and for A(22,4,15). Check: 8338 < 8356 <= 10032 holds.

## 3. Rebuild on a Linux x86-64 machine

Compiler: g++ (Debian 14.2.0-19) 14.2.0, libstdc++, architecture x86_64. I read the slot wrapper first (it takes one of two lock folders, runs how-we-built-it/rebuild.sh at nice 10, removes the lock on exit) and started the rebuild through it. Full rebuild.out (kept in my scratch folder):

```
slot 1 taken 2026-12-06T14:17:17Z
fetched https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk (sha256 matches)
stage 1 output sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0
stage 2 last improvement: newbest 8347 thread 0 iter 5773
stage 2 output sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0
stage 3: SUCCESS tid 0 iter 9402 size 8348
stage 3 output sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
stage 4: SUCCESS tid 0 iter 26960613 size 8356
output equals the object file byte for byte (sha256 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3)
PASS
```

It ends in PASS. The final comparison in rebuild.sh is `cmp -s` of the whole output file against object/A-22-4-7-8356words.txt (comment line included), so it is byte for byte against the whole object.

### Replay sources against originals

I ran my own `diff` of each how-we-built-it/original/*.cpp against the matching *_replay.cpp; my output is byte-identical to the package's ils_d4.replay.diff, fixedsize_d4b.replay.diff and fixedsize_d4otf.replay.diff. The changes are exactly those COMMANDS.md lists: `#include <omp.h>` and every `#pragma omp` removed; `tid` fixed to 0; `time(0)` replaced by a start-second argument (same expression otherwise: `1234567+tid*100003+time0` for stage 2, `(unsigned)SEEDBASE+0x9e3779b9u*(tid+1)+(unsigned)time0` for stages 3 and 4); the wall-clock loop condition replaced by `iter<maxiter` (with `&&!found` kept); timing fields removed from log lines; usage text and argument parsing adjusted. None of these can change what a one-thread run computes: the generator is seeded with the same value given the same second, the parallel adjacency loop in stage 3 fills a deterministic table, critical sections are no-ops with one thread, and the iteration cap only decides where the run stops (stage 2 stops at its last improvement, stages 3 and 4 stop at SUCCESS before the cap matters; in stage 4 the cap equals the success iteration and the success test runs inside that same iteration). The Python changes (construct_product.py: fixed term choice instead of calling product_bound_var, import path; partitions_lib.py: partition folder from an environment variable) do not change the words built, as COMMANDS.md says; the recorded choice matches the `prod22_7` line of logs/construct_small.log.

### Inputs of the replay

rebuild.sh downloads only the four partition files (sha256-checked) and otherwise uses the package's own sources and fixed arguments: seeds/seedbases, start seconds 1795845506, 1796151698, 1796375321, iteration counts 5773, 100000000 (stage 3 ends at SUCCESS) and 26960613, and settings (perturb 8; threads 1, initlosspct 0, patience 100000, uphillpct 3). It depends on nothing else.

The start seconds were recovered afterwards by search (COMMANDS.md says so openly), not printed by the original runs. The full log agreement below makes it very unlikely that the replay differs from the original runs; it has no bearing on the validity of the object itself.

### Own stage-by-stage run and log comparison

I ran the four stages myself in my own folder on the same machine (my script mystages.sh, taking a replay slot the same way, at nice 10), keeping every intermediate file and log, from the partition files I fetched myself. Output hashes: prod22_7 02b8acf9..., ils.best bd8e4ccc..., s3 f9d3e411..., out 43b16355... (each equal to the recorded value), and `cmp` of my out.txt against the object: identical (also re-checked locally with `shasum` and `cmp`).

Log comparison, original logs in how-we-built-it/logs/ with the ` time X` fields deleted against my replay stderr:
- stage 2: all 9 `newbest` lines (8339 at iter 761 ... 8347 at iter 5773) identical; the replay adds only its two end lines (`thread 0 iters 5773 bestlocal 8347`, `FINALBEST 8347`), which the original log does not contain.
- stage 3: identical line for line (2 bestconf lines, SUCCESS at iter 9402, final counters swaps 9401 undos 0 perturbs 0 restores 0).
- stage 4: identical line for line: all 42 bestconf lines, `SUCCESS tid 0 iter 26960613 size 8356`, and the final counters `swaps 26960612 undos 4014 perturbs 269 restores 53 bucketbad 0`.

## 4. Published inputs and word overlaps

I fetched each partition file once with curl (all HTTP 200) and hashed them: part10.3/a.pk 3cd5c570..., part10.5/a.pk c3a387c6..., part12.4/by.pk a370052d..., part12.6/e.pk 20b5cdc5...; all four equal the sha256 values in how-we-built-it/rebuild.sh and RECORD.md, and the Last-Modified headers equal those in RECORD.md.

The start is not a hosted code file but a product built from these partitions, so I decoded the .pk files with my own code (myproduct.py: one character per weight-w word, words in increasing integer order, bit i = position i). Each class of each partition has minimum distance >= 4 inside it; class sizes: part10.3/a 10 classes, part10.5/a 9, part12.4/by 13, part12.6/e 10. My own product (largest class with largest, ties in file order, my own round-robin edge colouring of K12) has terms 924 + 5889 + 1512 + 13 = 8338 words and passes my checker (min distance 4). The replay's stage-1 file passes my structural check (every term is a union of complete products of one left class with one right class, paired by size rank; in the 5+2 term the right sides are disjoint perfect matchings of K12), and it shares all 8338 words with my own product.

Words of the object also present in each code (overlap.py):

| code | words | shared with the object |
|---|---|---|
| my own product from the partition files | 8338 | 7977 |
| stage 1 start code (replay) | 8338 | 7977 |
| stage 2 output | 8347 | 7979 |
| stage 3 output (the 8348-word code) | 8348 | 7976 |

These match README.md (7976 with stage 3, 7977 with the start code). The package names no hosted code file for this cell and the table cell links none, so there is no hosted-code overlap to report.

## Problems found

None that affect the claim. Notes: the start seconds were reconstructed by search rather than recorded at run time (disclosed in COMMANDS.md; confirmed by full log agreement); the original stage-2 log lacks the end-of-run lines, so that log alone does not show whether the original run improved further after iteration 5773, but the recorded stage-2 output hash equals the replay's and stage 3 starts from it. Novelty against arXiv papers is outside this role.

## Reasoning

The object is exactly what README.md says (8356 distinct weight-7 words of length 22, minimum distance 4, histogram and hash as stated), it lies strictly above the table's lower bound 8338 at my fetch and below the Johnson bound 10032, and it is rebuilt byte for byte from the four published partition files and the recorded seeds, both through the claimant's rebuild script and through my own staged run, with the original logs reproduced line for line.

pass: true
