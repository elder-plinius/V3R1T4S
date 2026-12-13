# constant-weight-codes: A(27,8,12) >= 3401

## What

The file object/A-27-8-12-3401words.txt (sha256 f487ad89...) is a list of 3401 distinct binary words of length 27, each of weight 12, with minimum Hamming distance 8 (so also A(27,8,15) at least 3401 by complement), which exceeds the lower bound 3399 and does not exceed the upper bound 10460 of the A(27,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-13T17:27:27Z. It also exceeds every claim on this cell in this repository, including the best value known for it: 3400 words in pull request #1347 (merged on 2026-12-13 as known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d; an earlier code of the same contributor, the start of the run that produced this one), and 3387 and 3393 words in pull requests #1262 and #1281 (closed; earlier codes of the same contributor).

In numbers: 3401 binary words of length 27 and weight 12 with minimum Hamming distance 8, against the table's lower bound 3399 (label Fra: Thibaud Francony), a margin of 2 words, and against the 3400 words of the merged pull request #1347, the best value known for this cell, a margin of 1 word; the upper bound is 10460 (label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467). This package contains one object: object/A-27-8-12-3401words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`). It also contains, as the input of its rebuild, our own 3400-word code how-we-built-it/start-3400words.txt, which is byte for byte the object of pull request #1347 (sha256 ffb0a04d...); it is not claimed separately here.

The construction, in words: 14 chained runs of a seeded bit-swap tabu search (how-we-built-it/cwbst.cpp), started from the 3387-word code Brouwer hosts for A(27,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H, an earlier code by the same contributor, which was itself obtained by the same search from the 3374-word code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H of Kerem Dilker, label Di, as pull request #1262 describes). Each run starts from the previous run's output plus one added word and ends when no pair of words is closer than 8; its output is the next run's start. Runs 1 to 13 are the runs of pull request #1347 and end with its 3400-word code. Run 14 (target 3401 words, random seed 5081) starts from that 3400-word code. Its added word is not chosen from all weight-12 words: it is a word of least distance shortfall against the 3400 start words among a random sample of min(2,000,000, 4x10^9 / 3400) = 1,176,470 weight-12 words, drawn by a second generator seeded from the run's own seeded generator (ties among the least-penalty words broken by the run's generator). The run then repeatedly takes a pair of words at distance below 8 and, in one of the two words, moves a 1 from a position where both words have a 1 to a position where both have a 0, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left: 42004113 steps and 999.5 CPU seconds in the original run. These moves change words, so the final code shares 3361 of its 3401 words with the 3400-word start code and 3038 with the hosted 3387-word code; it shares 2611 of its words with Kerem Dilker's 3374-word code. No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays run 14. It starts from the 3400-word code in how-we-built-it/start-3400words.txt (pinned by sha256), runs the search with random seed 5081, checks the recorded step count and reproduces the object byte for byte (without its first line, which the search does not write); the log of one run is how-we-built-it/logs/rebuild-run.log. Runs 1 to 13 are listed with their seeds and step counts in how-we-built-it/chain.tsv and are not replayed by this package. A replay of runs 1 to 13 from the download of the 3387-word code, ending with the words of the 3400-word start file byte for byte (that file without its first line), is part of the merged package of pull request #1347 (how-we-built-it/rebuild.sh and how-we-built-it/logs/rebuild-run.log at https://github.com/elder-plinius/V3R1T4S/tree/3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94/known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 0.95 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 5781700 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 3400-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; one core; the run in how-we-built-it/logs/rebuild-run.log took 2034.5 CPU seconds (about 34 minutes, compiling included), about 2.0 times the original 999.5 s; the run is capped at 7200 CPU seconds, so on a much slower machine it may stop before it finishes). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 13 Dec 2026 14:23:30 GMT) | A(27,8,12) = A(27,8,15) | 3399 | 10460 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-13T17:27:27Z |
| merged claim, pull request #1347 (Benjamin Meadows, opened 2026-12-04, merged 2026-12-13) | A(27,8,12) | 3400 | | https://github.com/elder-plinius/V3R1T4S/pull/1347 | 2026-12-13T17:27:55Z |

The table's lower bound 3399 carries label Fra ("Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."); its hosted code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3399H shares 6 words with the object as the two files are written. Pull requests #1262 (3387 words) and #1281 (3393 words), earlier claims of the same contributor on this cell, are closed. Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 3337 for this cell. Lysenstoen (arXiv:2607.19550) lists no value for it. Zenodo record https://zenodo.org/records/24890726 (M. Drake Stapleton, version 1.0.1) gives A(27,8,12) >= 3396. The repository https://github.com/DenysPiven/constant-weight-codes holds, in codes/d8/, the table's 3399-word code and a copy of the 3400-word code of pull request #1347 (read 2026-12-13). Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claim above. The upper bound is 10460.
- Only A(27,8,12) (and its complement cell A(27,8,15)).
- Not a new construction method: the code is a local-search improvement of the contributor's own 3400-word code of pull request #1347, which itself came from the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), which in turn came from Kerem Dilker's 3374-word code (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H); both are credited below. 2611 of the object's 3401 words are words of the 3374-word code.
- Maximality of the code was not checked.
- The code was not in Brouwer's table at the fetch above.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code of run 1).
- Kerem Dilker: the 3374-word code for A(27,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H; table label "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds."), from which the 3387-word code was built by the same search (pull request #1262); the object shares 2611 of its words with it.
- Benjamin Meadows: the 3387-word code for A(27,8,12) that run 1 started from (built from Kerem Dilker's 3374-word code, sent to A. E. Brouwer in November 2026 and hosted on his site), and the 3400-word code of pull request #1347 (opened 2026-12-04, merged 2026-12-13), the start of run 14.
- Thibaud Francony: the 3399-word code the table lists for A(27,8,12) at the fetch above (label Fra), compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code); compared against for this cell.
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467: the upper bound 10460 (label KT).
- Benjamin Meadows (search, checking and packaging).
