# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T06:09:33Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, Python 3 standard library, run with `-I`) from the definition: each non-`#` line parsed as a Python int from its 0/1 string, length 26, alphabet {0,1}, popcount exactly 11, distinctness via a set, and `popcount(x ^ y)` for every one of the M(M-1)/2 pairs (no sampling). Only after that did I read verify-it-yourself/check_cw.py.

Output on object/A-26-6-11-12504words.txt:

```
sha256 750b899ef2132a708d94adc220dc16cbeebb6fa9733f60a23a198548dee7954d
header lines 1 first line starts with #: True
trailing newline: True empty lines inside: 0
words 12504 bad length/alphabet/weight 0
distinct 12504
pairs 78168756 expected 78168756
histogram 6:962058 8:4449577 10:14241798 12:23608911 14:21181771 16:10694136 18:2687859 20:329732 22:12914
min distance 6
OK
```

sha256, word count (12504), minimum distance (6), pair count (78168756) and the full distance histogram all match README.md and RUN_IT_YOURSELF.md exactly.

## 2. Table cell

One plain curl request, fetched 2026-12-01T05:09:56Z (`date -u` just before): HTTP 200, Date `Tue, 01 Dec 2026 05:09:57 GMT`, Last-Modified `Mon, 30 Nov 2026 16:59:23 GMT`, Content-Length 130741, ETag `"1feb5-6618154ef9d4e"`, body sha256 `eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef` (identical to the hash recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch). Headers and body are saved in my scratch folder.

Section "Bounds on A(n,6,w)", row n = 26 (columns w = 4..13: 52, 260, 910, 2600, 3603, 5997, 9025, 12335, 15128, 16254), column w = 11:

```
<td><a href="cwc/d6/a26.6.11.12335H">12335</a><sup>Mea</sup>-42017<sup>Mo</sup></td>
```

Lower bound 12335, upper bound 42017. The mirror cell A(26,6,15) is not printed (the table lists w up to n/2), so the w = 11 cell is the only value. 12335 < 12504 <= 42017 holds (margin 169). The arXiv comparisons (Echols, Lysenstoen) are outside the REPRODUCE role and were not checked by me.

## 3. Rebuild

Read how-we-built-it/rebuild.sh, cwbst.cpp, seed_to_rows.py, chain.tsv, COMMANDS.md and the slot wrapper before starting.

- Inputs of the replay: the downloaded start file (sha256 checked against the constant in rebuild.sh, abort on mismatch), seed_to_rows.py `25 lengthen 0` (reads the `$BASE=16` hex lines as 25-digit words padded on the left and appends one `0` to every word; no other transformation), and per step the size, random seed and tabu settings from chain.tsv. cwbst.cpp reads only its command-line arguments and the seed file; its randomness is `std::mt19937` seeded from the argument (the padding sample uses a generator seeded from that stream); time is only used for the CPU limit (3600 s in the replay, far above any step) and in the printed cpu figure. No other file, clock-derived seed or network input. Each step's output is the next step's start file.
- chain.tsv: 279 steps, sizes 12226..12504 consecutive, tabu settings follow the stated seed parity rule (0 mismatches), and size/seed/step count agree with logs/original-runs.tsv on all 279 rows (0 mismatches); the original-runs CPU column sums to 4773.4 s as README.md states.
- Comparison: rebuild.sh requires each step to print `RESULT FOUND pen 0 steps N ` with the recorded N, then runs `grep -v '^#' object/A-26-6-11-12504words.txt | cmp -s - "$prev"`, which is a byte-for-byte comparison of the final search output with the object minus its one `#` header line. That is honest.

Replay environment: a Linux x86-64 machine, GCC 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1) as `c++ -O2 -mpopcnt -std=c++17`, Python 3.12.3, run through the slot wrapper at nice 10. Output (rebuild.out in my scratch folder, 285 lines, sha256 3da25e38123a1891b8318dfa17a718846e9c3cdffc9232cfe050cd983a2c4df1), first and last lines:

```
waiting for a free slot
slot 2 acquired
seed sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37
start words: 8733
step 1: size 12226, random seed 5003: RESULT FOUND pen 0 steps 1561233 restarts 0 cpu 291.5
...
step 274: size 12499, random seed 5015: RESULT FOUND pen 0 steps 3056301 restarts 3 cpu 533.9
...
step 279: size 12504, random seed 5013: RESULT FOUND pen 0 steps 3000933 restarts 3 cpu 523.4
search output equals the object (without its first line), byte for byte
PASS
```

All 279 step lines end in `RESULT FOUND pen 0`; the step lines with the cpu figure removed are identical to how-we-built-it/logs/rebuild-run.log. Summed CPU of the replay: 3249.8 s. The rebuild ends in PASS.

## 4. Start code

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H at 2026-12-01T05:10:10Z: HTTP 200, Date `Tue, 01 Dec 2026 05:10:10 GMT`, Last-Modified `Tue, 10 Nov 2026 12:58:39 GMT`, Content-Length 69873, sha256 `4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37`, equal to SEED_SHA in how-we-built-it/rebuild.sh.

My own derivation (overlap.py in my scratch folder): parse the hex lines as 25-bit ints, check them, append a 0 digit (int shifted left by one), count object words in that set:

```
start words 8733 distinct 8733
all < 2^25 True weights Counter({11: 8733})
start code min distance 6
object words 12504 also in lengthened start code 8608 new 3896
```

8608 shared words, as README.md states.

## Problems found

None in the claim. Process note on my own work: my first copy to the remote machine failed on the package's read-only directories, and because of that the wrapper was started once from the remote home directory, where it wrote a stray rebuild.out, took a slot and exited at once (no rebuild.sh there); I deleted that file and restarted correctly inside the named folder. I also briefly wrote one temporary file outside my scratch folder on this machine and deleted it. Neither touched the package or affects any result above.

## Reasoning

The object is exactly what README.md describes (hash, size, weight, distinctness, minimum distance 6 over all pairs, identical histogram). It beats the table's current lower bound 12335 for A(26,6,11) and stays under the upper bound 42017. The replay depends only on the published start code (hash-pinned), the stated lengthening, and the recorded seeds and settings, and on an independent compiler and machine it reproduced the object byte for byte, ending in PASS. The start-code overlap of 8608 words matches.

pass: true
