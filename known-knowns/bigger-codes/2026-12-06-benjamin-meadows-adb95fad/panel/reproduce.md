# REPRODUCE verdict: constant-weight-codes, cell A(29,12,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T21:05:24Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder) from the definition before reading verify-it-yourself/. It reads the words as Python ints and checks the length (29), the alphabet (0/1), the weight (12), distinctness, and the distance of every pair with no sampling. Output on object/A-29-12-12-129words.txt:

```
sha256 adb95fad2437ee653c9543063d421589f9c63c6ae6cfd40dcccad688d7108183
header lines 1 first line is header True
words 129 distinct 129
pairs 8256 expected 8256
histogram 12:4373 14:78 16:3260 18:18 20:527
min distance 12
OK
```

The sha256, the word count (129), the minimum distance (12), the pair count (8256) and the distance histogram all match README.md and RUN_IT_YOURSELF.md. Only after this did I read verify-it-yourself/check_cw.py and run_checks.sh. They check the same properties exhaustively; I did not need them for my result.

## 2. The table cell

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl (headers and body are in my scratch folder):

- HTTP status 200
- Date: Sun, 06 Dec 2026 20:59:24 GMT
- Last-Modified: Sun, 06 Dec 2026 17:29:09 GMT
- Content-Length: 131483 (131483 bytes received)
- body sha256 3498f4ebe00a576d43050589e170c5b41da78186c8607ab6d3b09bca16d8722c, the same as in the-record-we-beat/RECORD.md

In section "Bounds on A(n,12,w)" the header columns are w = 7 to 16. Row 29 reads 8 (w=7), 22-26 (w=8), 42-59 (w=9), 70-126 (w=10), 88-197 (w=11), then for w=12:

```
<td><a href="cwc/d12/a29.12.12.124">124</a><sup>Mur</sup>-298<sup>L</sup></td>
```

The lower bound is 124, with label Mur: "Rusty McMurray, email 2026-12-06, shows A(29,12,11) ≥ 88 and A(29,12,12) ≥ 124". The upper bound is 298, with label L: "Delsarte linear programming bound". The mirror cell A(29,12,17) is not printed, because the table only lists w up to 16 (w ≤ n/2). By complement it is the same cell. Since d = 12, the table prints an upper bound, so no Johnson bound was needed. Result: 124 < 129 ≤ 298 holds.

## 3. Rebuild with the slot wrapper

I read the wrapper first. It takes one of two lock directories, runs how-we-built-it/rebuild.sh at nice 10 and releases the lock when it ends. I copied the package to a Linux x86-64 machine and started the wrapper from the package folder. The file sha256s after the copy matched the local ones (object adb95fad…, cwbst.cpp b3dd92ea…, rebuild.sh f65cb5bd…, chain.tsv 04389f29…). The compiler was `c++`, which resolves to g++ (Debian 14.2.0-19) 14.2.0 on x86_64. rebuild.sh compiles with -O2 -mpopcnt -std=c++17. Full output (copied into my scratch folder as rebuild.out):

```
slot 1 taken 2026-12-06T21:00:27Z
seed sha256 d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66
start words: 124
step 1: size 125, random seed 1004: RESULT FOUND pen 0 steps 11123620 restarts 0 cpu 60.5
step 2: size 126, random seed 1005: RESULT FOUND pen 0 steps 8522 restarts 0 cpu 1.6
step 3: size 127, random seed 1007: RESULT FOUND pen 0 steps 1191861 restarts 1 cpu 9.2
step 4: size 128, random seed 1009: RESULT FOUND pen 0 steps 5253515 restarts 5 cpu 32.3
step 5: size 129, random seed 1015: RESULT FOUND pen 0 steps 1899175 restarts 1 cpu 13.5
search output equals the object (without its first line), byte for byte
PASS
```

The run ends in PASS. The CPU times differ from the recorded replay, as expected on different hardware. The step and restart counts are identical.

### Dependence

rebuild.sh downloads exactly one file, the start code, and checks its sha256 before using it. It converts that file with seed_to_rows.py, compiles cwbst.cpp and replays the rows of chain.tsv (size, seed, tabu min/max, restart threshold, recorded step count). Nothing else goes in: cwbst.cpp reads only its argument files and opens no network connection, and rebuild.sh reads the object file only in the final comparison. spanswap.cpp is not used.

### Step counts against the logs

All 5 replayed steps match logs/job.log and logs/original-runs.tsv (rows marked 1 to 5) in seed, step count and restart count: 1004/11123620/0, 1005/8522/0, 1007/1191861/1, 1009/5253515/5, 1015/1899175/1. In the original job each run had a 120-second CPU cap, and the five chain runs finished in 93.9, 2.1, 11.3, 46.9 and 23.4 s. The cap therefore did not end any of them. The program checks the cap only to stop a run early, so the replay's 3600-second cap does not change the result.

### What the source does compared with README.md and COMMANDS.md

