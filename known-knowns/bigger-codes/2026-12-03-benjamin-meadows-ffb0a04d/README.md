# constant-weight-codes: A(27,8,12) >= 3400

## What

The file object/A-27-8-12-3400words.txt (sha256 ffb0a04d...) is a list of 3400 distinct binary words of length 27, each of weight 12, with minimum Hamming distance 8 (so also A(27,8,15) at least 3400 by complement), which exceeds the lower bound 3393 and does not exceed the upper bound 10460 of the A(27,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z. At the reading of 2026-12-08T15:55:55Z the table's lower bound for the cell is 3396 (label Sta: Drake Stapleton), which 3400 also exceeds. At the reading of 2026-12-09T04:01:42Z it is 3399 (label Fra: Thibaud Francony), which 3400 exceeds by 1.

In numbers: 3400 binary words of length 27 and weight 12 with minimum Hamming distance 8, against the table's lower bound 3393 at the 2026-12-03 reading (upper bound 10460: label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467), a margin of 7 words then; against the lower bound 3396 (label Sta) at the 2026-12-08 reading, a margin of 4 words; against the lower bound 3399 (label Fra) at the 2026-12-09 reading, a margin of 1 word. This package contains one object only: object/A-27-8-12-3400words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 13 chained runs of a seeded bit-swap tabu search, started from the 3387-word code Brouwer hosts for A(27,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), an earlier code by the same contributor, which the table listed with label Mea before its 3393 of 2026-12-03. The first run starts from the 3387 start words plus 1 added word; each later run starts from the previous run's output plus one such word. The added word is not chosen from all weight-12 words: it is a word of least distance shortfall against the run's start words among a random sample of weight-12 words drawn by the seeded generator (ties broken by the same generator). The sample size is 4×10^9 divided by the number of start words, capped at 2,000,000, so 1,176,816 to 1,180,986 words in these runs. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 3048 of its 3400 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 13 runs (3776 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 5778300 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core; the replay in how-we-built-it/logs/rebuild-run.log took 13143.7 CPU seconds, about 3.5 times the original 3776 s; each step is capped at 3600 CPU seconds, so on a much slower machine a step may stop before it finishes). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(27,8,12) = A(27,8,15) | 3393 | 10460 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 08:33:32 GMT) | A(27,8,12) = A(27,8,15) | 3396 | 10460 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T15:55:55Z |
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(27,8,12) = A(27,8,15) | 3399 | 10460 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-09T04:01:42Z |

At the 2026-12-03 reading the table's lower bound 3393 carried label Mea: Benjamin Meadows, emails 2026-11-26,27,28 and 2026-12-01 (an earlier code by the same contributor). At the 2026-12-08 reading the lower bound is 3396 with label Sta: Drake Stapleton, email 2026-12-02,07, so the margin of this code over the table is 4 words on that date. At the 2026-12-09 reading the lower bound is 3399 with label Fra: Thibaud Francony, email 2026-12-07, so the margin is 1 word. Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 3337 for this cell. Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 10460.
- Only A(27,8,12) (and its complement cell A(27,8,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at any of the three fetches above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Benjamin Meadows: the 3387-word code for A(27,8,12) that the search started from (an earlier code by the same contributor, sent to A. E. Brouwer in November 2026 and still hosted on his site on 2026-12-03; the table then listed the larger code described below instead).
- The table's lower bound for A(27,8,12) before its 3396, the 3393 of 2026-12-03, was an earlier code by the same contributor (label Mea): the output of step 6 of the same chain of runs (how-we-built-it/chain.tsv).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Drake Stapleton: the 3396-word code the table lists for A(27,8,12) at the 2026-12-08 reading (label Sta), compared against.
- Thibaud Francony: the 3399-word code the table lists for A(27,8,12) at the 2026-12-09 reading (label Fra), compared against.
- Benjamin Meadows (search, checking and packaging).
