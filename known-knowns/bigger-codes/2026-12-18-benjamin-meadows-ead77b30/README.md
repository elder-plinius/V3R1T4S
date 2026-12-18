# constant-weight-codes: A(26,8,12) >= 3140

## What

The file object/A-26-8-12-3140words.txt (sha256 ead77b30...) is a list of 3140 distinct binary words of length 26, each of weight 12, with minimum Hamming distance 8 (so also A(26,8,14) at least 3140 by complement), which exceeds the lower bound 3108 and does not exceed the upper bound 6741 of the A(26,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-18T17:33:23Z. It also exceeds every claim on this cell in this repository and every public code for it that was found (the-record-we-beat/RECORD.md).

In numbers: 3140 binary words of length 26 and weight 12 with minimum Hamming distance 8, against the table's lower bound 3108 (label Šim: Filip Šimerda), a margin of 32 words; the upper bound is 6741 (label S: Alexander Schrijver, New code upper bounds from the Terwilliger algebra and semidefinite programming, IEEE Trans. Inform. Theory 51 (2005) 2859-2866). This package contains one object: object/A-26-8-12-3140words.txt (one word per line as 26 characters 0/1, after a one-line `#` description written by the search program). It also contains, as the input of its rebuild, our own 3139-word code how-we-built-it/start-3139words.txt (sha256 3c5917fa...), an unclaimed intermediate code of the same search; it is not claimed separately here.

The construction, in words: a seeded search for large independent sets in the conflict graph of a code and its low-conflict neighbours, in rounds. The search started from the table's 3108-word code by Filip Šimerda (https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H), its only start code for this cell. Rounds whose scan kept candidates in conflict with at most 4 code words went from 3108 to 3134 words (3109, 3112, 3114, 3116, 3118, 3134); rounds whose scan kept candidates in conflict with up to 8 code words then reached 3136 and 3138; a recombination of three 3138-word codes followed by such a round gave 3139; two rounds that recombined all equally large codes found so far stayed at 3139, and the next one, the round this package replays, gave 3140. Each round does two things. First, an exact scan lists every weight-12 word of length 26 outside the current code that is at distance below 8 from at most 8 of its words, with those words. Then an iterated local search for a maximum independent set runs, in 3 lanes, in the graph on the code's words and these candidates, where two words are joined when their distance is below 8; it also inserts batches of pairwise compatible candidates, completed within the region of code words they displace (by an exact maximum independent set when that region holds at most 64 candidates, greedily otherwise). Between rounds, a second local search recombines the equally large codes found so far into one code of the same size with as many candidates in conflict with a single code word as it can find. The last round, the one this package replays, starts from the 3139-word code in how-we-built-it/start-3139words.txt. Its scan keeps 59532 candidate words. In its search, run as 3 lanes with random seeds 9006 to 9008, the lane with seed 9008 first reached 3140 words at its iteration 5137 and ended at iteration 16000 with that code. The object shares 2997 of its 3140 words with the 3139-word start code and 2643 with Filip Šimerda's 3108-word code (0 with that file's coordinates reversed). No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays the last round. It starts from the 3139-word code in how-we-built-it/start-3139words.txt (pinned by sha256). It rebuilds the round's candidate file with the scan (how-we-built-it/plowscan.cpp) and checks that file's sha256 against the original. It runs the search (how-we-built-it/poolmisfhymt10.cpp) with the original command line to its end, checks that the lane with seed 9008 ended at 3140 words after 16000 iterations, and compares that lane's file with the object byte for byte, its first line (the command line, the lane seed and the iteration) included. The log of one such run is how-we-built-it/logs/rebuild-run.log. The rounds before the last one are not replayed by this package. how-we-built-it/logs/lineage.tsv lists the last round's start code and the earlier files it descends from, as far as the search folder still held them (codes and candidate files, each with its sha256, its number of lines and the command line its program wrote into it; COMMANDS.md explains how the table was made and the rows whose files were overwritten). The only file in it that comes from outside the search is the table's code named above. The program that recombines codes between rounds keeps, among lanes with equal scores, the one that finishes first, so its output can depend on thread timing; the earlier rounds are recorded, not claimed to be reproducible.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took real 0.78 s, user 0.72 s, sys 0.04 s on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 4928230 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 3139-word code: `sh how-we-built-it/rebuild.sh` (g++ with C++17 and threads, and Python 3; about 1 GB of memory; the run in how-we-built-it/logs/rebuild-run.log took 2m16.99s user and 0m0.98s system CPU, 138.0 CPU seconds, compiling included, and 94 seconds of wall time). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 18 Dec 2026 15:22:49 GMT) | A(26,8,12) = A(26,8,14) | 3108 | 6741 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-18T17:33:23Z |

The table's lower bound 3108 carries label Šim ("Šim: Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes."); its hosted code https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H shares 2643 words with the object as the two files are written. No pull request names this cell or its mirror cell A(26,8,14): a search of the repository's pull requests and issues for "A(26,8,12)", "A(26,8,14)" and "26,8,12" returned none, and none of the 140 pull requests whose title contains "constant-weight" names either cell. On the main branch (commit f74d96a764569e8c1b6c59984784c593bca07cc4) TROPHY_CASE.md has no row for A(26,8,12) or A(26,8,14). Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 6741.
- Only A(26,8,12) (and its complement cell A(26,8,14)).
- Not a new construction from scratch: the code descends from Filip Šimerda's 3108-word code, the table's code for this cell; 2643 of the object's 3140 words are words of that code.
- Only the last round is replayed here; the rounds before it are documented (how-we-built-it/COMMANDS.md, how-we-built-it/logs/lineage.tsv) but not replayed.
- Maximality of the code (whether a further word can be added) was not checked here.
- The code was not in Brouwer's table at the fetch above.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted code named here).
- Filip Šimerda: the 3108-word code the table lists for A(26,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H, label Šim), the only code from outside the search in the ancestry of this code (every round descends from it); the object shares 2643 of its words with it.
- Diogo V. Andrade, Mauricio G. C. Resende and Renato F. Werneck, "Fast local search for the maximum independent set problem", Journal of Heuristics 18 (2012): the iterated local search scheme ((1,2)-swaps, forced insertion of an old vertex as perturbation) that the search program's local search follows.
- Alexander Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866: the upper bound 6741 (label S).
- Benjamin Meadows (search, checking and packaging).
