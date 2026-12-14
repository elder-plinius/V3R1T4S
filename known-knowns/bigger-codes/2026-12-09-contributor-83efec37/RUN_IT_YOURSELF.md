# Recheck A(24,4,5)

From this package directory, run `sh verify-it-yourself/run_checks.sh`; its last line must be `PASS`. The checker parses each hexadecimal word, checks count, distinctness, range, weight, and every (4)-subset of occupied positions. Two words sharing such a subset would have Hamming distance below 4. To rebuild a candidate, see `how-we-built-it/COMMANDS.md`; the wall-clock search may produce a different code.
