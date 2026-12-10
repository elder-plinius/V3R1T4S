# brouwer-qary-unrestricted-a3-a4-a5: A3(16,5) >= 23328

## What

The file object/A3-16-5-23328words.txt (sha256 f987085d...) is a list of 23328 distinct words of length 16 over the symbols 0, 1, 2 with minimum Hamming distance 5, which exceeds the lower bound 19683 and does not exceed the upper bound 77217 of the A3(16,5) cell as recorded in RECORD.md from the table fetched at 2026-12-09T21:08:18Z.

In numbers: 23328 words in {0,1,2}^16 with minimum Hamming distance 5, against the table's lower bound 19683 (no note on the page for this cell; the page's table is the one of Brouwer, Hämäläinen, Östergård and Sloane (1998); upper bound 77217), a margin of 3645 words. This package contains one object only: object/A3-16-5-23328words.txt (one word per line, sorted, after a one-line description starting with `#`).

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; steps 2 and 4 take two subcodes of it and put three zero places in front; steps 3 and 5 are seeded tabu searches for a large set of cosets of a linear code whose union keeps minimum distance 5. The object is a union of 32 cosets of the linear [16,6,5] code D6z of step 4. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,7,5] code D7). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with three zero places put in front (how-we-built-it/mkD.py): a linear [16,7,5] code of 2187 words, 0 in places 0, 1 and 2. Generator: how-we-built-it/gen_D_16_7_5.txt.

Step 3 (start code, 21870 words). how-we-built-it/caytabu.c, a tabu search over the 3^9 = 19683 cosets of D7, keeps a set of cosets x + D7 that are pairwise compatible (x + D7 and y + D7 are compatible when every word of the coset (x - y) + D7 has weight at least 5, so that their union has minimum distance 5). Started from D7 itself, seed 1, 200000 steps, target 30: its best set has 10 cosets, first reached at step 63944, so the step 3 code is a union of 10 cosets of D7 with 21870 words.

Step 4 (the linear [16,6,5] code D6z). The subcode of D7 whose words are also 0 in place 7 (how-we-built-it/mkD.py: the subcode of A that is 0 in place 0, with that place deleted, then the words that are 0 in place 4 of the result, then three zero places in front): a linear [16,6,5] code of 729 words, 0 in places 0, 1, 2 and 7. Generator: how-we-built-it/gen_D_16_6_5_z7.txt. D6z lies inside D7, so each coset of D7 is a union of 3 cosets of D6z and the step 3 code is a union of 30 cosets of D6z.

Step 5 (the object, 23328 words). how-we-built-it/caykf.c, a tabu search over the 3^10 = 59049 cosets of D6z with the same compatibility rule (14265 of the 59049 cosets, D6z itself included through the zero word, hold a word of weight below 5; 44784 do not), started from the 30 cosets of the step 3 code, seed 1, 1000000 steps, target 60. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 31 pairwise compatible cosets at step 1254 and 32 at step 5011, and finds no 33rd in the 1000000 steps. The object is the union of these 32 cosets: 32 x 729 = 23328 words.

Explicit form: the object is the union over the 32 words r of how-we-built-it/coset_reps.txt of the cosets r + D6z; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 32 representatives (the smallest word of each coset) from the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; under a minute on a laptop. It checks the object's sha256, the word length, the alphabet, distinctness and the minimum distance of all pairs without sampling (no two words agree after deleting any 4 places, tried for every set of 4 places; a pair at distance exactly 5 is found the same way with 5 places), and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a symbol 3, a duplicated word), each of which must be rejected, and the ternary Golay code (729 words, length 11, distance 5, built from its generator polynomial), which must pass. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C compiler and Python 3 with numpy; the replay in how-we-built-it/logs/rebuild-run.log took 591.9 CPU seconds on Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5, compiling and all steps included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table of general ternary codes (Last-Modified Fri, 04 Dec 2026 09:52:01 GMT) | A3(16,5) | 19683 | 77217 | https://aeb.win.tue.nl/codes/ternary-1.html | 2026-12-09T21:08:18Z |

The page's notes on this cell, the extracted rows and the page's sha256 are in the-record-we-beat/RECORD.md.

## Neighbouring cells

These follow from the object by one standard step; none is claimed here, and the lower bounds are from the table fetched at 2026-12-09T21:08:18Z:

| step | cell | value from this code | table lower bound |
|---|---|---|---|
| shortening (the 8748 words with symbol 2 in place 0, that place deleted; the largest of the 48 choices of place and symbol) | A3(15,5) | 8748 | 7929 |
| puncturing (one place deleted) | A3(15,4) | 23328 | 83106 |
| the same words at a smaller distance | A3(16,4) | 23328 | 216513 |

The shortened code is above the table's 7929 for A3(15,5); that cell is the object of a separate claim filed at the same time with a larger code (A3(15,5) >= 10206, a different construction), so it is not claimed here. A value A_3(15,5) >= 8748 is also listed, outside the table, in the GitHub repository https://github.com/AlexOnGidhup/improved-code-bounds (file codes/packing/A3_15_5__8748.txt, 2026-11-25). Cells with n = 17 are outside the table.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 77217.
- Only A3(16,5). The values for neighbouring cells above are not claimed.
- Not a new method: codes that are unions of cosets of a linear code, and tabu search over the cosets, are standard; the linear codes, the subcode and the runs are what is new here.
- That 23328 is the most this search gives, and maximality of the code, were not established.
- The package contains no code made by someone else: every linear code and every coset set in it is made by the programs in how-we-built-it/ from seeds.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on general ternary codes: https://aeb.win.tue.nl/codes/ternary-1.html (the cell compared against).
- A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane, Bounds on mixed binary/ternary codes, IEEE Trans. Inform. Theory 44 (1998) 140-161: the page says its table is the one from this paper, and it gives no later note for A3(16,5), so the lower bound 19683 and the upper bound 77217 of this cell are those of that table.
- Benjamin Meadows (search, checking and packaging).
