# Run it yourself

All commands start in this folder (`2026-12-26-jawfish5-gif-8f2204f0`), in a fresh shell. You need a POSIX shell, coreutils (`sha256sum`, `cmp`, `diff`), Python 3.8 or later (standard library only) and g++ with C++17.

## 1. Check the package hashes

```sh
sha256sum -c SHA256SUMS
```

Expected: every line ends with `OK`.

## 2. Run all checks

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. See `verify-it-yourself/RECEIPTS.md` for the recorded output.

## 3. Run each verifier directly

```sh
mkdir -p build-check
g++ -O2 -Wall -Wextra -std=c++17 verify-it-yourself/verify_bfs.cpp -o build-check/verify_bfs
build-check/verify_bfs object/board.sok object/solution.txt object/claim.txt; echo "exit $?"
python3 verify-it-yourself/verify_bfs.py object/board.sok object/solution.txt object/claim.txt; echo "exit $?"
python3 -O verify-it-yourself/verify_bfs.py object/board.sok object/solution.txt object/claim.txt; echo "exit $?"
rm -rf build-check
```

Expected: each prints one line starting `ACCEPT: boxes=2 spaces=26 enclosed=yes optimal_moves=155 solution_moves=155` and exits 0. A rejected input exits 1 and prints a line starting `REJECT:`; a usage error exits 2.

## 4. The object

`object/board.sok` is the level, sha256 `8f2204f00bbf3f7ec93b350cc254dadae0c6821098a146e03f9200d9ac0017de`. `object/solution.txt` is the 155-move solution. The board was found by the search in `how-we-built-it/`; the checks above do not depend on that search, because both verifiers recompute the minimum from scratch.
