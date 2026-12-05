# REPRODUCE verdict: constant-weight-codes, cell A(28,8,10)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T03:56:28Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder) from the definition before reading verify-it-yourself/. It stores words as Python ints, checks length 28, alphabet 0/1, weight 10, distinctness, and the distance of every pair (no sampling). Run with `python3 -I` (standard library only) on object/A-28-8-10-2175words.txt:

```
sha256 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0
header lines (#): 1
rows 2175 bad length/alphabet 0
weights {10: 2175}
distinct 2175
pairs 2364225 expected 2364225
histogram 8:237927 10:221729 12:803285 14:619844 16:360963 18:111051 20:9426
min distance 8
OK
```

`shasum -a 256` gives the same sha256. Word count, minimum distance and the distance histogram all match README.md and RUN_IT_YOURSELF.md exactly. I read verify-it-yourself/check_cw.py only afterwards; it does the same checks plus the bounds comparison.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

- HTTP status 200, fetched 2026-12-04T03:12:34Z
- Date: Fri, 04 Dec 2026 03:12:34 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004
- sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7

This is the same page (same Last-Modified, length and sha256) as recorded in the-record-we-beat/RECORD.md. In the section "Bounds on A(n,8,w)" (columns w = 5..14), row n = 28, column w = 10 reads:

```
<td><a href="cwc/d8/a28.8.10.2167H">2167</a><sup>Sma</sup>-7016<sup>S</sup></td>
```

Lower bound 2167, upper bound 7016. The mirror cell A(28,8,18) is not printed, because the table only goes up to w = 14 = n/2. It equals A(28,8,10) by complementation. Since d = 8, the table prints an upper bound and no Johnson computation is needed. Check: 2167 < 2175 <= 7016 holds (margin 8).

## 3. Rebuild

I copied the package to a fresh subfolder (attempt-2) of the named remote folder on a Linux x86-64 machine. An earlier attempt in that folder had ended with "curl: (7) Failed to connect to aeb.win.tue.nl ... download failed / FAIL", meaning the site was unreachable at that time. I started the replay through the required slot wrapper. Before using it I read the wrapper: it takes a mkdir lock slot and runs how-we-built-it/rebuild.sh at nice 10. Compiler: c++ (Debian 14.2.0-19) 14.2.0, i.e. g++, x86_64, flags from rebuild.sh: -O2 -mpopcnt -std=c++17. Full rebuild.out (copied to my scratch folder, sha256 3e213cf437d8e459ac9991e593c4fc27ab2f00a51c80ed7bd1ea1bb18282ac15):

```
slot 1 taken 2026-12-04T03:12:13Z
seed sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30
start words: 2167
step 1: size 2168, random seed 5301: RESULT FOUND pen 0 steps 19436051 restarts 19 cpu 1018.7
step 2: size 2169, random seed 1006: RESULT FOUND pen 0 steps 0 restarts 0 cpu 7.4
step 3: size 2170, random seed 5044: RESULT FOUND pen 0 steps 14659269 restarts 0 cpu 732.7
step 4: size 2171, random seed 1011: RESULT FOUND pen 0 steps 1976166 restarts 1 cpu 113.8
step 5: size 2172, random seed 1007: RESULT FOUND pen 0 steps 4825 restarts 0 cpu 7.8
step 6: size 2173, random seed 5023: RESULT FOUND pen 0 steps 5195809 restarts 5 cpu 282.8
step 7: size 2174, random seed 5009: RESULT FOUND pen 0 steps 4563986 restarts 4 cpu 249.5
step 8: size 2175, random seed 1015: RESULT FOUND pen 0 steps 2021686 restarts 2 cpu 113.9
search output equals the object (without its first line), byte for byte
PASS
```

The output ends in PASS. Every step count equals the count in how-we-built-it/chain.tsv and in logs/rebuild-run.log.

What I read in how-we-built-it/:

- rebuild.sh downloads the start code, checks its sha256, converts it with seed_to_rows.py (no lengthen/shorten argument, so the words are converted unchanged in file order), compiles cwbst.cpp and chains the 8 runs from chain.tsv, each run's output feeding the next. At the end it runs `grep -v '^#' object/... | cmp -s - "$prev"`, a byte-for-byte comparison of the final search output against the object with its one comment line removed. That comparison is honest: the object is only ever read, never written or copied into the search, and the object has exactly one `#` line.
- cwbst.cpp reads only its arguments and the start file. Its randomness is std::mt19937 with `%`, with no implementation-defined distributions. Padding words come from a random sample drawn with a sub-generator seeded from the main one. unordered_set is used for membership tests only. The CPU limit only decides when to stop. So the result depends only on the start code, the seed and the tabu settings, which is consistent with getting identical step counts on a different machine and compiler.
- how-we-built-it/start-order.txt does not exist. I expanded the hosted $BASE=16 start code with my own code and confirmed that seed_to_rows.py produces exactly my 2167 rows in the same order.

## 4. Start code and overlap

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H: HTTP 200, Date Fri, 04 Dec 2026 03:12:36 GMT, Last-Modified Thu, 26 Nov 2026 22:02:10 GMT, Content-Length 17345, sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30. This equals SEED_SHA in how-we-built-it/rebuild.sh. My own expansion (seedcheck.py in my scratch folder, derivation per README.md: the code itself, hex words of 28 bits, no lengthening or shortening):

```
start words 2167 distinct 2167 max bits 28
start weights {10: 2167}
start min distance 8
object words 2175 in start code 1946 new 229 start words dropped 221
```

1946 shared words matches README.md ("shares 1946 of its 2175 words with the start code"). The object is therefore a local-search modification of the hosted 2167-word code, as the claim states and credits.

## Problems found

None that affect this role. Two observations:

1. The step counts in how-we-built-it/chain.tsv come from a replay, not from the original runs (COMMANDS.md says the original step records were lost). The per-step count check is therefore a self-consistency check. The byte-for-byte comparison with the object does not depend on it, and it passed.
2. CPU times differ from the original (for example step 1: 1018.7 s here vs 960.4 s originally), as expected across machines. Timing does not affect the result.

## Reasoning

The object is exactly what the claim says: 2175 distinct weight-10 words of length 28 with minimum distance 8, sha256 as stated. Against the live table cell (lower 2167, upper 7016) it is a strict improvement within the upper bound. The published program, the recorded seeds and settings, and the hosted start code (sha256 verified) rebuild it byte for byte on an independent Linux x86-64 machine with a different compiler than the original. The arXiv comparisons belong to other roles and were not part of this check.

pass: true
