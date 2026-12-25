# Diagonal Latin squares (Vatutin's proving lists): an order-18 diagonal Latin square with 3 intercalates (live bound A307163(18) <= 6)

## What

Claimed scope (one cell only):

> object/A307163_n18.txt is a diagonal Latin square of order 18 with 3 intercalates, so A307163(18) <= 3, which strictly improves the bound A307163(18) <= 6 posted in Eduard I. Vatutin's live proving list (updated Nov 14 2026); the live OEIS A307163 comment and its proving list a307163_4.txt still give the older bound <= 9, as re-fetched on 2026-12-25 at 15:47:08Z-15:47:10Z.

Status: PROMISING, single-context, unpanelled. The three-skeptic panel (panel/reproduce.md, panel/novelty.md, panel/criterion.md) and the honesty gate (panel/gate.md) have not been run; panel/ is left empty for them. Nothing here is confirmed.

A diagonal Latin square is a Latin square whose main diagonal and anti-diagonal are both transversals. An intercalate is a 2 x 2 Latin subsquare. OEIS A307163(n) is the minimum number of intercalates in a diagonal Latin square of order n.

- Object: object/A307163_n18.txt, 18 rows of 18 symbols from 0 to 17, separated by spaces (sha256 d57c747b27ec8c20a1c1178a15cbb57ef032dd569e716bbb61e15460a4e72a79).
- Count: 3 intercalates, agreed by two independently written verifiers: verify-it-yourself/verify_dls_intercalates.c enumerates row pairs and column pairs, and verify-it-yourself/verify_dls_intercalates.py uses the symbol-position definition over row pairs and symbol pairs. Both also check the exact 18 x 18 shape, the symbol range, and that every row, every column, the main diagonal and the anti-diagonal are permutations of 0..17.
- Baseline: the square posted under "n=18, a(18)<=6" in Vatutin's live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) is recounted by both verifiers as a diagonal Latin square with 6 intercalates (how-we-built-it/controls/vatutin_proving_list_n18_6.txt, sha256 2e3fbac14678bfa60ecb64ab8dd7f80f8462e8fd2907cac2c695fe044b95ba53).
- Comparison: 3 < 6, an improvement of 3 on Vatutin's live bound, and 3 < 9, an improvement of 6 on the older OEIS bound.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: a randomized local search in C (how-we-built-it/ls_dls_search.c) that keeps the square a diagonal Latin square and moves by cycle switches on rows, columns and symbols, scored by the intercalate count. For n = 18 the recorded runs were seed 1809 (reported start count 8, best 4), seed 1816 from the OEIS proving-list n = 18 square (start 9, best 4) and seed 1823 from the 4-intercalate square (start 4, best 3, reached at iteration 4309873). The seed-1823 output is object/A307163_n18.txt. The 4-intercalate start square of seed 1823 is kept as how-we-built-it/controls/intermediate_n18_4_seed1809.txt. Rerunning seed 1823 from the saved 4-intercalate intermediate square, with the recorded 12-second limit and again with a 45-second limit, reproduced object/A307163_n18.txt byte for byte, with the same improvement iteration 4309873 as the recorded log (how-we-built-it/logs/rerun_seed1823_12s_from_intermediate4.txt and rerun_seed1823_45s_from_intermediate4.txt). A 3-second rerun stopped after 1213440 iterations, before iteration 4309873, and returned the start square with 4 intercalates (rerun_seed1823_3s_from_intermediate4.txt). The stopping point depends on wall-clock speed, see how-we-built-it/BUILD.md. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh into a temporary folder, has both verifiers accept the object with 3 intercalates and 3 < 6, confirms that Vatutin's live baseline n = 18 square has 6 intercalates, and that the intermediate square (start of the seed-1823 run) has 4, and runs tightened negative controls on both verifiers: (a) a row Latin violation that breaks only rows, (b) a column Latin violation that breaks only columns, (c) a main-diagonal violation that keeps the square Latin and the anti-diagonal intact, (d) an anti-diagonal violation that keeps the square Latin and the main diagonal intact, (e) Vatutin's live baseline square (6 intercalates), the intermediate square (4) against --expect 3 checked against --expect 3, the object against --bar 3, and (f) an out-of-range symbol and a wrong dimension. Every copy into the temporary folder is checked with cmp before and after the mutations, and each rejection must exit with status 1 and print that checker's exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Eduard I. Vatutin, live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) | n=18, a(18)<= | 6 | 3 | 2026-12-25T15:47:10Z |
| OEIS A307163 comment (revision #77, Jan 05 2026) | a(18) <= | 9 | 3 | 2026-12-25T15:47:09Z |
| OEIS A307163/a307163_4.txt (proving list, best known examples; last modified Oct 05 2025) | n=18, a(18)<= | 9 | 3 | 2026-12-25T15:47:09Z |

URLs: https://evatutin.narod.ru/A307163_proving_list.txt , https://oeis.org/A307163 , https://oeis.org/search?q=id:A307163&fmt=text , https://oeis.org/A307163/a307163_4.txt , https://oeis.org/history?seq=A307163 . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of A307163(18) and no lower bound.
- No claim that 3 is the best value this search method can reach; the local search is heuristic.
- No other cell of A307163 and no cell of A287645, A287647, A287648 or A357514 is claimed in this package; one object or table cell per claim. This package contains one object and claims only A307163(18) <= 3.
- Nothing beyond the claimed scope quoted under "## What"; this package is unpanelled.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Eduard I. Vatutin, author of OEIS A307163 and of its proving lists, including the order-18 diagonal Latin square with 6 intercalates (Sep 03 2026, announced at https://vk.ru/wall162891802_3436) posted in his live proving list https://evatutin.narod.ru/A307163_proving_list.txt, which is the bound compared against.
- The OEIS Foundation and the OEIS editors, for the sequence entry and its history: https://oeis.org/A307163 , https://oeis.org/history?seq=A307163
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).

## Three-Skeptic Panel Verdict

All three independent skeptics (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) passed on 2026-12-25 and `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

**Confirmed scope (verbatim from `panel/criterion.md` and `panel/gate.md`):**

> Main win, one cell only: object/A307163_n18.txt is a diagonal Latin square of order 18 with 3 intercalates, so A307163(18) <= 3, which strictly improves the live best upper bound A307163(18) <= 6 in Eduard I. Vatutin's live proving list (the OEIS A307163 comment and a307163_4.txt still give the older <= 9; all re-fetched by this skeptic on 2026-12-25 at 15:55:51Z-15:55:53Z); this is not an exact value or lower bound for A307163(18), and no other cell is claimed.
