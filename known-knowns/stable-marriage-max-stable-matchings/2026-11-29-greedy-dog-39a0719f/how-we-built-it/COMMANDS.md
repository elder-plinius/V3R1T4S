# How the object was built (commands relative to this folder)

Search (deterministic for a given seed; needs g++):

```sh
g++ -O2 -o sa2 sa2.cpp
./sa2 10 11 30000000 1 0.12 0.004 0.15 0.03 r10.txt  # RESTART line: 1008, the word in word.txt
```

On the machine where the object was found (x86-64 Linux, g++ 13.3) a replay of these commands
from these sources gave the word in `word.txt` again. Acceptance decisions compare floating
point numbers, so another compiler or processor may take a different path; the result is then
another instance, to be counted with `verify-it-yourself/`.

Replay in the kit run (2026-11-28, x86-64 Windows, clang 22.1.8 as shipped with the Python
package ziglang 0.17.1, target x86_64-windows-gnu, libc++): the source includes the GCC-only
header `<bits/stdc++.h>`, so the stand-in `shim/bits/stdc++.h` was put on the include path and
`sa2.cpp` itself was left unchanged:

```sh
python -m ziglang c++ -O2 -I shim -o sa2.exe sa2.cpp
./sa2.exe 10 11 30000000 1 0.12 0.004 0.15 0.03 r10.txt  # 74 seconds; the same RESTART line
```

The word that came out is identical to `word.txt`; builds at -O0, -O1 and -O3 gave it as well.

From the word to the object (the data lines of `object/object.prefs`; the first output line
is n):

```sh
python3 ops2inst.py "$(sed -n 2p word.txt)" 10
```

The word is a sequence of rotations: the men are wires, the women tokens, token i starts on
wire i, and `(a,b,...)` passes the tokens around cyclically (man a takes the woman held by
man b, and so on). Each man ranks the women in the order in which they reach him, each woman
ranks the men she reaches in reverse order, and the unused rest of every list is filled in
ascending order. The object has exactly one rotation per operation of the word.

Is the object a composition? `python3 -B how-we-built-it/composition_tests.py object/object.prefs`
(run from the package folder, or better from a copy of it, so that no stray file ends up next
to the listed ones) tests the stable pairs for the pattern of a direct sum and of a doubling;
both are absent. The kit run wrote its own tests for the same question
(`verify-it-yourself/blocks_and_lists.py`, patterns B1, B2a, B2b), validated them on 24
products built for the purpose, and found all three absent.

`PREREG_first_run.md` and `PREREG.md` in this folder are the pre-registrations of the first and of the second
kit run. Neither pre-registers the discovery: the object was found in a free-form session before any run, and
both files say so. Each freezes the criterion, the checkers and the thresholds by which its run then judged the
object. The second was written with the outcome of the first run and the results of the evaluation below
already known, and says that too.

## The constructions of Thurber (2002), as evaluated for the bar

Programs: verify-it-yourself/thurber/ (written by a subagent from the paper between the two runs). Output of
the second run: records/ in this folder. Readings taken where the paper is ambiguous:

- The reading of a pseudo-Latin matrix is Definition 1 of the paper: each man ranks the women by increasing
  entry of his row, each woman ranks the men by decreasing entry of her column.
- H(5), 6cross, H(7) and the matrices H1 = H2 are those of Appendix B and of the figures. The permutation
  "(1,4,2,7,5,3,6)" given for H(7) is applied to the rows ("old line i goes to position p_i"): of all 5040 row
  permutations it is the only one that gives the 25011 of Table 3 for G(8) x H(7), and no column permutation does.
- "10cross" is built by the cross rule that section 7 states for 6cross. The matrix DS(5) of section 10 has the
  same 1000 stable matchings, but DS(5) x G(8) has 290402 where Table 3 has 456300 for 10cross x G(8); the cross
  reading gives 456300.
- In the composition X x H(k) of section 7 the first constant is max(max X, max H(k)), as Fig. 11 shows.
- For the layout of Theorem 2 the paper does not say which rows or columns a partial copy takes; the first
  ones are taken.
- For published instances that are not pseudo-Latin, the same layout is applied to the preference orders; on
  the eleven pseudo-Latin compositions of the validation this gives the same instances as the numeric rule.
- For every composition the count is reported with the H1 of the paper and as the best over all row
  permutations and over all column permutations of H1.

With these readings validate_B.py reproduces h(1..23), 6472, 6720, 20176, 456300, 3419680, 3506880 and I(2..16) of
Table 3.
