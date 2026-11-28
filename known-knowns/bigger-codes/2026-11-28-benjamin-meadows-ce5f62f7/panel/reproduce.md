# REPRODUCE verdict: constant-weight-codes, cell A(29,12,13)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:46:06Z

## 1. Independent check of the object

I wrote my own checker (mycheck.py in my scratch folder) from the definition before opening verify-it-yourself/. It reads every non-`#` line of object/A-29-12-13-154words.txt, requires 29 characters from {0,1}, stores each word as a Python int, checks weight 13 and distinctness, and computes the distance of every pair (no sampling). Output (`/opt/homebrew/bin/python3 -I mycheck.py ... 29 12 13`):

```
sha256 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091
header lines 1 first line starts with #: True
words 154 distinct 154
pairs 11781 expected 11781
histogram 12:5523 14:85 16:5210 18:53 20:903 22:5 24:2
min distance 12
OK
```

`shasum -a 256` gives the same hash. The sha256, word count (154), minimum distance (12) and histogram all match README.md and RUN_IT_YOURSELF.md exactly. Only after this did I read verify-it-yourself/check_cw.py. It does the same checks, so it adds no independent evidence.

## 2. The table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T18:20:46Z. Headers and body are in my scratch folder (andw.headers, andw.html).

- HTTP status: 200
- Date: Sat, 28 Nov 2026 18:20:46 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606
- sha256 of the body: c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is identical to the claimant's fetch in the-record-we-beat/RECORD.md, so the page has not changed since then.

Section "Bounds on A(n,12,w)" has columns w = 7..14. In row n = 29, the w = 13 cell reads:

```
<td><a href="cwc/d12/a29.12.13.153">153</a><sup>E</sup>-441</td>
```

The table only prints w up to 14 in this row, so the mirror cell A(29,12,16) does not appear. By complement symmetry it is the same cell. The page says "For n > 28 unmarked upper bounds are from the Johnson bound." I traced the 441: row 28, column 12 prints an upper bound of 198 (label KKT), and floor(29·198/13) = 441. My own plain Johnson recursion, which uses no table entries, gives the weaker bound 827.

Result: 153 < 154 <= 441. The size check holds.

## 3. Rebuild

**Where and with what.** I copied the package to a Linux x86-64 machine. The first tar copy failed partway because the package's read-only directory modes were carried over. I deleted that partial copy, which I had created myself in the named remote folder, and re-extracted with writable permissions. Then I ran `nohup nice -n 5 sh how-we-built-it/rebuild.sh > rebuild.out 2>&1 &` from the package folder.

- Compiler: c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
- Architecture: x86_64 (`uname -m`)
- Flags: rebuild.sh compiles with `-O2 -mpopcnt -std=c++17`. The original run used -O3 -march=native.

**Output.** The full rebuild.out, copied into my scratch folder:

```
seed sha256 696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937
start words: 153
step 1: size 154, random seed 3002: RESULT FOUND pen 0 steps 401082356 restarts 0 cpu 1390.3
search output equals the object (without its first line), byte for byte
PASS
```

The replay ends in PASS. The step count, 401082356, is exactly the one recorded in how-we-built-it/chain.tsv and logs/original-runs.tsv. It took 1390.3 CPU s here, against 1578.1 s in the original.

**What the replay depends on.** I read how-we-built-it/rebuild.sh, chain.tsv, seed_to_rows.py and cwbst.cpp.

- **Start code.** rebuild.sh downloads the start code and stops unless its sha256 is 696781ad.... It calls seed_to_rows.py with only `CODE_FILE 29`, so no lengthening or shortening is applied. The start code is used as published, in file order.
- **Inputs to cwbst.** The program gets only n, w, d, size, seed 3002, a CPU cap and the tabu settings 1 5 1000000000 from chain.tsv.
- **Determinism.** All randomness comes from std::mt19937 seeded with the recorded seed. There are 153 seed words and a target of 154, so one word is added. C(29,13) is above the 5e7 limit, so that word comes from a fixed-size random sample (2e6 words) drawn from a second mt19937 seeded from the first. The unordered_set is used only to test membership, never iterated. CPU time only decides when to stop, not which moves are made. The identical step count across a different compiler, different flags and a different CPU confirms the run is deterministic.
- **The comparison is honest.** It is `grep -v '^#' object/A-29-12-13-154words.txt | cmp -s - "$prev"`, where `$prev` is the file the program wrote. That is a byte-for-byte comparison of the object minus its one comment line against fresh search output. It runs only if the step ended FOUND with the recorded step count. Nothing in the object is fed to the search.

## 4. Start code and its relation to the object

I fetched https://aeb.win.tue.nl/codes/cwc/d12/a29.12.13.153 once with curl at 2026-11-28T18:20:47Z.

- HTTP status: 200
- Last-Modified: Sun, 02 Aug 2026 11:05:45 GMT
- Content-Length: 4590
- sha256: 696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937. This equals SEED_SHA in how-we-built-it/rebuild.sh.

The replay script fetches the same URL by itself on the remote machine, as part of the run the brief asked me to start.

README.md states no derivation beyond using the code itself, so I used it as is. My own script (overlap.py) found:

- The start code has 153 words, all of length 29, all of weight 13, all distinct, with minimum distance 12.
- 130 of the object's 154 words are also in the start code. README.md says 130.

Side observation: only 3 of the shared words sit at the same line index. The program never reorders words, so over the 4·10^8 moves the words must have drifted into one another's positions. This changes nothing about validity, and the byte-for-byte replay confirms that this order is exactly what the program writes.

## Problems found

None in the object or the rebuild. Two procedural notes:

- My first tar copy to the remote failed on read-only modes and was redone, as described in section 3.
- Comparing with arXiv:2608.13906, arXiv:2607.19550 and newer papers is part of the criterion but is not in this role's task list. I did not check it here; it belongs to the other panel roles.

## Reasoning

The object is exactly what README.md says. My own exhaustive check confirms 154 distinct weight-13 words of length 29 with minimum distance 12, and the hash and distance histogram match. The live table cell, unchanged since the claimant's fetch, prints 153-441, so 153 < 154 <= 441. The object was rebuilt byte for byte on a different machine, compiler setting and CPU, using only the hash-checked published start code (no lengthening or shortening), the recorded seed and settings. The recorded step count was hit exactly, and the comparison is an honest cmp against the object file without its first line. The overlap with the start code, 130 words, matches the claim.

pass: true
