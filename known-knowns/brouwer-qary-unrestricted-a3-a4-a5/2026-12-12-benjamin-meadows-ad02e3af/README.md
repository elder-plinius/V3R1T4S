# brouwer-qary-unrestricted-a3-a4-a5: A3(16,5) >= 24057

## What

The file object/A3-16-5-24057words.txt (sha256 ad02e3af...) is a list of 24057 distinct words of length 16 over the symbols 0, 1, 2 with minimum Hamming distance 5, which exceeds the lower bound 19683 and does not exceed the upper bound 77217 of the A3(16,5) cell as recorded in RECORD.md from the table fetched at 2026-12-12T04:34:39Z.

In numbers: 24057 words in {0,1,2}^16 with minimum Hamming distance 5, against the table's lower bound 19683 (no note on the page for this cell; the page's table is the one of Brouwer, Hämäläinen, Östergård and Sloane (1998); upper bound 77217), a margin of 4374 words. This package contains one object only: object/A3-16-5-24057words.txt (one word per line, sorted, after a one-line description starting with `#`).

The construction, in words: four steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 puts two zero places in front of it; step 3 lists the subcodes of dimension 7 of the result in a fixed order and takes number 8, a linear [16,7,5] code H8; step 4 is a seeded tabu search for a large set of cosets of H8 whose union keeps minimum distance 5. The object is a union of 11 cosets of H8. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,8,5] code 00A). Two zero places put in front of every word of A (how-we-built-it/padzero.py): a linear [16,8,5] code of 6561 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_A16_16_8_5.txt.

Step 3 (the linear [16,7,5] code H8). how-we-built-it/hyp.py writes all 3280 subcodes of 00A of dimension 7, H_v = { mG : m . v = 0 } for the nonzero v in F3^8 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of 00A. Number 8 (counting from 0), v = (0,0,0,0,0,1,1,1), is the code H8 used here: a linear [16,7,5] code of 2187 words. Generator: how-we-built-it/gen_H8_16_7_5.txt.

Step 4 (the object, 24057 words). Two cosets x + H8, y + H8 are compatible when every word of the coset (x - y) + H8 has weight at least 5, so that their union has minimum distance 5. Of the 3^9 = 19683 cosets of H8, 10905 (H8 itself included, through the zero word) hold a word of weight below 5 and 8778 do not. how-we-built-it/caykf.c, a tabu search over the cosets, started from H8 alone, seed 1, at most 50000 steps, target 11. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 9 pairwise compatible cosets at step 13, 10 at step 32690 and 11 at step 32697, and stops there because 11 is its target. The object is the union of these 11 cosets: 11 x 2187 = 24057 words. H8 itself is not one of the 11.

Explicit form: the object is the union over the 11 words r of how-we-built-it/coset_reps.txt of the cosets r + H8; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 11 representatives (the smallest word of each coset) from the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; a few minutes. It checks the object's sha256, the word length, the alphabet, distinctness and the minimum distance of all pairs without sampling (no two words agree after deleting any 4 places, tried for every set of 4 places; a pair at distance exactly 5 is found the same way with 5 places), and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a symbol 3, a duplicated word), each of which must be rejected, and the ternary Golay code (729 words, length 11, distance 5, built from its generator polynomial), which must pass. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C compiler and Python 3 with numpy; the replay in how-we-built-it/logs/rebuild-run.log took 44.3 CPU seconds on Debian 12 Linux x86-64, gcc 12.2.0 (cc), Python 3.13.18 with numpy 2.5.4, compiling and all steps included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table of general ternary codes (Last-Modified Fri, 04 Dec 2026 09:52:01 GMT) | A3(16,5) | 19683 | 77217 | https://aeb.win.tue.nl/codes/ternary-1.html | 2026-12-12T04:34:39Z |

An earlier claim in this repository on the same cell, A3(16,5) >= 23328 (pull request 1403, open and not reviewed at the fetch above), is a different code built from the same code A of step 1 (a union of 32 cosets of a linear [16,6,5] code). The two codes share no word.

The page's notes on this cell, the extracted rows and the page's sha256 are in the-record-we-beat/RECORD.md.

## Neighbouring cells

These follow from the object by one standard step; none is claimed here, and the lower bounds are from the table fetched at 2026-12-12T04:34:39Z:

| step | cell | value from this code | table lower bound |
|---|---|---|---|
| shortening (the 8748 words with symbol 0 in place 0, that place deleted; the largest of the 48 choices of place and symbol) | A3(15,5) | 8748 | 7929 |
| puncturing (one place deleted) | A3(15,4) | 24057 | 83106 |
| the same words at a smaller distance | A3(16,4) | 24057 | 216513 |

The shortened code is above the table's 7929 for A3(15,5), but a larger code for that cell is the subject of an earlier claim merged in this repository (A3(15,5) >= 10206, pull request 1402), so it is not claimed here. A value A_3(15,5) >= 8748 is also listed, outside the table, in the GitHub repository https://github.com/AlexOnGidhup/improved-code-bounds (file codes/packing/A3_15_5__8748.txt, 2026-11-25). Cells with n = 17 are outside the table.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 77217.
- Only A3(16,5). The values for neighbouring cells above are not claimed.
- Not a new method: codes that are unions of cosets of a linear code, and tabu search over the cosets, are standard; the linear codes, the subcode and the run are what is new here.
- That 24057 is the most this search gives, and maximality of the code, were not established.
- The package contains no code made by someone else: every linear code and the coset set in it are made by the programs in how-we-built-it/ from seeds.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on general ternary codes: https://aeb.win.tue.nl/codes/ternary-1.html (the cell compared against).
- A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane, Bounds on mixed binary/ternary codes, IEEE Trans. Inform. Theory 44 (1998) 140-161: the page says its table is the one from this paper, and it gives no later note for A3(16,5), so the lower bound 19683 and the upper bound 77217 of this cell are those of that table.
- Benjamin Meadows (search, checking and packaging).
