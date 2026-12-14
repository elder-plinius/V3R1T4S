# How the object was built (commands relative to this folder)

Search (deterministic for a given seed; needs g++):

```sh
g++ -O2 -o sa2 sa2.cpp
./sa2 11 12 40000000 4 0.12 0.004 0.15 0.03 r11.txt  # fourth RESTART line: 1883, the word in word.txt
```

On the machine where the object was found (x86-64 Linux, g++ 13.3) a replay of these commands
from these sources gave the word in `word.txt` again. Acceptance decisions compare floating
point numbers, so another compiler or processor may take a different path; the result is then
another instance, to be counted with `verify-it-yourself/`.

Replay in the first kit run (2026-12-14, x86-64 Windows, clang 22.1.8 as shipped with the Python
package ziglang, target x86_64-windows-gnu): the source includes the GCC-only header
`<bits/stdc++.h>`, so the stand-in `shim/bits/stdc++.h` was put on the include path and
`sa2.cpp` itself was left unchanged:

```sh
python -m ziglang c++ -O2 -I shim -o sa2.exe sa2.cpp
./sa2.exe 11 12 40000000 4 0.12 0.004 0.15 0.03 r11.txt  # 12 minutes
sh compare_words.sh r11.txt word.txt .                   # last line: SAME WORD
```

The four RESTART lines had the counts 1838, 1838, 1854, 1883, and the word of the fourth is
identical to `word.txt` (records/first_run/replay_log.txt, records/first_run/r11.txt,
records/first_run/compare_words.txt). The search program starts from random words; it reads an
instance only if a tenth argument names a seed file, and these commands have nine.

From the word to the object (the data lines of `object/object.prefs`; the first output line
is n):

```sh
python3 ops2inst.py "$(sed -n 2p word.txt)" 11
```

The word is a sequence of rotations: the men are wires, the women tokens, token i starts on
wire i, and `(a,b,...)` passes the tokens around cyclically (man a takes the woman held by
man b, and so on). Each man ranks the women in the order in which they reach him, each woman
ranks the men she reaches in reverse order, and the unused rest of every list is filled in
ascending order. The object has exactly one rotation per operation of the word.

Is the object a composition? `python3 -B how-we-built-it/composition_tests.py object/object.prefs`
(run from the package folder, or better from a copy of it, so that no stray file ends up next
to the listed ones) tests the stable pairs for the pattern of a direct sum and of a doubling;
both are absent. The kit runs wrote their own test for the direct sum
(`verify-it-yourself/blocks_and_lists.py`, pattern B1) and found it absent. 11 is prime, so a
lexicographic product with two factors larger than 1 cannot have this order.

`PREREG_first_run.md` and `PREREG.md` in this folder are the pre-registrations of the first and of the second
kit run. Neither pre-registers the discovery: the object was found in a free-form session before any run, and
both files say so. Each freezes the criterion, the checkers and the thresholds by which its run then judged
the object, and says what was known when it was written and what was not. The first names 1790 as the value
to beat, which was wrong (see HOW_WE_FOUND_IT.md); the second names 1854 and was written with the first run's
results and its panel's findings known. `first-run-panel/` holds the first panel's three files and the gate
that ended that run unconfirmed.

## The constructions of Thurber (2002), as evaluated for the bar

Programs: verify-it-yourself/thurber/. The library tlib.py, validate_B.py, search_comp.py, represent_E.py and
represent_fill.py were written by a subagent from the paper on 2026-11-28 (for the cells n = 10 and n = 15);
poster_instances.py in the kit run of 2026-11-29; fixed_constructions_11.py, edits_11.py and h1h2_11.py in the
first run on this cell, zenodo_11.py and convert_zenodo.py in the second. Output of the second run: records/
in this folder; records of the first run that were not repeated: records/first_run/. Readings taken where the paper is ambiguous:

- The reading of a pseudo-Latin matrix is Definition 1 of the paper: each man ranks the women by increasing
  entry of his row, each woman ranks the men by decreasing entry of her column.
- H(5), 6cross, H(7) and the matrices H1 = H2 are those of Appendix B and of the figures. The permutation
  "(1,4,2,7,5,3,6)" given for H(7) is applied to the rows ("old line i goes to position p_i"): of all 5040 row
  permutations it is the only one that gives the 25011 of Table 3 for G(8) x H(7), and no column permutation does.
  For H(5), H1 is H(5) with columns 1 and 3 exchanged; with it 6cross x H(5) has the 1231 of Table 3 for n = 11.
- "10cross" is built by the cross rule that section 7 states for 6cross. The matrix DS(5) of section 10 has the
  same 1000 stable matchings, but DS(5) x G(8) has 290402 where Table 3 has 456300 for 10cross x G(8); the cross
  reading gives 456300. At order 11 both readings give 1042 with G(1).
- In the composition X x H(k) of section 7 the first constant is max(max X, max H(k)), as Fig. 11 shows.
- For the layout of Theorem 2 the paper does not say which rows or columns a partial copy takes; the first
  ones are taken.
- For published instances that are not pseudo-Latin, the same layout is applied to the preference orders; on
  the eleven pseudo-Latin compositions of the validation this gives the same instances as the numeric rule.
- The paper derives H1 and H2 from H(k) by permuting rows or columns. fixed_constructions_11.py reports the
  count with the H1 = H2 of the paper and the best over all row permutations and over all column permutations
  with H1 = H2 (largest 1253). h1h2_11.py lets H1 and H2 differ, each any row x column permutation of H(k):
  exhaustive for corners of order 4 (largest 1256), alternating scans from random starts for corners of order
  5 (a search; largest 1328). zenodo_11.py does every pair for the corner G(2). That H2 may differ from H1 was
  pointed out by the CRITERION skeptic of the first run, who found the 1328 first.

With these readings validate_B.py reproduces h(1..23), 6472, 6720, 20176, 456300, 3419680, 3506880 and I(2..16) of
Table 3.

## The instances of the 2025 poster

The poster prints the rule of its instances as two tables with an example for n = 5; poster_instances.py quotes
the rule in its docstring and rebuilds the instances. The screenshot does not say whether a row of a table is
a preference list or a row of ranks; of the four readings tried, the two that take the men's rows as ranks
give 16, 81, 388, 1790, 8048, 35525 for n = 5, 7, ..., 15, the values of the poster's formula
2*A065982(k) - A001791(k), and the two that take them as lists do not (records/poster_instances.txt).

## The instances of Zenodo record 24671970 (T. Atashbar)

The record's files number agents from 0 and print, for each instance, the word of exchanges it comes from and
the rule that turns the word into lists (tools/rebuild_from_word.py of that package: an event is carried out
only if no man receives a woman he has held before). convert_zenodo.py converts an instance file into the
layout used here and writes the word; zenodo_11.py implements the printed rule again, checks that it rebuilds
the published lists from the published word (and the object from the object's word), and then counts every
single-event edit of the published word, every one-move and two-move transposition edit of the published
lists, and the compositions of the order-9 and order-10 instances into order 11 (records/zenodo_word.txt,
zenodo_lists.txt, zenodo_compose.txt). Nothing from that package is executed, and nothing of it is copied here.
