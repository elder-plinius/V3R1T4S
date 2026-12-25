# Diagonal Latin squares (Vatutin's proving lists): an order-21 diagonal Latin square with 7 intercalates (live bound A307163(21) <= 11)

## What

Claimed scope (one cell only):

> object/A307163_n21.txt is a diagonal Latin square of order 21 with 7 intercalates, so A307163(21) <= 7, which strictly improves the bound A307163(21) <= 11 given by the live OEIS A307163 comment, by the OEIS proving list a307163_4.txt and by Eduard I. Vatutin's live proving list (updated Nov 14 2026), as re-fetched on 2026-12-25 at 15:47:08Z-15:47:10Z.

Status: PROMISING, single-context, unpanelled. The three-skeptic panel (panel/reproduce.md, panel/novelty.md, panel/criterion.md) and the honesty gate (panel/gate.md) have not been run; panel/ is left empty for them. Nothing here is confirmed.

A diagonal Latin square is a Latin square whose main diagonal and anti-diagonal are both transversals. An intercalate is a 2 x 2 Latin subsquare. OEIS A307163(n) is the minimum number of intercalates in a diagonal Latin square of order n.

- Object: object/A307163_n21.txt, 21 rows of 21 symbols from 0 to 20, separated by spaces (sha256 89495f43815acdc2f4b1aa6d79f5366192e7dd914d3b946ac948d025a93bded8).
- Count: 7 intercalates, agreed by two independently written verifiers: verify-it-yourself/verify_dls_intercalates.c enumerates row pairs and column pairs, and verify-it-yourself/verify_dls_intercalates.py uses the symbol-position definition over row pairs and symbol pairs. Both also check the exact 21 x 21 shape, the symbol range, and that every row, every column, the main diagonal and the anti-diagonal are permutations of 0..20.
- Baseline: the square posted under "n=21, a(21)<=11" in Vatutin's live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) is recounted by both verifiers as a diagonal Latin square with 11 intercalates (how-we-built-it/controls/vatutin_proving_list_n21_11.txt, sha256 3bd5c4690811f2c0fac59fed8c942043e3f49d98b2e9fe1d0fd4b4ac30b09fdc).
- Comparison: 7 < 11, an improvement of 4.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: a randomized local search in C (how-we-built-it/ls_dls_search.c) that keeps the square a diagonal Latin square and moves by cycle switches on rows, columns and symbols, scored by the intercalate count. For n = 21 the recorded runs were seed 2108 (start 11, best 7, reached through 10 at iteration 274973, 8 at iteration 277477 and 7 at iteration 277805), seed 2115 from the same start square (start 11, best 8) and seed 2122 from the 7-intercalate square (start 7, best 7). The start square of seeds 2108 and 2115 is the square posted under "n=21, a(21)<=11" in Vatutin's proving list, a diagonal Latin square with 11 intercalates. The seed-2108 output is object/A307163_n21.txt. Rerunning seed 2108 from that posted square with the recorded 12-second limit reproduced object/A307163_n21.txt byte for byte, with the same improvement iterations as the recorded log (how-we-built-it/logs/rerun_seed2108_12s_from_vatutin11.txt). A 45-second rerun went on past the recorded stopping point and found "new best 6 at iter 10711845" (rerun_seed2108_45s_from_vatutin11.txt); that 6-intercalate square is a different object and is not claimed in this package. The stopping point depends on wall-clock speed, see how-we-built-it/BUILD.md. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh into a temporary folder, has both verifiers accept the object with 7 intercalates and 7 < 11, confirms that Vatutin's live baseline n = 21 square has 11 intercalates, and runs tightened negative controls on both verifiers: (a) a row Latin violation that breaks only rows, (b) a column Latin violation that breaks only columns, (c) a main-diagonal violation that keeps the square Latin and the anti-diagonal intact, (d) an anti-diagonal violation that keeps the square Latin and the main diagonal intact, (e) Vatutin's live baseline square (11 intercalates) checked against --expect 7, the object against --bar 7, and (f) an out-of-range symbol and a wrong dimension. Every copy into the temporary folder is checked with cmp before and after the mutations, and each rejection must exit with status 1 and print that checker's exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Eduard I. Vatutin, live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) | n=21, a(21)<= | 11 | 7 | 2026-12-25T15:47:10Z |
| OEIS A307163 comment (revision #77, Jan 05 2026) | a(21) <= | 11 | 7 | 2026-12-25T15:47:09Z |
| OEIS A307163/a307163_4.txt (proving list, best known examples; last modified Oct 05 2025) | n=21, a(21)<= | 11 | 7 | 2026-12-25T15:47:09Z |

URLs: https://evatutin.narod.ru/A307163_proving_list.txt , https://oeis.org/A307163 , https://oeis.org/search?q=id:A307163&fmt=text , https://oeis.org/A307163/a307163_4.txt , https://oeis.org/history?seq=A307163 . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of A307163(21) and no lower bound.
- No claim that 7 is the best value this search method can reach; the local search is heuristic.
- No other cell of A307163 and no cell of A287645, A287647, A287648 or A357514 is claimed in this package; one object or table cell per claim. This package contains one object and claims only A307163(21) <= 7.
- Nothing beyond the claimed scope quoted under "## What"; this package is unpanelled.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Eduard I. Vatutin, author of OEIS A307163 and of its proving lists, including the order-21 diagonal Latin square with 11 intercalates (Apr 13 2024, announced at https://vk.com/wall162891802_2745) posted in his live proving list https://evatutin.narod.ru/A307163_proving_list.txt, which is the bound compared against and the starting point of the search.
- The OEIS Foundation and the OEIS editors, for the sequence entry and its history: https://oeis.org/A307163 , https://oeis.org/history?seq=A307163
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).

## Three-Skeptic Panel Verdict

All three independent skeptics (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) passed on 2026-12-25 and `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

**Confirmed scope (verbatim from `panel/criterion.md` and `panel/gate.md`):**

> Main win, one cell only: object/A307163_n21.txt is a diagonal Latin square of order 21 with 7 intercalates, so A307163(21) <= 7, which strictly improves the live best upper bound A307163(21) <= 11 given by the OEIS A307163 comment, the OEIS proving list a307163_4.txt and Eduard I. Vatutin's live proving list (all re-fetched by this skeptic on 2026-12-25 at 15:55:51Z-15:55:53Z); this is not an exact value or lower bound for A307163(21), and no other cell is claimed.
