# constant-weight-codes: A(28,8,11) >= 3838

## What

The file object/A-28-8-11-3838words.txt (sha256 f3528973...) is a list of 3838 distinct binary words of length 28, each of weight 11, with minimum Hamming distance 8 (so also A(28,8,17) at least 3838 by complement), which exceeds the lower bound 3832 and does not exceed the upper bound 11896 of the A(28,8,11) cell as recorded in RECORD.md from the table fetched at 2026-12-08T02:56:59Z.

In numbers: 3838 binary words of length 28 and weight 11 with minimum Hamming distance 8, against the table's lower bound 3832 (label Cha: Jiang Chang) and upper bound 11896 (label KT: Kim and Toan), a margin of 6 words. This package contains one object only: object/A-28-8-11-3838words.txt (one word per line as 28 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program).

The construction, in words: the start code is the 2688-word code the table hosts as https://aeb.win.tue.nl/codes/cwc/d8/i28.11 (label g, a code with a prescribed automorphism group; the page notes that this code "yielded the entries for (n,w)=(28,11), (27,11)"). how-we-built-it/maxcheck.cpp lists, exactly, every weight-11 word at distance at least 8 from all 2688 words (33348 words), and an iterated local search for a maximum independent set in the conflict graph of those words (random seed 1) chooses 1150 of them that are pairwise at distance at least 8. The object is the 2688 start words plus these 1150. The table's 3832-word code has the same shape: written with the coordinate order reversed, it is the same 2688 words plus 1144 others, and no further word can be added to it. Which free words to take is a heuristic choice; 1150 is not shown to be the most that can be added to i28.11. how-we-built-it/rebuild.sh downloads the start file (pinned by sha256), reruns the program and reproduces the object byte for byte. No symmetry group is claimed for the object.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 7363203 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core; the replay in how-we-built-it/logs/rebuild-run.log took 14.6 CPU seconds in all; the original run recorded no time). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(28,8,11) = A(28,8,17) | 3832 | 11896 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T02:56:59Z |

Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above 3832. Details, including the page's sha256, the extracted cell and the hashes of the start code and of the table's 3832-word code: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 11896.
- Only A(28,8,11) (and its complement cell A(28,8,17)). Cells that follow from this code by shortening are not claimed here.
- Not a new construction method: extending the hosted group code i28.11 by compatible words is how the page says the table's entries for this cell were obtained, and the table's 3832-word code is i28.11 plus 1144 words. What is new is a larger set of compatible words.
- That 1150 is the most words that can be added to i28.11 was not established.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code https://aeb.win.tue.nl/codes/cwc/d8/i28.11, label g; the page names no person for that code, and the file's Last-Modified header is 19 Apr 2010).
- Jiang Chang: the table's lower bound 3832 (label Cha; of the items the page lists under that label, the email to A. E. Brouwer of 2026-11-10 is the one with lower bounds).
- Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467: the upper bound 11896 (label KT).
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- Benjamin Meadows (programs, search, checking and packaging).
