# Commands

The code is a union of 56 cosets. Write C for the ternary code of length 11 with generator matrix [I6 | A], where the six rows of A are 11000, 10100, 01100, 21100, 12100, 11200: the matrix given in the HTML comment on the table page for the construction 11T03D_D3_40095 (see the-record-we-beat/RECORD.md; reading those rows as the non-identity part of a generator matrix [I6 | A] is our interpretation, and the resulting C has 729 words and minimum distance 3). A coset is a pair (b, r): b gives three binary digits, r is a ternary vector of length 11, and the coset's 729 words are b followed by c + r (mod 3) for c in C. Two words in the same coset differ in at least 3 places because C has minimum distance 3. Two words in cosets (b, r) and (b', r') differ in d(b, b') binary places plus at least the least weight of the ternary coset r - r' + C, so a set of cosets in which every two satisfy d(b, b') + (least weight of r - r' + C) >= 3 gives a code of minimum distance 3.

`cosets.txt` lists the 56 cosets, one per line as "b z": b in 0..7 with b0 b1 b2 its bits (bit 0 first), and z in 0..242, whose five base-3 digits (most significant first) fill the last five ternary places of the representative r = (0,0,0,0,0,0,z4,z3,z2,z1,z0). Every coset of C has exactly one representative of this form, so the 8 * 243 = 1944 pairs (b, z) are all the cosets of {0}^3 x C.

`expand_cosets.py` writes the words: cosets in file order, and within a coset the 729 words of C in lexicographic order of their six information digits.

```sh
python3 how-we-built-it/expand_cosets.py how-we-built-it/cosets.txt > words.txt
```

`coset_search.cpp` (C++17, standard library only) found the coset list. It computes, for each of the 243 values of z, the least weight of the coset (0,...,0,z) + C, builds the graph on the 1944 cosets with an edge between two cosets when d(b, b') plus the least weight of the difference of their ternary parts is below 3 (173016 edges), and searches for an independent set of the target size. The first phase is a swap-based local search for a maximum independent set, a simplified form of the one of Andrade, Resende and Werneck (J. Heuristics 18 (2012) 525-547): fill the set greedily in random order, then repeatedly take a vertex outside the set with exactly one neighbour inside, swap it in for that neighbour and fill again; it stops when the set reaches the target size. (A second, fixed-size phase runs only if the first does not reach the target within half the time limit; it was not needed here.) The program is deterministic for a given random seed: its generator is splitmix64, and the time limit only decides whether it stops before it succeeds.

```sh
c++ -O2 -std=c++17 -o coset_search how-we-built-it/coset_search.cpp
./coset_search --target 56 --seconds 600 --seed 2 --out cosets.txt
```

The original run (the same program, the same seed and target) reported `ARW final best=56 moves=488934`. `sh how-we-built-it/rebuild.sh` compiles the program, reruns it, compares its coset list with `cosets.txt` byte for byte, expands the cosets and compares the words with the object byte for byte; `logs/rebuild-run.log` is the output of one such run.
