# Check it yourself

From this package folder (standard-library Python 3.8 or newer only; about one second):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`.

The script runs three exact integer checkers on both certificates in `object/`:
`verify-it-yourself/qubit_check.py` (written independently for this claim from the LP definition),
`verify-it-yourself/check_cert.py`, and `verify-it-yourself/check2_recurrence.py`; then it runs
`verify-it-yourself/propagation_check.py`, which checks the recorded live cell value, the
propagation closure 34, and that 33 is strictly below it.

Individual checks:

    python3 -I verify-it-yourself/qubit_check.py object/cert_102_4_34_sh.json
    python3 -I verify-it-yourself/qubit_check.py object/cert_102_4_35_sh.json
    python3 -I verify-it-yourself/propagation_check.py

Expected first lines:

    VERIFIED [[102,4,34]] shadow=True value_positive=True max_col=<=0 multipliers=68
    VERIFIED [[102,4,35]] shadow=True value_positive=True max_col=<=0 multipliers=68

Recomputing from the public table (one honest fetch each, not included here):

- Full qubit table: https://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256
  (sha256 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6 at fetch 2026-12-23T15:16:43Z).
- Cell page: https://codetables.de/QECC.php?q=4&n=102&k=4
  (sha256 501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162 at fetch 2026-12-23T15:26:34Z);
  it displays "Bounds on [[102,4]] lower bound: 20 upper bound: 35".
- `how-we-built-it/parse_table.py` parses the saved full table; `how-we-built-it/propagate.py`
  computes the live-only closure 34 and includes the known-knowns claimed values via the closure in
  `the-record-we-beat/table_extract.json`.
