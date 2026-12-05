# REPRODUCE verdict: constant-weight-codes, cell A(27,12,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:28:45Z

## 1. Own check of the object (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `/opt/homebrew/bin/python3 -I`). It reads object/A-27-12-11-58words.txt, skips the one `#` line, checks every line for length 27, alphabet {0,1}, weight 11 (as a Python int popcount), distinctness, and the Hamming distance of every pair (no sampling). Output:

```
sha256 47d9f67ca76dfe2551869533a17907e0d26864c9efb425b41e10b26af59871b6
header lines 1 first line is header True
words 58 distinct 58
pairs 1653 expected 1653
histogram {12: 1177, 16: 436, 20: 40}
min distance 12
PASS
```

This matches README.md and RUN_IT_YOURSELF.md: sha256 47d9f67c..., 58 words, 1653 pairs, distribution 12:1177 16:436 20:40, minimum distance 12. Only after this did I read and run verify-it-yourself/ (from my copy of the package): `sh verify-it-yourself/run_checks.sh` exited 0 with the same numbers, all three planted bugs rejected, last line PASS.

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder), started at 2026-12-03T23:26:48Z:

- HTTP status 200
- Date: Thu, 03 Dec 2026 23:26:48 GMT
- Last-Modified: Thu, 03 Dec 2026 01:01:20 GMT
- Content-Length: 131004 (131004 bytes downloaded)
- ETag: "1ffbc-661b04c34d3ef"
- sha256 of the body: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7

This is the same page (same Last-Modified, ETag, length and sha256) that the-record-we-beat/RECORD.md records. In the page source, section `<h1><a name="d12">Bounds on A(n,12,w)</a></h1>`, the header columns are w = 7..16 and row n = 27 reads, from w = 7: `6`, `15`, `39`, `39-58`, then for w = 11:

```
<td><a href="cwc/d12/i27.11">54</a><sup>c</sup>-90</td>
```

Lower bound 54, upper bound 90. The row for n = 27 stops at w = 13, so the mirror cell A(27,12,16) is not printed separately; it is the same cell by complement. Check: 54 < 58 <= 90 holds. As a sanity check, the upper bound 90 equals the Johnson-type bound floor(27/11 * 37) = 90 using the printed upper bound 37 for A(26,12,10). (d = 12, so the d = 4 Johnson-bound rule does not apply.) Comparison with the arXiv papers is outside this role.

## 3. Rebuild

I copied the whole package into my scratch folder (afterwards `diff -r` against the original package: identical) and from the copy ran once `nice -n 15 sh how-we-built-it/rebuild.sh`. Compiler: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; architecture arm64 (so no -mpopcnt; the original runs were on Linux x86-64 with -O3 -march=native). Output, exit 0:

```
seed sha256 e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92
start-order.txt holds exactly the words of the derived start code
start words: 41
step 1: size 55, random seed 5003: RESULT FOUND pen 0 steps 11821157 restarts 10 cpu 14.0
step 2: size 56, random seed 1001: RESULT FOUND pen 0 steps 10268 restarts 0 cpu 0.2
step 3: size 57, random seed 1001: RESULT FOUND pen 0 steps 62016 restarts 0 cpu 0.2
step 4: size 58, random seed 1007: RESULT FOUND pen 0 steps 9544024 restarts 8 cpu 12.2
search output equals the object (without its first line), byte for byte
PASS
```

Wall time 32.27 s, user 26.89 s. Step counts and restart counts equal the recorded ones in how-we-built-it/chain.tsv and logs/original-runs.tsv; on a different compiler and architecture the same trajectory came out, as expected for a program whose only randomness is std::mt19937 (fully specified by the C++ standard) and whose CPU limit (3600 s) only decides when to stop.

What I read in how-we-built-it/:

- rebuild.sh: downloads only https://aeb.win.tue.nl/codes/cwc/d12/i26.11, requires its sha256, runs `seed_to_rows.py ... 26 lengthen 0`, checks that `LC_ALL=C sort start-order.txt` equals the derived words, then replays chain.tsv with the recorded size, seed, tabu min/max and restart settings, requires each step to end `RESULT FOUND pen 0 steps` with the recorded count, chains each output to the next step, and compares the final output with `grep -v '^#' object/A-27-12-11-58words.txt` using `cmp`. That is an honest byte-for-byte comparison of the object without its first line against the search output; the object file is not read anywhere else.
- cwbst.cpp: standard library only, no embedded words. It reads the start file, pads to the target size with least-penalty words drawn from an exhaustive enumeration of all C(27,11) words (Gosper order) using the seeded generator, and runs the bit-swap tabu search; restarts re-read the same start file. The only inputs are the command-line arguments and the start file.
- seed_to_rows.py: expands the `$EXEC orbit` file (generators in cycle notation, position 0 = rightmost digit) and applies `lengthen 0` (append a 0 to every word). No other transformation.
- chain.tsv: four steps; settings 5 15 1000000 for all, seeds 5003, 1001, 1001, 1007.
- start-order.txt exists, so the replay depends on that order; the order is not derivable from the hosted file, but its set is checked by rebuild.sh and by me (below).

So the replay depends only on the published start code (lengthened by a 0 column), the recorded seeds and settings, and the recorded order of the 41 start words.

Own expansion of start-order.txt: my own script (myexpand.py in my scratch folder) parses the generators and orbit representatives of the hosted file and computes the orbit closure under both possible position conventions. With position 0 = rightmost digit: 41 words, all weight 11, minimum distance 12, and after appending 0 to each word the set equals start-order.txt exactly (start-order.txt: 41 lines, 41 distinct). With position 0 = leftmost digit the closure has 80 words with minimum distance 2, i.e. not a code for this cell, so the convention seed_to_rows.py uses is the one that makes the hosted file a valid A(26,12,11) code.

## 4. Start code

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d12/i26.11 (my own fetch, besides the one rebuild.sh makes): HTTP status 200, Date Thu, 03 Dec 2026 23:27:53 GMT, Last-Modified Mon, 12 Apr 2010 20:11:17 GMT, Content-Length 392, sha256 e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92, equal to SEED_SHA in how-we-built-it/rebuild.sh and to RECORD.md. Applying the stated derivation (orbit expansion, append a 0) with my own code: 20 of the 58 object words are in the derived start code, matching README.md ("shares 20 of its 58 words with the start code").

## Problems found

None.

## Reasoning

The object is exactly what README.md says (hash, size, weight, length, distinctness, minimum distance 12, distance histogram), its size 58 lies strictly above the table's lower bound 54 and at or below the upper bound 90 in the page fetched now (unchanged since the claimant's fetch), and the object was rebuilt byte for byte on a different architecture and compiler from the published start code, the recorded seeds and settings and a start order whose set I verified independently. Every check in this role holds.

Note added 2026-12-05, after review: how-we-built-it/start-order.txt (a copy of the 41 start words in the order the search read them) was removed from the package. how-we-built-it/start-positions.txt now records only that order, as line numbers in the derived start code, and rebuild.sh builds the start file from the downloaded, sha256-checked code in that order. The positions rebuild a file byte-identical to the removed start-order.txt, and the changed rebuild.sh was re-run on 2026-12-05 (Linux x86-64, g++ 14.2): all four steps ended with the recorded step counts and the output equals the object byte for byte (how-we-built-it/logs/rebuild-run.log). The checks quoted above refer to the package before this change.

pass: true
