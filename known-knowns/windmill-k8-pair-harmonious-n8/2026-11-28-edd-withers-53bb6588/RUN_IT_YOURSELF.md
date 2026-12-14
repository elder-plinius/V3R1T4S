# RUN_IT_YOURSELF.md

All commands assume a fresh shell opened in this folder (the package root).
Python 3 standard library only: no network, no installs, no package writes.
Nothing below modifies the package; python3 -B prevents bytecode caches.

## One-command check

    sh verify-it-yourself/run_checks.sh

Expected output: the object and checker sha256 confirmation lines, then the
strict gate lines (SCHEMA OK object/results.json, value mismatches: [],
STRICT OVERALL PASS). Expected last line: PASS, exit code 0. Rough time on a
2026 laptop: about 15 seconds (the n=8 recomputation dominates; 12.5-14 s in
the prior reviewer receipts). The real captured output is in
verify-it-yourself/RECEIPTS.md.

## Recompute only (no manifest hash checks)

    python3 -B verify-it-yourself/strict_verify.py object/results.json

Expected last lines: value mismatches: [] and STRICT OVERALL PASS, exit 0.
Exit 1 on a value mismatch, exit 2 on a schema mismatch. The values are
recomputed from the definition, so a corrupted object is rejected even if
SHA256SUMS were refreshed to match it.

## Gate the packaged object against a full recomputation

    python3 -B verify-it-yourself/strict_verify.py object/results.json

Expected: JSON lines for mode, expected, actual, timing and mismatches (an
empty mismatches list), then OVERALL PASS, exit 0.

## Rebuild the finding code (C++17 compiler needed; NOT needed for the checks above)

    clang++ -O2 -std=c++17 how-we-built-it/complement.cpp -o complement
    ./complement 4
    ./complement 5
    ./complement 6
    ./complement 8

Expected real outputs (verbatim workspace run logs, reproduced in
how-we-built-it/COMMANDS.md):

    {"n":4,"verdict":"FOUND","blade_count":120,"X":[2,3,4],"Y":[1,9,11]}
    {"n":5,"verdict":"EXHAUSTIVE_NONE","blade_count":1460,"complement_pairs_directed":0,"nodes":2301,"seconds":0.00041325}
    {"n":6,"verdict":"EXHAUSTIVE_NONE","blade_count":13608,"complement_pairs_directed":0,"nodes":27923,"seconds":0.00433313}
    {"n":8,"verdict":"EXHAUSTIVE_NONE","blade_count":449472,"complement_pairs_directed":0,"nodes":3854265,"seconds":0.292095}

## About the object file

object/results.json is the canonical expected results object (copied
byte-identical from the workspace artifact expected-valid.json; its sha256 is
recorded in SHA256SUMS). There is no separate generator script that emits this
JSON file; "rebuilding the object" means re-deriving its numbers from the
definition and gating against it, which is exactly what the commands above do.

## Optional complete unpruned check

Compile `c++ -O2 -std=c++17 how-we-built-it/unpruned.cpp -o /your/scratch/unpruned`, then run `/your/scratch/unpruned /your/scratch/table.txt`. This emits449472 rows after visiting202927725 combinations. Expected table SHA256: ecf995f035a2dc296ebd78f2702847d71fd56b2432d07735de26f3e677911bf6. Executables/table are scratch outputs, not package files. Historical reviewer references to indep.py, indep.cpp, CLAIM.md and prior session logs are not included and are not default reproduction dependencies. Invoke strict_verify.py with the explicit packaged object path; its original no-argument expected-valid.json path is not the supported package entry.

Only run_checks.sh and strict_verify.py are supported object-validation entry points. The preserved checker.py --expected-file mode does not reject duplicate keys; do not use it to validate external JSON. Remaining low-severity limits: extreme JSON nesting may print a traceback; optional unpruned output errors are not reliably reported, so verify the emitted file and hash. No exposed service or untrusted remote input processing is provided.
