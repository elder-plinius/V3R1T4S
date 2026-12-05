# brouwer-mixed-binary-ternary-codes: N(3,11,3) >= 40824

## What

The file object/N-3-11-3-40824words.txt (sha256 83ff2137...) is a list of 40824 distinct words, each with 3 binary places followed by 11 ternary places, with minimum Hamming distance 3, which exceeds the lower bound 40095 and does not exceed the upper bound 52488 of the N(3,11,3) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:17:43Z.

In numbers: 40824 words in {0,1}^3 x {0,1,2}^11 with minimum Hamming distance 3, against the table's lower bound 40095 (upper bound 52488), a margin of 729 words, one coset. This package contains one object only: object/N-3-11-3-40824words.txt (one word per line as 3 binary digits followed by 11 ternary digits, after a one-line description starting with `#`).

The construction, in words: the union of 56 cosets of a ternary [11,6,3] code C, each coset with its own three binary digits in front. C and the coset idea are from the construction for N(3,11,3) >= 40095 credited on the table page to Código (forum post on free1x2.com), which uses 55 cosets of the same 729-word code; the page gives that construction only as a generator-matrix fragment in an HTML comment (quoted in the-record-we-beat/RECORD.md) and does not list the 55 cosets. Here the 1944 cosets of {0}^3 x C were treated as the vertices of a graph, joined when two cosets can hold words at distance below 3, and a local search for an independent set found 56 pairwise compatible cosets: 56 * 729 = 40824 words. The coset list is how-we-built-it/cosets.txt; how-we-built-it/rebuild.sh reruns the seeded search (seconds), expands the cosets and reproduces the object byte for byte.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; about a minute on a laptop. It checks the object's sha256, the word length, the alphabets (0/1 in the first 3 places, 0/1/2 in the last 11), distinctness, and the Hamming distance of all 833279076 pairs (a bit-sliced count over all pairs, giving the full distance distribution, plus an independent test that no two words agree after deleting any two places), and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 2, a 2 in a binary place, a duplicated word), each of which must be rejected. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; seconds). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's mixed binary/ternary table (Last-Modified Thu, 26 Nov 2026 21:32:30 GMT) | N(3,11,3) | 40095 | 52488 | https://aeb.win.tue.nl/codes/23codes.html | 2026-12-01T03:17:43Z |

The page credits the lower bound 40095 to Código, who announced it on the free1x2.com forum; the page says "No explicit construction was given" and gives the construction only in an HTML comment. Details, including the page's sha256, the extracted cell and the quoted note and comment: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 52488.
- Only N(3,11,3). Other cells that might follow from this code (by shortening, or by the page's relation N(m+2,n-1,d) >= N(m,n,d)) are not claimed here.
- Not a new construction method: the base code C and the use of its cosets with fixed binary digits are Código's; this package adds one coset to the count (56 instead of 55) by a computer search over the cosets of the same code.
- That 56 is the largest number of compatible cosets of this C was not established, and maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on mixed binary/ternary codes: https://aeb.win.tue.nl/codes/23codes.html (the cell compared against; the tables go back to A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane, Bounds on mixed binary/ternary codes, IEEE Trans. Inform. Theory 44 (1998) 140-161).
- Código (forum name, free1x2.com, as credited on the table page): the construction N(3,11,3) >= 40095 from 55 cosets of the ternary code used here, which gives this package its base code and its coset construction.
- Diogo V. Andrade, Mauricio G. C. Resende and Renato F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012) 525-547: the swap-based local search that the search program's first phase follows in simplified form.
- Benjamin Meadows (search, checking and packaging).
