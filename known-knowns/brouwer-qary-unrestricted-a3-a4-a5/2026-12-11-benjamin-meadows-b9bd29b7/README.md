# brouwer-qary-unrestricted-a3-a4-a5: A3(12,5) >= 756

## What

The file object/A3-12-5-756words.txt (sha256 b9bd29b7...) is a list of 756 distinct words of length 12 over the symbols 0, 1, 2 with minimum Hamming distance 5, which exceeds the lower bound 729 and does not exceed the upper bound 1557 of the A3(12,5) cell as recorded in RECORD.md from the table fetched at 2026-12-12T04:01:41Z.

In numbers: 756 words in {0,1,2}^12 with minimum Hamming distance 5, against the table's lower bound 729 (no note on the page for this lower bound; the page's table is the one of Brouwer, Hämäläinen, Östergård and Sloane (1998); upper bound 1557, credited on the page to Gijswijt, Schrijver and Tanaka), a margin of 27 words. This package contains one object only: object/A3-12-5-756words.txt (one word per line, sorted, after two lines starting with `#` that the step 4 program writes).

The construction, in words: four steps. Step 1 makes a linear ternary code C of length 8, dimension 3 and minimum distance 5 by a seeded hill climb; step 2 puts four zero places after it, giving a linear [12,3,5] code D; step 3 extends D by three seeded coset representatives to a linear [12,6,5] code S; step 4 is a seeded tabu search for 28 cosets of D whose union keeps minimum distance 5, started from the 27 cosets of D that make up S. The object is a union of 28 cosets of D. Places are numbered 0 to 11.

Step 1 (the linear [8,3,5] code C). how-we-built-it/linhill.cpp, seed 404, at most 300000 steps, objective powpen, noise 20, hill-climbs the 3 x 5 part A of a generator [I | A] until every nonzero codeword has weight at least 5; it gets there at step 6 (its output line `RESULT ... beststep=6 ... minweight=5`). C has 27 words with weights {0: 1, 5: 16, 6: 8, 8: 2}. Generator: how-we-built-it/gen_C_8_3_5.txt.

Step 2 (the linear [12,3,5] code D). how-we-built-it/padzeros.py puts four zero places after each row of the generator of C: a linear [12,3,5] code of 27 words, 0 in places 8, 9, 10 and 11. Generator: how-we-built-it/gen_D_12_3_5.txt.

Step 3 (the linear [12,6,5] code S). how-we-built-it/randextend.cpp, seed 504, three steps. Each step lists the cosets of the present code that hold no word of weight below 5, picks one of them at random from the seed, and adds its representative to the generator; this keeps the minimum distance at 5. It picks the cosets with syndromes 69730, 43653 and 2389 (its output line `wrote gen_S_12_6_5.txt k6 chosen 69730 43653 2389`). S is a linear [12,6,5] code of 729 words that contains D, so S is a union of 27 cosets of D. Generator: how-we-built-it/gen_S_12_6_5.txt.

Step 4 (the object, 756 words). Two cosets x + D, y + D are compatible when every word of the coset (x - y) + D has weight at least 5, so that their union has minimum distance 5. how-we-built-it/cayleyfixed2.cpp works on the 3^9 = 19683 cosets of D, of which 13888 other than D hold no word of weight below 5. It looks for 27 such cosets that are pairwise compatible (28 with D itself) by a tabu search that lowers the number of incompatible pairs in the set, seed 1501, at most 1000000 iterations, a kick when more than 100000 iterations have passed without improvement (checked on iterations where a swap is made). The start set is the 26 cosets of S other than D and one more coset chosen by fewest conflicts, with 1 incompatible pair (output line `CF2START energy=1 size=27 mode=seed`). After one kick at iteration 100001 it reaches 0 incompatible pairs at iteration 111206 (`CF2BEST it=111206 energy=0`), checks all pairs again (`CF2VERIFY pairwise=1 totalclique=28 words=756`) and writes the union of the 28 cosets, sorted: 28 x 27 = 756 words. Of the 27 cosets of D in S, only D itself is among the 28 cosets of the object.

