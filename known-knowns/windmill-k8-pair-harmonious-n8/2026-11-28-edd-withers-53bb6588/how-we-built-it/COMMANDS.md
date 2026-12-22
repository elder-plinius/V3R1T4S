# COMMANDS.md — exact commands and real outputs (operator history)

## The generator that found the object

Source: complement.cpp originated as the generator supplied to all three role reviewers. After that review it gained an explicit string header and an argument guard. It is no longer byte-identical to that earlier source. Exact old and packaged hashes are in SOURCE-PROVENANCE.json. Frontier re-audit inspected and executed the changed source; role-review conclusions about byte identity apply only to the earlier bytes. References below to controls.json, case*.log and a general PREREG.md are historical evidence not included as separate files. The applicable included preregistration is COMPLEMENT_PREREG.md.

    clang++ -O2 -std=c++17 complement.cpp -o complement
    ./complement 4
    ./complement 5
    ./complement 6
    ./complement 8

Real outputs (verbatim workspace run logs case4.log, case5.log, case6.log,
case8.log):

    {"n":4,"verdict":"FOUND","blade_count":120,"X":[2,3,4],"Y":[1,9,11]}
    {"n":5,"verdict":"EXHAUSTIVE_NONE","blade_count":1460,"complement_pairs_directed":0,"nodes":2301,"seconds":0.00041325}
    {"n":6,"verdict":"EXHAUSTIVE_NONE","blade_count":13608,"complement_pairs_directed":0,"nodes":27923,"seconds":0.00433313}
    {"n":8,"verdict":"EXHAUSTIVE_NONE","blade_count":449472,"complement_pairs_directed":0,"nodes":3854265,"seconds":0.292095}

## Preregistration

The applicable preregistration, COMPLEMENT_PREREG.md, is copied verbatim into
this folder. It was written before execution (its text opens "Before
execution: write a standalone C++ enumerator from the definition") and covers
exactly this complement-table check: enumerate ALL admissible blades without
symmetry reductions, calibrate on n=4 (witness), n=5 and n=6 (none), treat a
completed n=8 NONE as additional evidence only, stay PROMISING. It carries no
date in its own text; its source file's recorded modification time is
2026-11-27 20:39:20 and its sha256 at packaging time is
9e88398df14f2b82c752b6edbfeadf62d3b7ca48dd8a38cf0bfc28e0f4d9aec1. An earlier
draft of this file wrongly stated that no preregistration existed; that
statement was false and is corrected here. A separate preregistration
(PREREG.md, in the same workspace folder) covers the earlier supervised SAT
push, not this object, and is not applicable to this package.

## No-pruning cross-check (operator execution; the CRITERION reviewer treats
its numbers as untrusted supplemental evidence — see panel/criterion.md)

    clang++ -O2 -std=c++17 unpruned.cpp -o unpruned
    ./unpruned table.txt

Real receipt (unpruned-receipt.json, this folder):

    {"combinations_tested": 202927725, "valid_blades": 449472, "seconds": 2.24711, "full_table_equal": true, "expected_combinations": 202927725}

The full 449472-line blade-table export is not included in this package: it is
15,343,675 bytes (about 14.6 MiB), which exceeds the 1 MB per-file limit. Its
sha256 is
ecf995f035a2dc296ebd78f2702847d71fd56b2432d07735de26f3e677911bf6. No public
archive URL has been created for it (gap, explicit).

## Null test

No null_test.md is included: the claim is not an unbroken-cipher or
undeciphered-script category claim. The packaged object is a finite
enumeration with positive and negative controls (n=4 witness; n=5, n=6
exhaustive none), not a statistical benchmark, so no baseline/ record applies.

## Toolchain

C++17 (clang++ -O2) for the generator; Python 3 standard library only for the
independently authored checkers (verify-it-yourself/). No pinned third-party
requirements exist for either.
