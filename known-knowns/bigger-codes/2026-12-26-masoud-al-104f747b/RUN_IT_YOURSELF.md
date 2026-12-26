# Verify the result

From the package root with Python 3.10 or newer, run `sh verify-it-yourself/run_checks.sh`.
Expected last line: `PASS`. The archived witness requires no external data.
The original file can be reconstructed by prepending the line `$BASE=16` to object/code.txt.

For an optional stochastic search replay see [COMMANDS.md](how-we-built-it/COMMANDS.md).
