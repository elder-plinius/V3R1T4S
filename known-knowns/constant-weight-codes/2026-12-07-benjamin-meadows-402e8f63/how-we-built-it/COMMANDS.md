# Commands

## The start code

`ag29_start.py 76 4 start.txt` builds an 89-word code of length 76, weight 8 and minimum distance 14 from the affine plane AG(2,9) (81 points, 90 lines of 9 points; the program's docstring gives the field arithmetic). It follows the construction on the table page for A(72,14,8) >= 89 ("deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it"), with only five points of the line L = {x = 0} deleted, so that 76 points remain as coordinates: the line L keeps 4 points and is dropped; the 45 lines through a deleted point keep 8 points; each of the other 44 lines keeps 9 points and loses one, chosen by `random.Random(4)`. Two lines meet in at most one point, so two of these 8-point sets share at most one point and their words are at distance at least 14. The start code has sha256 c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50; no file is hosted for the table's 89-word code, so nothing is downloaded.

## The search program

`cwcsearch.c` (C, standard library only; build with `-DNW=2` for lengths up to 128). All randomness comes from the `--seed` argument (splitmix64 seeding xoshiro256**); all limits are step counts; it reads no clock.

- `--mode exchange` forms a pool of weight-8 words (here all words one swap of a 1 and a 0 away from a code word: 48416 words; the code's span has dimension 75, too large for the span and coset part of this mode, which is skipped) and looks for exchanges that remove k code words and add k+1 pool words, k = 0, 1, 2. None applied here; its output is the start code in sorted order.
- `--mode tabu` first adds one word to reach the target size: of up to 2000 random weight-8 words drawn by the seeded generator (`--add-samples`, default 2000; it stops early at a word with no conflict), the one with the fewest conflicts. A conflict is a pair of words that share two or more 1s, that is, are at distance below 14. Each step then takes up to 16 conflicting words (`--scan 16`: 16 random draws from the list of words that have a conflict, or the whole list when it holds no more than 16), evaluates for each every move of one of its 1s to one of its 0-positions (weight kept), and makes the move that most lowers the number of conflicting pairs, ties broken at random. Both positions of a moved word are tabu in that word for 10 to 20 steps (`--tenure 10 --tenure-rand 10`, the defaults), unless the move leaves no conflict. It stops when no conflicting pair is left (or after `--iters` steps).

## The commands of the object

```sh
cc -O2 -DNW=2 -o cwcsearch how-we-built-it/cwcsearch.c
python3 how-we-built-it/ag29_start.py 76 4 start.txt
./cwcsearch 76 14 8 --mode exchange --seed 4 --start start.txt --out s2.txt
./cwcsearch 76 14 8 --mode tabu --seed 4 --start s2.txt --iters 50000000 --scan 16 --target 90 --log-every 1000000 --out best.txt
```

The tabu step reaches a 90-word code with no conflicting pair at step 2,047,637. `sh how-we-built-it/rebuild.sh` runs these commands and compares `best.txt` with the object (without its first line) byte for byte. `logs/original-exchange.log` and `logs/original-tabu.log` are the logs of the original run (they record no run times); `logs/rebuild-run.log` is the output of one replay (Linux x86-64, gcc 14.2, Python 3.13), which took 103.8 CPU seconds in all (compiling, building the start code and the two search steps).

The moves of the tabu step change words, so the final code shares none of its 90 words with the start code.
