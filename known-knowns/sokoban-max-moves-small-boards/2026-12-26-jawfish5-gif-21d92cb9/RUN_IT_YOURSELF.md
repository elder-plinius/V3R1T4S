# Run it yourself

All commands start in this folder (`2026-12-26-jawfish5-gif-21d92cb9`), in a fresh shell. You need a POSIX shell, coreutils (`sha256sum`, `cmp`, `diff`), Python 3.8 or later (standard library only) and g++ with C++17.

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

Expected: each prints one line starting `ACCEPT: boxes=1 spaces=28 enclosed=yes optimal_moves=92 solution_moves=92` and exits 0. A rejected input exits 1 and prints a line starting `REJECT:`; a usage error exits 2.

## 4. The object

`object/board.sok` is the level, sha256 `21d92cb91bfb9b2469d7a986bb8cff6ade58cfeb3196eca13b0ab603199fba0c`. `object/solution.txt` is the 92-move solution. The board was found by the search in `how-we-built-it/`; the checks above do not depend on that search, because both verifiers recompute the minimum from scratch.
