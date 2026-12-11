# REPRODUCE verdict: constant-weight-codes, cell A(22,4,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:30:59Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder) from the definition before opening verify-it-yourself/. It reads every non-comment line, requires exactly 22 characters from {0,1}, stores each word as a Python int, and checks weight 8, distinctness and the distance of every pair (all i < j, no sampling). Output on object/A-22-4-8-16545words.txt:

```
sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
words 16545 bad lines 0
wrong weight 0
distinct 16545
pairs 136860240 expected 136860240
histogram 4:1258083 6:8426685 8:30373787 10:47690069 12:36101085 14:11718790 16:1291741
min distance 4
PASS
```

The sha256, word count (16545), minimum distance (4), pair count and the whole distance histogram agree with README.md and RUN_IT_YOURSELF.md. The file has one comment line (`# fixedsize_d4otf n=22 w=8 size=16545 iter=329047`) followed by 16545 word lines. After my own checks I read verify-it-yourself/check_cw.py; it performs the same checks and I found no fault in it.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html, saved with headers in my scratch folder:

| item | value |
|---|---|
| fetched (UTC, `date -u`) | 2026-12-06T14:17:05Z |
| HTTP status | 200 |
| Date | Sun, 06 Dec 2026 14:17:06 GMT |
| Last-Modified | Sun, 06 Dec 2026 10:58:03 GMT |
| Content-Length | 131381 |
| sha256 of body | 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d |

The page is the same version the claimant recorded (same Last-Modified, length and sha256 as the-record-we-beat/RECORD.md). In section "Bounds on A(n,4,w)" ("For now, lower bounds only."), row n = 22 reads w = 3..11: 73., 385., 1386., 3927, 8338, 16527, 25902, 37127, 40624. Column w = 8 is `<td>16527<sup>p</sup></td>`, with no link to a code file. The mirror cell A(22,4,14) is not printed (the table lists w up to n/2); by complement it equals A(22,4,8).

No upper bound is printed for d = 4, so I computed the Johnson bound myself (johnson.py): with both recursions A(n,4,w) <= floor(n/w A(n-1,4,w-1)) and A(n,4,w) <= floor(n/(n-w) A(n-1,4,w)), base A(m,4,2) = floor(m/2), it gives 20674. The plain weight-reducing chain gives 21087. So 16527 < 16545 <= 20674 holds: the margin is 18 words over the lower bound, and the size is below the upper bound.

## 3. Rebuild

Compiler and architecture: g++ (Debian 14.2.0-19) 14.2.0 on a Linux x86-64 machine.

I copied the package to the folder the brief names and started the slot wrapper (I read it first: it takes a free slot lock, runs how-we-built-it/rebuild.sh at nice 10 and releases the lock). The full rebuild.out (copied into my scratch folder) has ten "waiting for a free slot" lines, then:

```
slot 1 taken 2026-12-06T14:28:09Z
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/d.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ag.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ap.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/j.pk (sha256 matches)
stage 1 output sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff
stage 2: SUCCESS tid 0 iter 84294 size 16529
stage 2 output sha256 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad
stage 3: SUCCESS tid 0 iter 329047 size 16545
output equals the object file byte for byte (sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677)
PASS
```

It ends in PASS.

Replay source against original: my own `diff original/fixedsize_d4otf.cpp fixedsize_d4otf_replay.cpp` is byte-identical to how-we-built-it/fixedsize_d4otf.replay.diff. The differences are exactly the ones COMMANDS.md lists:
- `#include <omp.h>`, `omp_set_num_threads`, the `parallel` and `critical` pragmas and `omp_get_thread_num` are removed, and tid is fixed at 0.
- The seed term `(unsigned)time(0)` is replaced by the argument start_time (argv[12]). The seed formula is otherwise unchanged: `SEEDBASE+0x9e3779b9u*(tid+1)+start`.
- The loop condition `omp_get_wtime()-t0<tl` becomes `iter<maxiter`.
- The `time` fields are dropped from the SUCCESS and bestconf lines, and the usage text changes.

None of these changes what is computed for a one-thread run, for these reasons:
- In the original, the clock affects only the seed and the stopping time.
- With threads = 1, tid = 0 in both versions, and reset_seed gets the same loss percentage.
- Success is tested at the top of the loop after `iter++`, so with maxiter equal to the success iteration the loop still reaches that iteration.
- Every other random draw is `mt19937()` followed by `%`. The draws are fully specified by the C++ standard, and no `std::shuffle` or distribution object appears in this source (grep found none).

Recorded settings: the batch scripts in original/ compute SEEDBASE as `1000+int(time.time())%100000+idx*17` (stage 2, idx 0) and `730000+idx*911+int(time.time())%1000` (stage 3, idx 4). My recomputation gives 1000 + 1796154269 mod 100000 = 55269 and 730000 + 4*911 + 1796376221 mod 1000 = 733865, which matches the arguments in rebuild.sh. The program seconds are 1796154269 (2026-12-01T19:44:29Z) and 1796376222 (2026-12-04T09:23:42Z) per `date -u -r`, consistent with the dates in COMMANDS.md. The other arguments (initloss 0, patience 100000, uphill 3, one thread) match the batch scripts.

