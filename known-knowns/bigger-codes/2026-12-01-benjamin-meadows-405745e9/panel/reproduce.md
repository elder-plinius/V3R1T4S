# REPRODUCE verdict: constant-weight-codes, cell A(21,6,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T06:15:49Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before reading verify-it-yourself/. It reads object/A-21-6-7-571words.txt, skips the single `#` description line, parses each word as a Python int, and checks length 21, alphabet {0,1}, weight 7, distinctness, and the distance of every pair (no sampling). Output:

```
sha256 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c
header lines 1 first line starts with #: True
words 571 distinct 571
pairs 162735 expected 162735
histogram 6:27734 8:36766 10:69192 12:23654 14:5389
min distance 6
OK
```

The sha256, word count (571), pair count, minimum distance (6) and histogram match README.md and RUN_IT_YOURSELF.md exactly. After this I read verify-it-yourself/check_cw.py and run_checks.sh. They check the same properties and I found no problem in them.

## 2. Table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, with headers and body saved in my scratch folder:

- HTTP status 200, fetched 2026-12-01T05:10:09Z
- Date: Tue, 01 Dec 2026 05:10:08 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (the same as recorded in the-record-we-beat/RECORD.md)

In the section "Bounds on A(n,6,w)" (columns w = 4..14), row 21 has 7 cells (w = 4..10). Its fourth cell (w = 7) reads:

```
<td><a href="cwc/d6/i21.7">570</a><sup>sb</sup>-828</td>
```

The lower bound is 570 and the upper bound is 828. The table lists only w <= n/2, so the mirror cell A(21,6,14) is not printed. By complement symmetry it is the same cell. The check 570 < 571 <= 828 holds, a margin of 1. For d = 6 the table prints an upper bound, so the Johnson bound was not needed.

Side note: the page's source list says under label Mi: "Email 2026-11-19 with five more codes with d=6, n=21,22." The A(21,6,7) cell still shows 570 (label sb) at my fetch, so the comparison is unaffected. Checking the arXiv papers named in the criterion is not part of the REPRODUCE role.

## 3. Rebuild

I read how-we-built-it/rebuild.sh, cwbst.cpp, seed_to_rows.py, chain.tsv and the replay-slot wrapper before running anything. I copied the package to a Linux x86-64 machine and started the rebuild through the slot wrapper, which runs how-we-built-it/rebuild.sh at nice 10. The compiler was c++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0. rebuild.sh compiled with `-O2 -mpopcnt -std=c++17`. The rebuild's full output, rebuild.out, is in my scratch folder:

```
waiting for a free slot
slot 2 acquired
seed sha256 eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a
start words: 570
step 1: size 571, random seed 5031: RESULT FOUND pen 0 steps 91398468 restarts 91 cpu 651.2
search output equals the object (without its first line), byte for byte
PASS
```

The output ends in PASS. The step count 91398468 equals chain.tsv and logs/original-runs.tsv.

What the replay depends on:
- The start file is downloaded, checked against a fixed sha256, and converted by seed_to_rows.py with `22 shorten 2 0`. That keeps the words with 0 at position 2 and deletes that position, as README.md states.
- cwbst.cpp reads only its command-line arguments and that start file. It has no embedded words and reads no other files. On each restart it re-reads the same start file.
- All random choices come from std::mt19937 seeded with the recorded seed 5031. This includes the choice of the one padding word, taken from the least-penalty list built by enumerating all C(21,7) words in Gosper order. std::mt19937's output is fixed by the C++ standard. The remaining settings (5 15 1000000) come from chain.tsv.
- The CPU limit (3600 s) only decides whether the run stops early, and it was not reached.

The replay therefore depends only on the published start code, the stated shortening, the recorded seed and the recorded settings.

How the comparison is made: `grep -v '^#' object/A-21-6-7-571words.txt | cmp -s - "$prev"`, where `$prev` is the search output. The object has exactly one `#` line, its first line, so this is a byte-for-byte comparison of the object without its first line. The comparison runs only if the step ended with the recorded step count. With a missing or empty chain, `$prev` would still be the 570-word start file and the comparison would fail. The comparison is honest.

## 4. Start code and derivation

One plain curl request to https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759:

- HTTP status 200
- Date: Tue, 01 Dec 2026 05:10:26 GMT
- Last-Modified: Wed, 24 Feb 2010 20:54:26 GMT
- Content-Length: 17457
- sha256: eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a, the same as SEED_SHA in how-we-built-it/rebuild.sh

My own script (myshorten.py in my scratch folder) applied the derivation stated in README.md: shorten at position 2, 0-based from the left, keeping the words with a 0 there. Output:

```
source words 759 lengths [22]
shortened words 570 distinct 570
shortened: weights [7] min distance 6
object words 571 shared with shortened start code 395 new 176
```

The derived start code has 570 words, matching "start words: 570". The object shares 395 words with it, as README.md states.

## Problems found

None. A copy-step problem on my side (macOS tar extended attributes and read-only folders) made the first transfer and first wrapper start fail. I removed my own remote folder, copied the package again and reran. The PASS above comes from the clean copy, and its file sha256 values match the package.

## Reasoning

The object is exactly what README.md says: 571 distinct weight-7 words of length 21 with minimum distance 6, the stated sha256 and the stated distance histogram. It lies strictly above the table's lower bound 570 and below the upper bound 828 at my fetch. The published start code, the stated shortening, the seed and the settings rebuild it byte for byte on an independent machine and compiler. Every check in the REPRODUCE role holds.

pass: true
