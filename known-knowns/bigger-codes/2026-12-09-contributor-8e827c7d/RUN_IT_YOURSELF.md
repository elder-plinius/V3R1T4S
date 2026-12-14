# Recheck A(27,6,9)

From this package directory run `sh verify-it-yourself/run_checks.sh`; the expected last line is `PASS`. The checker validates count, hexadecimal syntax, range, weight, distinctness, and uniqueness of every seven-subset of occupied positions. Two weight-nine words sharing seven positions would have Hamming distance at most four.

To attempt another construction, follow `how-we-built-it/COMMANDS.md`. The original search took about two hours, 12 CPU workers, and about 100 GiB RAM; the result of a new timed run may differ.
