# constant-weight-codes: A(19,4,7) >= 3327

## What

The file object/A-19-4-7-3327words.txt (sha256 85dfb651...) is a list of 3327 distinct binary words of length 19, each of weight 7, with minimum Hamming distance 4 (so also A(19,4,12) at least 3327 by complement), which exceeds the lower bound 3317 of the A(19,4,7) cell as recorded in RECORD.md from the table fetched at 2026-12-27T18:28:40Z (the table shows no upper bound for the cell; the recursive Johnson bound is 3876), and no claim on this cell or its complement cell was found in this repository (the-record-we-beat/RECORD.md).

In numbers: 3327 words against the table's lower bound 3317 (label Ata, Yair Nik Atala Ríos, listed on the table on 2026-12-27), a margin of 10 words. The object file is one word per line as 19 characters 0/1 (character i = coordinate i), after a one-line `#` header written by the search program; full sha256 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d. The package contains no copy of anyone else's code: the rebuild downloads the start code from the table's site. (rr.cpp is this contributor's own program.)

How it was made: ruin and recreate (how-we-built-it/rr.cpp, our own program, the same file as in pull request #1568 of this repository, https://github.com/elder-plinius/V3R1T4S/pull/1568), started from the 3312-word code of Rafael Portugal Porto (label Por) that the table listed for this cell earlier on 2026-12-27, https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H, each hexadecimal number of that file written as its 19-digit binary expansion. A fill test found no free word (Porto's start code is maximal). One run with random seed 202 (`--iters 30000 --fmin 0.20 --fmax 0.40 --work 1e8 --no-fill`, stopped after 600 seconds by an outside `timeout` command): each round removes 20% to 40% of the code, either the words matching a random 0/1 pattern on a few random coordinates or the words sharing the most ones with a random code word, lists every weight-7 word compatible with the rest of the code and closer than 4 to a removed word, re-solves that region as a maximum independent set problem by an iterated local search, and keeps the result when it is not smaller. The code reached 3327 words in round 23 and the program wrote the object then; nothing larger came before the stop, so the stop did not change the file. A 90-minute continuation from the object (seed 301) found nothing larger. Exact commands and logs: how-we-built-it/COMMANDS.md.

Lineage: the only code from outside the search in the ancestry of the object is Porto's 3312-word code; the object shares 3042 of its words with it. The object shares 3038 words with the 3317-word code of Yair Nik Atala Ríos (https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3317H), which is not in its ancestry: the replay below starts from Porto's code alone and gives the object byte for byte. (The run wrote the object file at 2026-12-27T13:57:08Z by the run machine's file time; the table first listed the 3317 code in its version of 17:55:02 GMT that day.)

Replay: rr has no clock, no threads and no time limit, so a run is a function of the input file, the arguments and the seed. On 2026-12-27, in a fresh folder on the machine of the original run, the original command was repeated with a freshly compiled binary (same sha256 as the binary of the original run) and a start file made from a fresh download of Porto's code: it reached 3327 in round 23 and wrote a file identical to the object byte for byte (how-we-built-it/logs/replay-of-original-command.log). how-we-built-it/rebuild.sh does the same in 23 rounds and passed on that machine (how-we-built-it/logs/rebuild-run.log). No other machine has rebuilt the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; about 1 second on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 5532801 pairs, and compares the size with the table's lower bound 3317 and the Johnson bound 3876; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from Porto's hosted code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler, curl and Python 3; one core; the rebuild in how-we-built-it/logs/rebuild-run.log used 15.2 s of user CPU time and 1.3 s of system time, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 27 Dec 2026 17:55:02 GMT) | A(19,4,7) = A(19,4,12) | 3317 (Ata) | none shown (Johnson bound 3876) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-27T18:28:40Z |
| Brouwer's table (Last-Modified Sat, 26 Dec 2026 23:50:51 GMT) | A(19,4,7) | 3312 (Por) | none shown | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-27T13:22:22Z |
| shortenings of the table's A(20,4,8) code (8280 words, label Por) | A(19,4,7) | 3312 at each coordinate | | https://aeb.win.tue.nl/codes/cwc/d4/a20.4.8.8280H | 2026-12-27 |
| Echols, arXiv:2608.13906, Table 1 | no d = 4 row | | | https://arxiv.org/abs/2608.13906 | 2026-12-27 |
| Lysenstøen, arXiv:2607.19550 | no value for this cell | | | https://arxiv.org/abs/2607.19550 | 2026-12-27 |

No pull request or issue of this repository names A(19,4,7) or A(19,4,12) (searched through the GitHub API at 2026-12-27T18:28:54Z), and TROPHY_CASE.md and the INDEX.csv files on the main branch have no entry for either cell. Newer arXiv papers on constant-weight codes found by an arXiv API search on 2026-12-27 (arXiv:2610.24025, https://arxiv.org/abs/2610.24025; arXiv:2611.24958, https://arxiv.org/abs/2611.24958; arXiv:2612.10234, https://arxiv.org/abs/2612.10234) give no value for this cell. Details: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: the table shows no upper bound for the cell, and the recursive Johnson bound gives only A(19,4,7) <= 3876.
- Only A(19,4,7) (and its complement cell A(19,4,12)).
- Not a new method: ruin and recreate with a maximum-independent-set re-solve, as in pull request #1364 (https://github.com/elder-plinius/V3R1T4S/pull/1364) and earlier claims of this repository.
- Not a construction from scratch: the object descends from Porto's code (3042 shared words).
- Maximality of the object (whether a further word can be added) was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Rafael Portugal Porto (label Por on the table, "emails 2026-12 with 2+12+5+27+10+4+12+21 codes"): the 3312-word start code, https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H, the only code from outside the search in the ancestry of the object. The hosted file carries no licence statement, so it is not copied into this package; the rebuild downloads it.
- Yair Nik Atala Ríos (label Ata on the table, "email 2026-12-27 with 12 new codes"): the current table value 3317 for this cell, https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3317H, compared against and not used.
- Denys Piven, pull request #1364 of this repository (https://github.com/elder-plinius/V3R1T4S/pull/1364): ruin and recreate for constant-weight codes (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The program here follows that method in its own implementation.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171, https://doi.org/10.1006/jcph.1999.6413: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012) 525-547, https://doi.org/10.1007/s10732-012-9196-4: the swap moves and perturbation of the independent-set search (the code here is a separate implementation).
- W. Echols, New lower bounds for constant-weight codes via seeded bit-swap tabu search, arXiv:2608.13906, https://arxiv.org/abs/2608.13906 (compared against: Table 1 has no d = 4 row).
- C. Lysenstøen, New lower bounds for binary constant-weight codes: A(23,6,10) >= 2979 and A(24,6,10) >= 4214, arXiv:2607.19550, https://arxiv.org/abs/2607.19550 (compared against: no value for this cell).
- Benjamin Meadows (program, search, checking and packaging).
