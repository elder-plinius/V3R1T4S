# Check a fresh writable copy

Use a POSIX shell in this directory with `mktemp`, Python 3 (standard library only) and g++ (C++17). The test system used Python 3.14.9 and g++ 13.3.0. No package installations or web access. Keep assertions enabled. Optional integrity check with GNU coreutils: `sha256sum -c SHA256SUMS` (all OK).

    sh verify-it-yourself/run_checks.sh

Expected, exit 0:

    PASS A k=4 r=12 points=41 lines=123 pairs=738 opposites=41 distinct=35
    PASS B n=41 b=123 degree=12 width=4 missing_pairs=82 opposite_lines=35
    PASS

Checker A counts unordered pairs and tests each missing set for line membership. Checker B tests line intersections and uses the point-to-line incidence vectors to find the four noncollinear points and their unique common line. The object file, not a digest, supplies all mathematical input. A failed condition gives `FAIL` with nonzero exit status.

## Reconstruct or audit the same file

    python3 -B how-we-built-it/rebuild.py compact
    python3 -B how-we-built-it/rebuild.py cover
    python3 -B how-we-built-it/rebuild.py from-seed
    python3 -B how-we-built-it/orbits.py how-we-built-it/bases.txt object/lines.txt

The first three compare bytes before printing `MATCH`, the mode, `bytes 1356 sha256 00692aa37d9c470a8e3a0bd23e1bd8e1c2b021d3dc54db28bcc5c7e8ecf984f2`. The last prints the table in `how-we-built-it/PAIR_PROOF.md` and ends in `PASS`. Full outputs are in `verify-it-yourself/RECEIPTS.md`.

`compact` expands `bases.txt` directly with no search. `cover` recompiles the original orbit search and uses `core.txt`. `from-seed` first rebuilds the same core with the Python shuffle, which can depend on the Python version. The saved core is authoritative. Both search modes need GNU C++ headers and unsigned 128-bit integer support. All modes use a temporary subdirectory; none overwrites the certificate. The original search calls are detailed in `how-we-built-it/COMMANDS.md`.
