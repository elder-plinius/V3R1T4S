# REPRODUCE verdict: constant-weight-codes, cell A(19,4,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-27T19:39:41Z

## 1. Independent check (own checker, written before reading verify-it-yourself/)

Checker: scratch/mycheck.py (stdlib, words as ints, all pairs, no sampling). Run with /opt/homebrew/bin/python3 -I from the package folder.

```
file: object/A-19-4-7-3327words.txt
sha256: 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
bytes: 66673
non-0/1 lines: 1 ['# rr 19 4 7 <code> <out> --seed 202 --iters 30000 --fmin 0.20 --fmax 0.40 --work 1e8 --rounds 1000000000 --no-fill | round 23 M=3327']
rows: 3327 bad length/weight: 0
distinct: 3327
pairs: 5532801 expected: 5532801
min distance: 4
histogram: {4: 180894, 6: 803141, 8: 1945302, 10: 1797727, 12: 719405, 14: 86332}
RESULT: PASS
```

Second method (scratch/maximal.py, 6-subset form of d >= 4 for w = 7): every word's 7 six-subsets are distinct across the code (23289 = 7 x 3327), and the object has 0 free words (it is maximal); Porto's 3312 code also has 0 free words, matching the package's fill log.

```
rows-3312.txt words 3312 6-subsets 23184 expected 23184 free words 0
../pkg/object/A-19-4-7-3327words.txt words 3327 6-subsets 23289 expected 23289 free words 0
```

## 1b. Package checks

`PATH=/opt/homebrew/bin:$PATH sh verify-it-yourself/run_checks.sh` (Python 3.15.3), exit 0:

