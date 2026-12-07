# Commands

Machine: Apple M4 Pro laptop, Apple clang 21.0.0, Python 3.12. Words are handled as 32-bit integers, bit i =
coordinate i; two weight-11 words conflict (distance < 6) when they share more than t = 11 - 3 = 8 ones.

Build:

    cc -O3 -march=native -o cwc cwc.c -lpthread
    cc -O3 -march=native -o mis2 mis2.c

- `cwc n d w code.txt 0 out.txt` enumerates every weight-w word of length n (Gosper's hack, threads) and writes
  those at distance >= d from every word of code.txt (the words that can be added).
- `mis2 words.txt n_init iters seed out.txt t seconds` is an iterated local search for a maximum independent set
  ((1,2)-swaps, plateau moves, random forced insertions) on the conflict graph of words.txt, started from its
  first n_init words.
- `rr.py n d w code.txt out.txt seed trials work_dir region_frac seconds` is ruin and recreate: pick a random
  coordinate pattern, remove the code words that match it (about region_frac of the code), list every word
  compatible with the rest with `cwc`, re-solve that region with `mis2` for `seconds`, and keep the result when
  it is not smaller.

## Step 1: the hosted 12504 code is not maximal

    cwc 26 6 11 start.txt 0 free.txt     # start.txt: the 12504 words of a26.6.11.12504H, one hex word per line

lists exactly one addable word, 001F003F (coordinates 0-5 and 16-20). Adding it gives 12505 words.

## Step 2: first hour (12505 -> 12514)

Four chains with seeds 1-4, each `rr.py 26 6 11 start12505.txt best.txt <seed> 100000 work<seed> 0.1 10`,
stopped after one hour. Final sizes 12509, 12514, 12506, 12511. The 12514 code is chain 2 (seed 2, 92 rounds):
`logs/hour1-chain2-seed2.log`.

## Step 3: second hour (12514 -> 12544)

Four chains from the 12514 code, stopped after one hour:

| chain | seed | region_frac | seconds | rounds | final size |
|---|---|---|---|---|---|
| 1 | 11 | 0.10 | 10 | 328 | 12530 |
| 2 | 12 | 0.10 | 20 | 172 | 12521 |
| 3 | 13 | 0.15 | 15 | 226 | **12544** |
| 4 | 14 | 0.07 | 10 | 328 | 12530 |

The object is the best code of chain 3: `logs/hour2-chain3-seed13.log` (one line per round: region size,
number of candidate words, solution size of the region, code size; `IMPROVED a -> b` when the code grows).

## Reproducibility

The chains are seeded, but `mis2` stops on wall-clock time, so a replay takes a different path and will not
reproduce the object byte for byte. The claim rests on the object and the checker only.
