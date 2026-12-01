# REPRODUCE verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T06:56:07Z

## 1. Own check of the object

I wrote my own checker from the definition (mycheck.py in my scratch folder, Python 3 standard library, run with `-I`) before I read verify-it-yourself/. It stores each word as a Python int and checks length 31, alphabet {0,1}, weight 14 for every word, distinctness, and the distance of every pair with no sampling.

Output on object/A-31-10-14-1777words.txt (one `#` header line, then the words):

```
sha256 4108e488a7b16012d5428241a709b78d01fd0a5ee5e3506ebdff875b0c68cdef
M 1777
pairs 1577976 expected 1577976
histogram {10: 132622, 12: 265661, 14: 334029, 16: 458585, 18: 260772, 20: 105833, 22: 16614, 24: 3129, 26: 380, 28: 351}
min distance 10
OK
```

`shasum -a 256` gives the same hash. The sha256, word count (1777), minimum distance (10) and pair count (1577976) agree with README.md and with the brief. After my own check I ran the claimant's verify-it-yourself/run_checks.sh on a copy in my scratch folder. It printed the same distance distribution, rejected all three planted bugs and ended in PASS.

## 2. Table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T06:21:40Z (headers and body saved in my scratch folder):

- HTTP status 200
- Date: Tue, 01 Dec 2026 06:21:41 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT (the same as in README.md)
- Content-Length: 130741 (body size 130741 bytes)
- body sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef

In the section "Bounds on A(n,10,w)", the columns run w = 6 to 16. The row for n = 31 reads, in order: 31, 62-109, 124-322, 232-822, 465-2036, 651-4141, 1015-7259, 1395-10530, then for w = 14:

```
<td><a href="cwc/d10/a31.10.14.1771H">1771</a><sup>Mea</sup>-13519<sup>Po</sup></td>
```

So the lower bound is 1771 (label Mea) and the upper bound is 13519 (label Po). The mirror cell A(31,10,17) has w > n/2 and is not printed separately; by complement it is the same cell. The check 1771 < 1777 <= 13519 holds, with a margin of 6. This matches README.md and the-record-we-beat/RECORD.md. Comparison with the arXiv papers is outside the REPRODUCE role and was not checked here.

## 3. Rebuild

I copied the package to a Linux x86-64 machine (g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, invoked as `c++ -O2 -mpopcnt -std=c++17` by how-we-built-it/rebuild.sh). I started it through the required slot wrapper, after reading the wrapper: it takes a slot lock with flock and runs `nice -n 10 sh how-we-built-it/rebuild.sh`, nothing else. I polled with the brief's command until the last line was PASS, then copied rebuild.out into my scratch folder (244 lines, sha256 df2398a5a0448d7d94755c405edb8514f7d82f65adca47efe02c325765168a81). Its key lines:

```
seed sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
start words: 1467
step 1: size 1540, random seed 5003: RESULT FOUND pen 0 steps 270 restarts 0 cpu 3.2
...
step 237: size 1776, random seed 5023: RESULT FOUND pen 0 steps 5025391 restarts 5 cpu 138.0
step 238: size 1777, random seed 5019: RESULT FOUND pen 0 steps 24014560 restarts 24 cpu 673.9
search output equals the object (without its first line), byte for byte
PASS
```

All 238 steps ended in `RESULT FOUND pen 0`, and the per-step cpu values sum to 2014.1 s. rebuild.sh stops with FAIL if any step's step count differs from chain.tsv, so every step count matched the record.

What I read in how-we-built-it/ and what it shows:

- **Inputs.** rebuild.sh downloads only the start code a30.10.14.1467H and checks its sha256. It converts the code with `seed_to_rows.py ... 30 lengthen 0`, which appends one 0 digit to every word. No other input reaches the search except chain.tsv (size, random seed, tabu_min, tabu_max, restart_after for each step) and the previous step's output.
- **Randomness.** cwbst.cpp seeds its only generator (mt19937, plus a second mt19937 for padding that is seeded from the first) from the command-line seed. Nothing uses wall-clock time or any other entropy. Process CPU time is read only to stop at the cap, which is 3600 s in the replay and 1200 s in the original. A run stops either at FOUND or at the cap, so a larger cap cannot change a run that finished, and no step came near either cap.
- **Records agree.** chain.tsv has 238 rows, steps 1 to 238, sizes 1540 to 1777. Its (size, seed, steps) values match the FOUND rows of logs/original-runs.tsv exactly. The original CPU times in that log sum to 2965.6 s, which matches README.md's 2966.
- **Final comparison.** The comparison is `grep -v '^#' object/... | cmp -s - "$prev"`, a byte-for-byte check of the object file without its `#` line against the search output. It is honest.

## 4. Start code and overlap

One curl request to https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H at 2026-12-01T06:21:42Z:

- HTTP 200, Last-Modified Mon, 31 Aug 2026 11:21:27 GMT
- sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3, which equals SEED_SHA in how-we-built-it/rebuild.sh

My own code (overlap.py in my scratch folder) parses the `$BASE=16` format and pads each word to 30 binary digits. It finds 1467 distinct words of weight 14 with minimum distance 10, then appends a 0 to each word as README.md states. It reports that 1179 of the object's 1777 words are in the lengthened start code, which equals README.md's 1179. 339 object words end in 1, so they cannot come from the start code unchanged.

## Problems found

None in the claim. The only incident was operational: my first copy to the remote machine failed because GNU tar applies the package's read-only directory modes straight away. I copied the package into my scratch folder, made the copy writable, packed that copy, and re-extracted it into my own remote folder. The package itself was not modified.

## Reasoning

The object is what README.md says: 1777 distinct weight-14 words of length 31 with minimum distance 10, and the stated sha256. It is strictly above the table's lower bound 1771, which I re-read from a fresh fetch, and below the upper bound 13519. The rebuild depends only on the published start code (hash-checked, lengthened by a 0 column), the recorded seeds and settings, and deterministic code. It reproduced every recorded step count and ended in a byte-for-byte match with the object, ending in PASS. The overlap with the start code matches the README.

pass: true