- Randomness: one std::mt19937 is seeded with the run seed. The sample of candidate words uses a second mt19937 seeded from one draw of the first, as stated.
- Added word: C(29,12) = 51,895,935 is above the program's 5×10^7 full-enumeration limit, so the program draws k = min(2e6, 4e9/basem) random weight-12 words, which is 2,000,000 for 124 to 128 start words. It keeps those not already in the code that have the least penalty against the start words (up to 2^20 of them), and picks one with the main generator. This matches README.md ("ties broken by the same generator"). The per-run logs from my own run show the tied pool and its penalty: sizes 1, 1, 3, 1, 5 with least penalty 4, 4, 8, 6, 8.
- Moves and penalty: a random conflicted word, a random word it conflicts with, then over both words every move of a 1 at a position where both words have 1 to a position where both have 0. The move with the lowest penalty wins. The penalty is the sum over pairs below 12 of (12 − distance). Tabu moves are skipped unless they beat the best penalty, and ties are broken with the seeded generator. I checked the incremental penalty update (inc/dec over the conflict and boundary masks) by hand, and it is correct. The program also recomputes the penalty from scratch at the end and every 2^20 steps.
- Stopping rule: the run stops when the penalty is 0. After a full recomputation it writes the code. Otherwise it stops at the CPU cap with NOT_FOUND. This matches COMMANDS.md.
- Small wording differences, none of which affects the result. (a) README.md and COMMANDS.md say "a 1 to a 0 position"; the code restricts the move to a position where both words of the pair have 1, moved to one where both have 0. The header of cwbst.cpp states this correctly. (b) On a restart, the program re-reads the start words and draws the added word again from the same tied pool. The documents do not mention this redraw. (c) The tabu settings by seed parity are not recorded in logs/job.log. The restart counts there fit them (even seeds 0 restarts), and the exact replay of the step counts confirms them for the 5 chain runs.

### Honesty of the comparison

rebuild.sh pipes `grep -v '^#' object/A-29-12-12-129words.txt` into `cmp -s` against the final search output. The object has exactly one '#' line, the first line (my checker: "header lines 1 first line is header True"). So the comparison is byte for byte against the object without its first line, and nothing is normalised.

## 4. Start code and my own replay

I fetched https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124 once with curl: HTTP 200, Date Sun, 06 Dec 2026 21:02:31 GMT, Last-Modified Sun, 06 Dec 2026 17:29:09 GMT, Content-Length 1125. Its sha256 is d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66, the same as SEED_SHA in how-we-built-it/rebuild.sh.

My own decoder (mydecode.py) reads the `$BASE=16` header and writes each hex word in binary, padded on the left to 29 digits. Its output has 124 words, all distinct and of weight 12, and is byte-identical to the output of seed_to_rows.py (both sha256 ecc962aa39d8513c092db27dd5c379721428b95bd10f43da06ef939a4933a06a). So the words and their order are the same. My checker on the start code: 124 words, 7626 pairs, minimum distance 12, histogram 12:3965 14:65 16:3117 18:27 20:452.

In my own folder on the same machine, I compiled cwbst.cpp with g++ 14.2.0 -O2 -mpopcnt -std=c++17 on x86_64 and ran the 5 steps by hand with the chain.tsv arguments at nice 10, keeping every intermediate file. Every step ended with the recorded step and restart count, and the final output matched the object body (`cmp` silent, "MATCH object"). My checker passes every intermediate code (sizes 125 to 129, minimum distance 12 in each).

Words of the object that also appear in each code:

| code | words | also in the object |
|---|---|---|
| start code | 124 | 69 |
| after step 1 | 125 | 97 |
| after step 2 | 126 | 98 |
| after step 3 | 127 | 98 |
| after step 4 | 128 | 106 |
| after step 5 | 129 | 129 |

The 69 matches README.md ("shares 69 of its 129 words with the start code"; "69 of its 124 words are in the 129-word code"). COMMANDS.md gives no counts for the intermediate codes.

## Problems found

None that affect the claim. The three small wording differences in the method description, (a) to (c) in section 3, are noted above.

## Reasoning

The object is exactly what README.md says it is: 129 distinct weight-12 words of length 29 with minimum distance 12, and the sha256, histogram and pair count all match. The live table cell is 124-298, so 124 < 129 ≤ 298. The object rebuilds byte for byte from the published start code alone, using the recorded seeds and settings, both through the required wrapper and in my own hand-run replay. Every step count matches the original job log. The search program behaves as described, except for minor wording differences that do not change the result. Checking the arXiv papers named in the criterion is outside this role.

2026-12-06: Wording differences (a) and (b) above refer to the reviewed version of README.md and how-we-built-it/COMMANDS.md; both files were corrected before filing (the move takes a 1 from a position where both words of the pair have a 1 to one where both have a 0; on a restart the added word is picked again from the same draws). The object and the replay files are unchanged.

pass: true
