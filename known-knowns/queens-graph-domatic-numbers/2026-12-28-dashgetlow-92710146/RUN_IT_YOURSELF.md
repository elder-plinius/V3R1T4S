# Reproduce the result

From the package root, use Python 3.9 or later with assertions enabled and a C++17 compiler supporting the GCC or Clang bit operations. No downloads or saved catalogue are required. The geometric check validates the partition, checks the exact grid digest in INDEX.csv and independently enumerates the small dominating sets to verify the upper bound.

```sh
sh verify-it-yourself/run_checks.sh
```

For solver verification, supply paths to CaDiCaL 2.1.3 and DRAT-trim. This command regenerates both catalogues and all four CNFs, compares their hashes, checks both models, and verifies both stored and fresh certificates. The helper fixes the iteration order for the 76 geometric lines in a temporary copy of B, after checking the line set. This keeps proof variable numbers reproducible across Python versions. Original generators are included unchanged.

```sh
python3 -B how-we-built-it/replay.py "$(command -v cadical)" "$(command -v drat-trim)"
```

Rebuild the witness in a new temporary directory and compare every byte with the submitted grid.

```sh
sh how-we-built-it/rebuild.sh
```

Each command ends with PASS. See [local output](verify-it-yourself/RECEIPTS.md). The four CNFs are regenerated locally from the supplied source because their individual sizes exceed the project file limit. Checksums are in how-we-built-it/cnf.sha256. The two small proof files are included. Reviewer reports refer to the original local claim. Selected independent review scripts and logs are archived for inspection. They may require those local inputs, including third-party snapshots that are excluded here. The three commands above have no dependency on the reviewer directories.