```
== exact check of the code against the table cell
file sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d
n = 19, d = 4, w = 7, words read: 3327
pairs checked: 5532801 (all of them)
distance distribution: 4:180894 6:803141 8:1945302 10:1797727 12:719405 14:86332
minimum distance: 4
table lower bound 3317, upper bound 3876, size 3327: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 5, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

`time -p`: real 1.05, user 0.97, sys 0.04. Distance histogram identical to my checker's.

## 2. Table page (one plain curl, default User-Agent)

```
http_code=200
date: Sun, 27 Dec 2026 19:36:55 GMT
last-modified: Sun, 27 Dec 2026 17:55:02 GMT
etag: "20bae-663a141aa0b4f"
content-length: 134062
46334a0c8d9c17beb9a6aa587c0fefa4d794090b2bb1becccc5122ca12eeee71  Andw.html
```

Same sha256, ETag and Last-Modified as the package's RECORD.md fetch. Section header (line 568-569): `<h1><a name="d4">Bounds on A(n,4,w)</a></h1>` / "For now, lower bounds only. Optimum values are indicated by a dot." Row 19, column w = 7 (line 648):

```
<td><a href="cwc/d4/a19.4.7.3317H">3317</a><sup>Ata</sup></td>
```

Label (line 239): `Ata: Yair Nik Atala Ríos, email 2026-12-27 with 12 new codes.`

3327 > 3317 (margin 10). The page shows no upper bound for this section. Recursive Johnson bound, computed independently (scratch/overlaps.py, and a min over both Johnson recursions A(n,w) <= floor(n/w A(n-1,w-1)) and floor(n/(n-w) A(n-1,w))): 3876. 3327 <= 3876.

## 3. Replay evidence

Downloads (one curl each):

```
a19.4.7.3312H http_code=200 size=19160   last-modified: Sat, 26 Dec 2026 18:24:00 GMT
a19.4.7.3317H http_code=200 size=19189   last-modified: Sun, 27 Dec 2026 17:55:02 GMT
a20.4.8.8280H http_code=200 size=48989   last-modified: Sat, 26 Dec 2026 18:24:00 GMT
821776afa9e624e2de08d620caae448c369b32c1ea15f0c2cc29ea2ad454050a  a19.4.7.3312H   (= HOSTED_SHA in rebuild.sh)
2e53b71c198b152be866865c7b54b1c07229a877b993bf4cc49c4ab61629e223  a19.4.7.3317H   (= RECORD.md)
64675e5f9c89c2e8cf3db509dba8f7491917fbb17a4ce62c4781c408223e0a43  a20.4.8.8280H   (= RECORD.md)
```

hex_to_rows.py output and rows sha256:

```
a19.4.7.3312H: 3312 words of length 19
718b47644cf9a72c1bee71268f9b10f0f4c28b426327acc5e52954643e429c9a  rows-3312.txt   (= ROWS_SHA in rebuild.sh)
```

My checker on the 3312 rows: 3312 distinct, weight 7, min distance 4, PASS. On the 3317 rows: 3317 distinct, min distance 4, PASS.

Source (rr.cpp sha256 dcfb8fcc...d80dce215, cwlib.hpp fb12f3d5...4858b5b; both byte-identical to the files at PR #1568 head a783cf02, fetched read-only through gh api). Determinism, read in source:
- RNG: one `mt19937_64` seeded from `--seed`, used only through raw `rng()` with `%` and `& 1`; no `<random>` distributions or `shuffle`, so the stream is fixed by the standard and is the same under libstdc++ and libc++.
- No clock, chrono, time, threads, signals or getenv. `static thread_local` in ILS::trySwap is a scratch vector, not a thread.
- `unordered_map` in Blocker is used only for find/erase of positions (scan mode, not used here: logs say `blocker hash`, which is the custom open-addressing CountMap with deterministic probing); no decision iterates a hash container.
- Every sort is on totally ordered keys (u64, or pair<u64,int>/pair<int,int> after unique), so results do not depend on sort stability. Floating point is limited to IEEE double products/quotients of the same inputs.
- The time limit is external (`timeout 600`); rr writes the output file only on a new best size, so the object is fixed by rounds 1-23 once no later improvement occurs.
Conclusion: output is a deterministic function of input file, arguments and seed.

rebuild.sh comparison: checks hosted sha256, rows sha256, compiles, runs `--rounds 23`, then compares the header with the object's header after `sed 's/--rounds 1000000000 /--rounds 23 /'` (the object header contains exactly `--rounds 1000000000 --no-fill`) and every word line with `cmp`. Sound; it does not test rr's exit status, but the byte comparison covers that.

Logs, read (not run; no compile or search on this Mac per run restriction):
- original-fill-seed1-run.log: `fill: 0 free words, added 0, M 3312` (agrees with my free-word count 0).
- original-rr-seed202-run.log, rebuild-run.log and replay-of-original-command.log all show the same IMPROVE sequence: rounds 2, 3, 8, 9, 15, 18, 22, 23 -> 3313, 3319, 3320, 3322, 3324, 3325, 3326, 3327. Original and replay both print `round 100 M 3327 R 1309 K 5743 best 3327 pattern` (same state at round 100, a determinism cross-check). Original reached round 200 in 600 s ("between 200 and 300 rounds" in COMMANDS.md); the replay reached round 100 at 7% CPU (contended machine, ran concurrently with rebuild.sh 18:32-18:35).
- Object header `| round 23 M=3327` agrees with the last IMPROVE line.
- replay log: binary sha256 4eb5cd1a...0e6206 (= COMMANDS.md), start.txt 718b4764... (= ROWS_SHA), output 85dfb651... (= object).
- rebuild-run.log: rebuilt file sha256 943ee3c2... (differs from the object only by the documented `--rounds 23` header), PASS; children CPU `0m15.190000s` user, `0m1.270000s` system.
- seed301 continuation: start 3327, best 3327 through round 1800 (`timeout 5400`, "about 1800 rounds" agrees).
- The 13:57:08Z object file time is not in any log and cannot be checked from the package; the lineage claim does not need it, because the logged byte-identical replay starts from the 3312 code alone.

## 4. Numbers in README.md against measurements

| README number | measured | ok |
|---|---|---|
| 3327 words, n 19, w 7, d >= 4 | 3327, all len 19, wt 7, distinct, min 4 | yes |
| sha256 85dfb651...e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d | same | yes |
| table lower bound 3317, label Ata, margin 10 | 3317 Ata, 10 | yes |
| Johnson bound 3876 | 3876 | yes |
| Last-Modified 17:55:02 GMT, page sha256 46334a0c... | same | yes |
| 5532801 pairs | 5532801 | yes |
| 3042 words shared with the 3312 code | 3042 | yes |
| 3038 words shared with the 3317 code | 3038 | yes |
| (RECORD.md) 3312 and 3317 share 3264 | 3264 | yes |
| 3312H 19160 bytes, sha256 821776af..., rows 718b4764... | same | yes |
| largest shortening of A(20,4,8) 8280 code = 3312 | 3312 (at every one of the 20 coordinates) | yes |
| A fill test found no free word | 0 free words | yes |
| reached 3327 in round 23 | logs | yes |
| about 1 second | real 1.05 s | yes |
| PR #1568 holds the same rr.cpp/cwlib.hpp | sha256 match at head a783cf02 | yes |
| PR #1364 by Denys Piven, ruin and recreate for CW codes | PR 1364 author DenysPiven, title "[claim] constant-weight-codes: A(26,6,11) >= 12544" | yes |
| "the replay above used 15.2 CPU seconds, compiling included" | 15.19 s user is the rebuild.sh run; the replay of the original command used 41.80 s user, 0.68 s system | wording error |

## Problems found

Material problems: none.

Wording errors:
1. README.md, "Check it yourself": `(a C++17 compiler, curl and Python 3; one core; the replay above used 15.2 CPU seconds, compiling included)`. The 15.2 s is the rebuild.sh run (logs/rebuild-run.log, 15.19 s user + 1.27 s system); the replay of the original command (logs/replay-of-original-command.log) used 41.80 s user and has no compile. Replace with: `(a C++17 compiler, curl and Python 3; one core; the rebuild in how-we-built-it/logs/rebuild-run.log used 15.2 s of user CPU time and 1.3 s of system time, compiling included)`. RUN_IT_YOURSELF.md has the same "15.2 CPU seconds" for the rebuild run; there it names the right log, so only add "of user CPU time (plus 1.3 s system)".
2. the-record-we-beat/RECORD.md: `gives at most 3312 words this way (coordinate 19)`. Every one of the 20 coordinates has exactly 3312 ones in the 8280 code, so "(coordinate 19)" suggests a single best coordinate that does not exist. Replace with: `gives exactly 3312 words this way at each of its 20 coordinates`.

Informational: README "Not claimed" says maximality of the object was not checked; I measured 0 free words (the object is maximal). The authors may keep the line as is.

## Reasoning

The object is a valid A(19,4,7) code of size 3327 by two independent exhaustive checks, and the package's own check passes with the same histogram. The table, fetched once at 19:36:55 GMT, is byte-identical to the version the package recorded and lists 3317 (Ata) with no upper bound; 3327 beats it by 10 and is below the Johnson bound 3876. The start code and rows hashes match rebuild.sh, the source is deterministic and portable in the ways that matter, rebuild.sh's comparison is sound, and the three run logs agree with each other and with the object's header. Lineage is supported by the logged byte-identical replay from the 3312 code alone; overlaps (3042 vs 3038) agree. Only two wording fixes are needed. Residual risk: the cell changed twice on 2026-12-27, so the margin should be re-read on the live table before filing.

pass: true
