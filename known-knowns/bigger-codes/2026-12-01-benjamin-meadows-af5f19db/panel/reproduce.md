# REPRODUCE verdict: constant-weight-codes, cell A(26,12,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:36:51Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `python3 -I`, Homebrew Python 3.15.2) from the definition before reading anything in verify-it-yourself/. It reads every non-header line as a Python int, checks length 26, alphabet {0,1}, weight 11, distinctness, and the distance of every pair (no sampling).

Output on object/A-26-12-11-42words.txt:

```
sha256 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e
words 42 distinct 42
pairs 861
histogram {12: 657, 14: 25, 16: 159, 18: 1, 20: 19}
min distance 12
RESULT OK
```

`shasum -a 256` gives the same hash. All of this matches README.md (42 words, minimum distance 12, 861 pairs) and the distance distribution printed in RUN_IT_YOURSELF.md. Afterwards I read verify-it-yourself/check_cw.py and ran `sh verify-it-yourself/run_checks.sh` on my copy: it ended in PASS with the same distribution, and all three planted-bug copies were rejected.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T03:35:56Z (headers and body saved in my scratch folder):

- HTTP status 200
- Date: Tue, 01 Dec 2026 03:35:57 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (body 130741 bytes)
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (identical to the hash in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch)

In section "Bounds on A(n,12,w)" the column headers run w = 7..16. Row 26 holds the cells w=7: 5, w=8: 13, w=9: 26, w=10: 33-37, w=11, w=12: 54-83, w=13: 58-91. The w = 11 cell in the page source is:

```
<td><span class="nw"><a href="cwc/d12/i26.11">41</a><sup>g</sup></span>-66<sup>S</sup></td>
```

So the lower bound is 41 and the upper bound 66. The table prints only w <= n/2 = 13, so the mirror cell A(26,12,15) is not printed separately; it is the same cell. 41 < 42 <= 66 holds. Since d = 12, the upper bound is printed and no Johnson bound computation is needed.

## 3. Rebuild

I copied the package into my scratch folder and, from that copy, ran `nice -n 15 sh how-we-built-it/rebuild.sh` once. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0. Architecture arm64, so no -mpopcnt; -O2 -std=c++17. The script's `python3` was Python 3.15.2. Full output:

```
seed sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff
start words: 37
step 1: size 42, random seed 5007: RESULT FOUND pen 0 steps 4228265 restarts 3 cpu 5.3
search output equals the object (without its first line), byte for byte
PASS
```

Wall time 7.5 s. The step count 4228265 is the same as chain.tsv and logs/original-runs.tsv. The original runs were on Linux x86-64 at -O3 -march=native, and this replay was on arm64, so the result does not depend on the platform.

What I read in how-we-built-it/:
- rebuild.sh takes in only the downloaded start code (pinned by sha256), seed_to_rows.py, cwbst.cpp and chain.tsv. The object file is read only in the final comparison: `grep -v '^#' object/A-26-12-11-42words.txt | cmp -s - "$prev"`. That is a byte-for-byte comparison of the object minus its `#` header line against the search output file. The comparison is honest.
- seed_to_rows.py, called as `shorten 15 1`, keeps the words with '1' at position 15 (0-based, left to right) and deletes that position. This is exactly the derivation stated in README.md. It does no other transformation and contains no embedded words.
- cwbst.cpp contains no embedded code words. Its only inputs are the command-line arguments (n, w, d, size, random seed, CPU limit, tabu min/max, restart threshold) and the start file. The random generator is std::mt19937 seeded from the argument. The 5 padding words come from a full Gosper enumeration of all C(26,11) words, because C(26,11)*37 is under the 4e9 threshold, so padding is deterministic. CPU time only decides when a run stops, not which path it takes. Restarts re-read the same start file. Output is written only when the penalty is 0, and only after an independent recomputation of the penalty.

So the replay depends only on the published start code with the stated shortening, the recorded random seed 5007, and the recorded settings (5 15 1000000).

## 4. Start code and shared words

One curl request to https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82 at 2026-12-01T03:36:32Z (rebuild.sh had made its own download of the same URL as step 3 required): HTTP 200, Last-Modified Fri, 16 Apr 2010 09:31:46 GMT, Content-Length 2296, sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff. That equals SEED_SHA in rebuild.sh.

My own derivation (derive.py in my scratch folder, independent of seed_to_rows.py):

```
seed words 82 weights [12]
seed min distance 12
shortened words 37 weights [11]
object words 42 also in start code 25
```

The shortened code has 37 words, matching README.md and the rebuild's "start words: 37". 25 of the object's 42 words are in the start code, matching README.md ("shares 25 of its 42 words with the start code").

## Problems found

None.

## Reasoning and scope

The object matches its stated hash, size and distance properties under a checker written from the definition. It improves the live table's lower bound (41) by one and stays within the upper bound (66). The rebuild from the public start code, using only the recorded seed and settings, reproduces the object byte for byte on a different architecture and compiler from the original. The arXiv comparisons (Echols, Lysenstoen and newer papers) that the success criterion also requires are outside the tasks assigned to the REPRODUCE role; I did not check them, and this verdict covers the four checks above.

pass: true
