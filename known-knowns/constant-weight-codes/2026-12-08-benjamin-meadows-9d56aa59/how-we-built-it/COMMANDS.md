# Commands

## The start code

`w8starts.py ag29 75 1 start.txt` builds an 89-word code of length 75, weight 8 and minimum distance 14 from the affine plane AG(2,9) (81 points, 90 lines of 9 points; GF(9) is built in the script as GF(3)[t]/(t^2+1)). It is the construction the table page gives for A(72,14,8) >= 89 ("deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it"), with three zero coordinates appended: the 9 points of the line L = {x = 0} are deleted and L is dropped, leaving 72 points; each of the 81 lines that meet L keeps 8 points; each of the 8 lines parallel to L keeps 9 points and loses one, chosen by `random.Random(1)`; positions 73 to 75 are 0 in every word. Two lines meet in at most one point, so two of these 8-point sets share at most one point and their words are at distance at least 14. The start code has sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a; the page hosts no file for its 89-word code, so nothing is downloaded. The script's other start kinds (`ag28`, `pg27`, `pad:`) are not used here.

## The search program

`ppsearch.c` (C, standard library only; lengths up to 128, weights up to 16; the distance is 2(w-1), here 14, so two words may share at most one 1-position). All randomness comes from the `--seed` argument (splitmix64 seeding xoshiro256**); all limits are step counts; it reads no clock. Only `--mode tabu` is used for this object; the file's other modes (`exchange`, `tabuw`, `repair`) are not used.

`--mode tabu` reads the start code and checks that it is a valid code. It then adds words until the target size (`--target 90`, so one word): a first position drawn at random, then, seven times, the position with the smallest sum, over the positions already chosen, of the number of code words that contain both (ties broken at random). The cost of a state is the sum, over all pairs of positions, of c(c-1)/2, where c is the number of words that contain both positions; cost 0 means that no two words share two positions, that is, every pair of words is at distance at least 14. Each step lists the words that share two or more positions with another word and, because of `--scan 16`, takes 16 random draws from that list (with repetition) when it holds more than 16 words, otherwise the whole list; for each word taken it evaluates every move of one of its 1-positions to one of its 0-positions (weight kept) and makes the move with the lowest new cost, ties broken at random. After each move, both of its positions are marked in that word with the step number plus a tenure of 10 plus a random 0 to 10 (`--tenure 10 --tenure-rand 10`, drawn per move), and a move that uses a marked position is tabu while the mark is greater than the current step number, that is, for the next 9 to 19 steps, unless it brings the cost below the least cost seen at this size; if every move examined is tabu, a random move is made. `--noise-permille 0` turns off the program's otherwise default random moves. At the start of each step the program checks whether the cost is 0; if so it writes the code, sorted, and stops (`--iters 12000000` is the step limit).

## The commands of the object

```sh
cc -O2 -o ppsearch how-we-built-it/ppsearch.c
python3 how-we-built-it/w8starts.py ag29 75 1 start.txt
./ppsearch 75 8 --mode tabu --seed 51 --start start.txt --out best.txt --iters 12000000 --target 90 --scan 16 --tenure 10 --tenure-rand 10 --noise-permille 0
```

The program reports `iter 272231: size 90 found`: the check at the start of step 272,231 found cost 0, after 272,230 moves. rebuild.sh compiles with `cc -O2`, without machine-specific flags. The claim rests on the replays in logs/, which give the object byte for byte from the sources in this folder.

`sh how-we-built-it/rebuild.sh` runs these commands, checks the start code's sha256 and compares `best.txt` with the object (without its first line) byte for byte. `logs/rebuild-run.log` is the output of one replay on Linux x86-64 (gcc 14.2, Python 3.13), which took 9.5 CPU seconds in all; `logs/rebuild-run-macos.log` is the output of one replay on macOS arm64 (Apple clang 21.0, Python 3.15), which took 1.7 CPU seconds in all (compiling, building the start code and the search step).

The final code shares none of its 90 words with the start code.