Inputs: the replay depends only on the five partition files rebuild.sh downloads (hash-checked), the recorded SEEDBASE values, start seconds and iteration counts, and those fixed settings. No unpublished file is read.

My own replay: I ran the stages in my own folder on that machine (script mystages.sh, output kept in my scratch folder as my_mystages.out, my_s2.log, my_s3.log, my_s2.txt). Stage 2 started from my own independently built start code (section 4), whose file has no header lines and a different file hash; the program sorts and deduplicates its input, so this does not matter. Results:
- Stage 2 output sha256 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad, as recorded.
- The stage 3 output is byte-identical to the object (`cmp` silent, sha256 f169f6d1...).
- I removed the ` time X` fields from logs/stage2-original-run.log and logs/stage3-original-run.log and compared them with `diff` against my replay's stderr. Both are identical line for line: header, seed count, every bestconf improvement line with its iteration and swaps, the SUCCESS line, the final counters (undos 24018, and for stage 3 perturbs 3 and undos 80703) and FOUND_FLAG.

The comparison with the object is honest: rebuild.sh uses `cmp -s` of the whole output file against object/A-22-4-8-16545words.txt, and my own `cmp` agrees.

Limit, stated for completeness: the original logs carry no absolute timestamps, so the recovered start seconds can be checked only by the fact that they reproduce every logged line, not against an independent clock. This does not affect the validity of the object, which section 1 settles on its own.

## 4. Published data and word overlaps

I fetched each of the five partition files once with curl (status 200 for all). Their sha256 values equal the ones in rebuild.sh:

```
7f03c2165a2202475b924ad2b70b0ce20e27abcf2e5add4d447cb88d0e9abf0f  part10.4/a.pk
4227c31bf6797d51f0b84ba3f9bd1e5d1e12d164879e7fa21e10603e61ae1aeb  part10.4/d.pk
8866dfb4405c83e111a81f013e184702c2820db4592e2561ddfd19c299c870a8  part12.4/ag.pk
83a70203a57ca5f65427add4db8b1eda32c4ab9eef4f4c21285ca99787246d60  part12.4/ap.pk
ddffecfc1b17701e828e38a79917bfa49ae29ee2d1f41a1cb17f71f01f3bd399  part12.6/j.pk
```

Their Last-Modified headers match RECORD.md: 09 Nov 2009 for the two part10.4 files and 22 Mar 2010 for the three part12 files.

I decoded the files with my own code (myproduct.py), reading one symbol per weight-w word in increasing integer order with bit i at coordinate i. The decoding checks out: each decoded file is a partition of all weight-w words, and every class has minimum distance >= 4. The same holds for my own round-robin 1-factorizations of K10 and K12 and for the complements used. I built the five product terms as COMMANDS.md describes, with sizes 51, 4620, 10591, 1260 and 5, for 16527 words in total. My checker passes this code (minimum distance 4). Its word lines are identical, in the same order, to the output of how-we-built-it/construct_product22_8.py run on the same files. The package script's output has sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff, the recorded stage-1 hash.

Words of the object (16545) found in each code:
- the start code (16527 words): 15251
- the stage-2 code (16529 words, sha256 0e345e0f...): 15246
- hosted codes for this cell: none exist to compare. The table cell has no code link, and the package names no hosted code for A(22,4,8). It mentions the hosted A(24,4,8) code only as an input to a derived-code bound in HOW_WE_FOUND_IT.md, which belongs to another cell.

These counts agree with README.md (15251 and 15246) and with the construction described in how-we-built-it/COMMANDS.md.

## Problems found

None that affect the claim. Minor notes:
- The header comment of original/fixedsize_d4otf.cpp says "for d=6 constant-weight codes" and mentions distance-4 conflicts. The code itself builds conflicts only at distance 2, which is correct for d = 4, so only the comment is stale.
- The original stage-1 run used scripts that depend on a third-party repository. The package replaces them with its own script, which I confirmed builds the recorded start file from the hosted partition files.

## Reasoning

The object is a valid binary constant-weight code with n = 22, w = 8 and d = 4, and has 16545 words. That is strictly greater than the table's lower bound 16527 for A(22,4,8) (the mirror cell A(22,4,14) is the same entry) and below the Johnson bound 20674. The rebuild from published data, run through the required wrapper, ends in PASS. My own independent start-code build plus stage replay reproduces the intermediate code and the object byte for byte, and reproduces every line of both original search logs apart from the timing fields. The only replay changes are the documented diff, and none of them can change what is computed. Comparison with other papers' values is outside the REPRODUCE role.

pass: true
