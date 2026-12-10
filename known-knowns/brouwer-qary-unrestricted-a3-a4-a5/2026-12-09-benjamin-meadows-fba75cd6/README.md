# brouwer-qary-unrestricted-a3-a4-a5: A3(15,5) >= 10206

## What

The file object/A3-15-5-10206words.txt (sha256 fba75cd6...) is a list of 10206 distinct words of length 15 over the symbols 0, 1, 2 with minimum Hamming distance 5, which exceeds the lower bound 7929 and does not exceed the upper bound 29213 of the A3(15,5) cell as recorded in RECORD.md from the table fetched at 2026-12-09T21:08:18Z.

In numbers: 10206 words in {0,1,2}^15 with minimum Hamming distance 5, against the table's lower bound 7929 (credited on the page to Oscar Sanchez, email, 2026-10-17; upper bound 29213), a margin of 2277 words. This package contains one object only: object/A3-15-5-10206words.txt (one word per line, sorted, after a one-line description starting with `#`).

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 takes a subcode of it and puts two zero places in front; step 3 finds a set of cosets of that code whose union keeps minimum distance 5; step 4 takes a subcode of dimension one less; step 5 is a seeded tabu search for a larger set of cosets of that subcode, started from the step 3 code. The object is a union of 14 cosets of the linear [15,6,5] code H of step 4. Places are numbered 0 to 14.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [15,7,5] code D). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with two zero places put in front (how-we-built-it/padgen.py): a linear [15,7,5] code of 2187 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_D_15_7_5.txt.

Step 3 (start code, 8748 words). Two cosets x + D, y + D are compatible when every word of the coset (x - y) + D has weight at least 5, so that their union has minimum distance 5. how-we-built-it/cayclique.c builds the graph of compatible pairs on the 1568 cosets other than D that hold no word of weight below 5 (159424 edges), takes a first set from 200 seeded greedy runs (3 cosets) and runs a branch and bound with a greedy-colouring bound for a largest set of pairwise compatible cosets, seed 1, node limit 2000000. It finishes after 1993 nodes, below the limit, with 3 cosets, so the start code is D and those 3 cosets: 4 cosets of D, 8748 words.

Step 4 (the linear [15,6,5] code H). how-we-built-it/hyp.py writes all 1093 subcodes of D of dimension 6, H_v = { mG : m . v = 0 } for the nonzero v in F3^7 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of D. Number 185 (counting from 0), v = (0,1,0,2,1,0,1), is the code H used here: a linear [15,6,5] code of 729 words. Generator: how-we-built-it/gen_H_15_6_5.txt. H lies inside D, so each coset of D is a union of 3 cosets of H and the start code is a union of 12 cosets of H.

Step 5 (the object, 10206 words). how-we-built-it/caykf.c, a tabu search over the 3^9 = 19683 cosets of H with the same compatibility rule (10137 of the 19683 cosets, H itself included through the zero word, hold a word of weight below 5; 9546 do not), started from the 12 cosets of the step 3 code, seed 1, 50000 steps, target 999 (more than the search can reach, so it runs all 50000 steps). It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 13 pairwise compatible cosets at step 126 and 14 at step 129, and finds no 15th in the 50000 steps. The object is the union of these 14 cosets: 14 x 729 = 10206 words.

Explicit form: the object is the union over the 14 words r of how-we-built-it/coset_reps.txt of the cosets r + H; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 14 representatives (the smallest word of each coset) from the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; under a minute on a laptop. It checks the object's sha256, the word length, the alphabet, distinctness and the minimum distance of all pairs without sampling (no two words agree after deleting any 4 places, tried for every set of 4 places; a pair at distance exactly 5 is found the same way with 5 places), and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a symbol 3, a duplicated word), each of which must be rejected, and the ternary Golay code (729 words, length 11, distance 5, built from its generator polynomial), which must pass. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C compiler and Python 3 with numpy; the replay in how-we-built-it/logs/rebuild-run.log took 88.6 CPU seconds on Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5, compiling and all steps included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table of general ternary codes (Last-Modified Fri, 04 Dec 2026 09:52:01 GMT) | A3(15,5) | 7929 | 29213 | https://aeb.win.tue.nl/codes/ternary-1.html | 2026-12-09T21:08:18Z |

Other public value, not in the table: the GitHub repository https://github.com/AlexOnGidhup/improved-code-bounds lists A_3(15,5) >= 8748 (file codes/packing/A3_15_5__8748.txt, added in commit 687d880785 on 2026-11-25, sha256 of the file 0436fdad34b4d472406be5eda489693955c770c4fe8051f549370095e9ab085f, read on 2026-12-10), with a code of 8748 words. 10206 is above it by 1458. That code is a different code from this package's step 3 start code, which has the same size: the two share 6 words, and the object shares 7 words with it. Nothing in this package is taken from it.

The page's notes on this cell, the extracted rows and the page's sha256 are in the-record-we-beat/RECORD.md.

## Neighbouring cells

These follow from the object by one standard step; none is claimed here, and the lower bounds are from the table fetched at 2026-12-09T21:08:18Z:

| step | cell | value from this code | table lower bound |
|---|---|---|---|
| shortening (the 4374 words with symbol 1 in place 0, that place deleted; the largest of the 45 choices of place and symbol) | A3(14,5) | 4374 | 6561 |
| puncturing (one place deleted) | A3(14,4) | 10206 | 27702 |
| lengthening (one place added) | A3(16,5) | 10206 | 19683 |
| the same words at a smaller distance | A3(15,4) | 10206 | 83106 |

None of these is above the table. A separate claim filed at the same time, A3(16,5) >= 23328, gives A3(15,5) >= 8748 by shortening, which is below 10206.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 29213.
- Only A3(15,5). The values for neighbouring cells above are not claimed.
- Not a new method: codes that are unions of cosets of a linear code, and tabu search over the cosets, are standard; the linear codes, the subcode and the runs are what is new here.
- That 10206 is the most this search gives, and maximality of the code, were not established.
- The package contains no code made by someone else: every linear code and every coset set in it is made by the programs in how-we-built-it/ from seeds.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on general ternary codes: https://aeb.win.tue.nl/codes/ternary-1.html (the cell compared against).
- Oscar Sanchez: the table's present lower bound 7929 for A3(15,5), credited on the page as "(Oscar Sanchez, email, 2026-10-17)".
- Antti Laaksonen and Patric R. J. Östergård, New Lower Bounds on Error-Correcting Ternary, Quaternary and Quinary Codes, ICMCTA 2017, LNCS 10495, Springer, 2017, pp. 228-237: the earlier lower bound A3(15,5) >= 7812, as credited on the page.
- Dion Gijswijt, Alexander Schrijver and Hajime Tanaka, New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming, J. Combin. Theory Ser. A 113 (2006) 1719-1731: the upper bound 29213, as credited on the page.
- A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane, Bounds on mixed binary/ternary codes, IEEE Trans. Inform. Theory 44 (1998) 140-161: the page says its table is the one from this paper, with the later improvements listed under it.
- AlexOnGidhup/improved-code-bounds (GitHub, 2026-11-25): the public value A_3(15,5) >= 8748 above, not in the table.
- Benjamin Meadows (search, checking and packaging).
