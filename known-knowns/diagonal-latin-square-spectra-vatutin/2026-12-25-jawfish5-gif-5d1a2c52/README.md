# Diagonal Latin squares (Vatutin's proving lists): an order-16 diagonal Latin square with 1 intercalate (live bound A307163(16) <= 2)

## What

Claimed scope (one cell only):

> object/A307163_n16.txt is a diagonal Latin square of order 16 with 1 intercalate, so A307163(16) <= 1, which strictly improves the bound A307163(16) <= 2 given by the live OEIS A307163 comment, by the OEIS proving list a307163_4.txt and by Eduard I. Vatutin's live proving list (updated Nov 14 2026), as re-fetched on 2026-12-25 at 15:47:08Z-15:47:10Z.

Status: PROMISING, single-context, unpanelled. The three-skeptic panel (panel/reproduce.md, panel/novelty.md, panel/criterion.md) and the honesty gate (panel/gate.md) have not been run; panel/ is left empty for them. Nothing here is confirmed.

A diagonal Latin square is a Latin square whose main diagonal and anti-diagonal are both transversals. An intercalate is a 2 x 2 Latin subsquare. OEIS A307163(n) is the minimum number of intercalates in a diagonal Latin square of order n.

- Object: object/A307163_n16.txt, 16 rows of 16 symbols from 0 to 15, separated by spaces (sha256 5d1a2c52c4fe5752385d5ce95f9bb943120cdb6291d869f6795cc7c739ff06b6).
- Count: 1 intercalate, agreed by two independently written verifiers: verify-it-yourself/verify_dls_intercalates.c enumerates row pairs and column pairs, and verify-it-yourself/verify_dls_intercalates.py uses the symbol-position definition over row pairs and symbol pairs. Both also check the exact 16 x 16 shape, the symbol range, and that every row, every column, the main diagonal and the anti-diagonal are permutations of 0..15.
- Baseline: the square posted under "n=16, a(16)<=2" in Vatutin's live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) is recounted by both verifiers as a diagonal Latin square with 2 intercalates (how-we-built-it/controls/vatutin_proving_list_n16_2.txt, sha256 1bf9fafb74783d715053f2f4fb39d5fb72b837ae5f6b15f2cab7d061dd3ab55b).
- Comparison: 1 < 2, an improvement of 1.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: a randomized local search in C (how-we-built-it/ls_dls_search.c) that keeps the square a diagonal Latin square and moves by cycle switches on rows, columns and symbols, scored by the intercalate count. For n = 16 the recorded runs were seed 1608 (start 2, best 2), seed 1615 from the same start square (start 2, best 1, reached at iteration 1818400) and seed 1622 from the 1-intercalate square (start 1, best 1). The start square of seeds 1608 and 1615 is the square posted under "n=16, a(16)<=2" in Vatutin's proving list, a diagonal Latin square with 2 intercalates. The seed-1615 output is object/A307163_n16.txt. Rerunning seed 1615 from that posted square, with the recorded 12-second limit and again with a 45-second limit, reproduced object/A307163_n16.txt byte for byte (how-we-built-it/logs/rerun_seed1615_12s_from_vatutin2.txt and rerun_seed1615_45s_from_vatutin2.txt). A 2-second rerun stopped after 1133568 iterations, before iteration 1818400, and returned the start square with 2 intercalates (rerun_seed1615_2s_from_vatutin2.txt). The stopping point depends on wall-clock speed, see how-we-built-it/BUILD.md. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh into a temporary folder, has both verifiers accept the object with 1 intercalate and 1 < 2, confirms that Vatutin's live baseline n = 16 square has 2 intercalates, and runs tightened negative controls on both verifiers: (a) a row Latin violation that breaks only rows, (b) a column Latin violation that breaks only columns, (c) a main-diagonal violation that keeps the square Latin and the anti-diagonal intact, (d) an anti-diagonal violation that keeps the square Latin and the main diagonal intact, (e) Vatutin's live baseline square (2 intercalates) checked against --expect 1, the object against --bar 1, and (f) an out-of-range symbol and a wrong dimension. Every copy into the temporary folder is checked with cmp before and after the mutations, and each rejection must exit with status 1 and print that checker's exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Eduard I. Vatutin, live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026) | n=16, a(16)<= | 2 | 1 | 2026-12-25T15:47:10Z |
| OEIS A307163 comment (revision #77, Jan 05 2026) | a(16) <= | 2 | 1 | 2026-12-25T15:47:09Z |
| OEIS A307163/a307163_4.txt (proving list, best known examples; last modified Oct 05 2025) | n=16, a(16)<= | 2 | 1 | 2026-12-25T15:47:09Z |

URLs: https://evatutin.narod.ru/A307163_proving_list.txt , https://oeis.org/A307163 , https://oeis.org/search?q=id:A307163&fmt=text , https://oeis.org/A307163/a307163_4.txt , https://oeis.org/history?seq=A307163 . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of A307163(16) and no lower bound.
- No claim that 1 is the best value this search method can reach; the local search is heuristic.
- No other cell of A307163 and no cell of A287645, A287647, A287648 or A357514 is claimed in this package; one object or table cell per claim. This package contains one object and claims only A307163(16) <= 1.
- Nothing beyond the claimed scope quoted under "## What"; this package is unpanelled.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Eduard I. Vatutin, author of OEIS A307163 and of its proving lists, including the order-16 diagonal Latin square with 2 intercalates (Jan 21 2025, announced at https://vk.com/wall162891802_2930) posted in his live proving list https://evatutin.narod.ru/A307163_proving_list.txt, which is the bound compared against and the starting point of the search.
- The OEIS Foundation and the OEIS editors, for the sequence entry and its history: https://oeis.org/A307163 , https://oeis.org/history?seq=A307163
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).

## Three-Skeptic Panel Verdict

All three independent skeptics (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) passed on 2026-12-25 and `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

**Confirmed scope (verbatim from `panel/criterion.md` and `panel/gate.md`):**

> Main win, one cell only: object/A307163_n16.txt is a diagonal Latin square of order 16 with 1 intercalate, so A307163(16) <= 1, which strictly improves the live best upper bound A307163(16) <= 2 given by the OEIS A307163 comment, the OEIS proving list a307163_4.txt and Eduard I. Vatutin's live proving list (all re-fetched by this skeptic on 2026-12-25 at 15:55:51Z-15:55:53Z); this is not an exact value or lower bound for A307163(16), and no other cell is claimed.
