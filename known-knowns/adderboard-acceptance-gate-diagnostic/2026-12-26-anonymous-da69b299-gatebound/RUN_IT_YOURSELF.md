# RUN IT YOURSELF

Requirements: any Python 3.8+ interpreter and a POSIX shell (`sh`). No network, no
dependencies outside the standard library, no GPU.

From this package folder:

    sh verify-it-yourself/run_checks.sh

Expected (last line `PASS`, exit status 0):

    witness 9905: 9910/10010 correct, accuracy 99.000999000999, Status: QUALIFIED (threshold: 99%)
    witness 9904: 9909/10010 correct, accuracy 98.99100899100898, Status: NOT QUALIFIED (threshold: 99%)
    PASS

If the last line is `FAIL`, the checker printed the reason on the lines above it.

Rebuild the object from the shipped acceptance script:

    python how-we-built-it/build_witness.py object/gate_verify.py object

The acceptance script itself is the benchmark's own published file; it is shipped here
byte-for-byte (sha256 in `verify-it-yourself/manifest.sha256`) so that the check runs
offline. The upstream source is
<https://raw.githubusercontent.com/anadim/AdderBoard/main/verify.py> (HTTP 200,
2026-12-26T03:15:39Z, sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`).

Runtime: a few seconds. The gate is asked to run 10,010 additions twice.