Explicit form: the object is the union over the 28 words r of how-we-built-it/coset_reps.txt of the cosets r + D; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 28 representatives (the smallest word of each coset) from the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; a few seconds on a laptop. It checks the object's sha256, the word length, the alphabet, distinctness and the minimum distance of all pairs without sampling (no two words agree after deleting any 4 places, tried for every set of 4 places; a pair at distance exactly 5 is found the same way with 5 places), and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a symbol 3, a duplicated word), each of which must be rejected, and the ternary Golay code (729 words, length 11, distance 5, built from its generator polynomial), which must pass. To rebuild the object: `sh how-we-built-it/rebuild.sh` (g++ and Python 3, standard library only; the replay in how-we-built-it/logs/rebuild-run.log took 25.4 CPU seconds on Debian 12 Linux x86-64, g++ 12.2.0, Python 3.13.18, compiling and all steps included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table of general ternary codes (Last-Modified Fri, 04 Dec 2026 09:52:01 GMT) | A3(12,5) | 729 | 1557 | https://aeb.win.tue.nl/codes/ternary-1.html | 2026-12-12T04:01:41Z |

Other public value, not in the table: Katsutoshi Hashimoto's preprint on Zenodo (https://doi.org/10.5281/zenodo.24912280, published 2026-12-07) gives the upper bound A3(12,5) <= 1556 and lists 729 as the lower bound. 756 is below 1556.

The page's notes on this cell, the extracted rows and the page's sha256 are in the-record-we-beat/RECORD.md.

## Neighbouring cells

These follow from the object by one standard step; none is claimed here, and the bounds are from the table fetched at 2026-12-12T04:01:41Z:

| step | cell | value from this code | table lower bound |
|---|---|---|---|
| shortening (the 378 words with symbol 0 in place 9, that place deleted; the largest of the 36 choices of place and symbol) | A3(11,5) | 378 | 729 (exact, `=` in the table) |
| puncturing (one place deleted) | A3(11,4) | 756 | 1458 |
| lengthening (one place added) | A3(13,5) | 756 | 2187 |
| the same words at a smaller distance | A3(12,4) | 756 | 4374 |

None of these is above the table.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1557 in the table and 1556 in the preprint named above.
- Only A3(12,5). The values for neighbouring cells above are not claimed.
- Not a new method: codes that are unions of cosets of a linear code, and tabu search over the cosets, are standard; the linear codes and the runs are what is new here.
- That 756 is the most this search gives was not established. The code is maximal: no word of {0,1,2}^12 is at distance 5 or more from all 756 words (checked over all 531441 words).
- The package contains no code made by someone else: every linear code and every coset set in it is made by the programs in how-we-built-it/ from seeds.
- The code was not in Brouwer's table at the fetch above.

## Credits

- A. E. Brouwer, table of bounds on general ternary codes: https://aeb.win.tue.nl/codes/ternary-1.html (the cell compared against).
- A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane, Bounds on mixed binary/ternary codes, IEEE Trans. Inform. Theory 44 (1998) 140-161: the page says its table is the one from this paper, and it gives no later note for the lower bound of A3(12,5), so the lower bound 729 is that of that table.
- Dion Gijswijt, Alexander Schrijver and Hajime Tanaka, New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming, J. Combin. Theory Ser. A 113 (2006) 1719-1731: the upper bound 1557, as credited on the page.
- Katsutoshi Hashimoto, Conditioned Quadruple Semidefinite Hierarchies, Mixed-Alphabet Constant-Composition Cutting Planes, and Exact Rational Upper Bounds for Nonbinary Error-Correcting Codes, preprint, Zenodo, 2026, https://doi.org/10.5281/zenodo.24912280: the upper bound A3(12,5) <= 1556, not in the table.
- Benjamin Meadows (search, checking and packaging).
