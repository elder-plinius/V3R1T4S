# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e
m = 3 binary places, n = 11 ternary places, d = 3, words read: 40824
pairs checked: 833279076 of 833279076 (all of them)
distance distribution: 3:1558602 4:6872283 5:19494189 6:53933607 7:110296971 8:158627484 9:180901350 10:157698009 11:93242745 12:39167712 13:10339407 14:1146717
minimum distance: 3
deletion test (no two words equal after deleting any 2 places): holds
table lower bound 40095, upper bound 52488, size 40824: margin over the lower bound 729
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1, place 7 set to word 5's symbol) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, binary place 0 set to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_mixed.py object/N-3-11-3-40824words.txt 3 11 3 40824 40095 52488 83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-11-3-40824words.txt 3 11 3 40824 40095 52488
```

check_mixed.py arguments: code file, m (binary places), n (ternary places), d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3. It compiles how-we-built-it/coset_search.cpp, reruns the search with random seed 2 and target 56, compares its coset list with how-we-built-it/cosets.txt byte for byte, expands the cosets with how-we-built-it/expand_cosets.py and compares the words with the object byte for byte. Output of one run:

```
built coset graph V=1944 E=173016 target=56
ARW final best=56 moves=488934
search reached the target size
search output equals how-we-built-it/cosets.txt, byte for byte
expanded words: 40824
expanded cosets equal the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the programs and the exact commands; how-we-built-it/logs/ holds the output of a rebuild.
