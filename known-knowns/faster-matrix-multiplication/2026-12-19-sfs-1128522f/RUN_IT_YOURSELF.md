# Verify the integer program

Start in the folder containing `INDEX.csv`. Python 3.11 or later and a POSIX shell suffice for the proof. The evidence for the public comparison is a [dated source record](the-record-we-beat/RECORD.md). Replaying the arithmetic offline proves the object, while the table can change independently.

## Check the included object

```sh
sh verify-it-yourself/run_checks.sh
```

The expected last line is `PASS`. The scripts verify the 65 product wires, the complete coefficient identity, 54 + 101 + 106 = 261 additions and 805 expanded additions. They check byte identity, 400 deterministic integer replays, valid symmetries and 19 deliberately invalid inputs. See [the captured output](verify-it-yourself/RECEIPTS.md). An optional check flips each sign separately, then tests consistent changes.

```sh
python3 -B -E -s verify-it-yourself/sign_tests.py object/scheme.json
```

Expect 666 rejected single changes and 326 accepted consistent changes. To check file integrity separately, `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS` should mark every entry OK.

## Read the circuit

Use zero-based indices. Flatten A at 6i + j and B at 7j + k. Start the u and v register arrays with A and B respectively. In each stage, append one register per `_fresh` row, reading only earlier registers. A term contributes its `value`, either +1 or −1, times the register at its `index`. Each final row in u and v selects a signed register. Initialise w with the 65 products u[t] times v[t]. Evaluate the w rows in the same way. **C[i,k] is the final row w[2k+i]**. This output convention is column-major.

For every sum with h terms pay h − 1, including final rows. A sign is free. Every product is bilinear, so the 12 × 42 input matrix-unit pairs cover all coefficients. Each of 14 outputs must have six entries equal to one and the rest zero. The scripts check all 7,056 entries, including the 6,972 zeros.

## Regenerate exactly from the seed

This optional step uses one external data file. Obtain [Perminov’s 262-addition JSON at revision b764e5c](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/addition_reduced_ZT/2x6x7_m65_cr262_cn778_ZT_reduced.json) separately and save its exact bytes as `../reference262.json`. Its SHA-256 is `4aa740bf42ad564e19f5585ff702bb2c0d99a88c1977b63a928833ddea2e5eca`. The builder checks the seed and both included job lists. It uses integer arithmetic and no randomness.

```sh
python3 -B -I verify-it-yourself/exact.py ../reference262.json --expect 262
python3 -B -I how-we-built-it/build.py ../reference262.json --out ../regenerated.json --compare object/scheme.json
cmp ../regenerated.json object/scheme.json
```

Expect `Byte comparison passed`, then `PASS`, then a silent successful comparison. The result has SHA-256 `1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8`.

## Replay the two search branches

This optional route requires a C++17 compiler. It was tested with Apple Clang. The replay tool was added after discovery. It reconstructs both pools and searches the chosen branches without reading the saved job lists or the object. Choose a new, absent scratch directory.

```sh
python3 -B -I how-we-built-it/rediscover.py ../reference262.json how-we-built-it ../new-scratch
cmp ../new-scratch/recovered.json object/scheme.json
```

The compiler and walk commands run inside the helper. Each pool contains 320 vectors. Seed 72115 with 33,000 steps found the 94-job list costing 101. Seed 19261 with 100,000 steps found the auxiliary 82-job list costing 105. The expected last line is `PASS`, followed by a silent comparison. The search uses the C++ library’s random distributions and a wall-time guard around each walk. A different library or speed can change the outcome. Use the exact Python replay above to reproduce the program on such machines. Neither search is an exhaustive proof.

## Comparison inputs and independent reports

The [three reports](panel/gate.md) preserve the terminology and relative paths of their frozen review folder. That folder included a claim statement and temporary public inputs for comparison. Those inputs, third-party pages and private operating material are omitted here. The [original registration](how-we-built-it/PREREG.md) gives the criterion. The [record](the-record-we-beat/RECORD.md) gives source URLs, timestamps, exact bytes by digest and extracted values.

For optional comparison tests, put [the 264 circuit](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/addition_reduced_ZT/2x6x7_m65_cr264_cn704_ZT_reduced.json), [the dense ternary factors](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/ZT/2x6x7_m65_ZT.json) and [Orly’s 65-product factors](https://raw.githubusercontent.com/avivorly/matmul-explicit-schemes/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x6x7-r65.json) beside the seed under the filenames below. Orly’s file has SHA-256 `035b441fb8ebcd10cb16bdb0e96269eac143476be6f368000189727553869806`.

```sh
python3 -B -I verify-it-yourself/exact.py ../reference264.json --expect 264
python3 -B -I verify-it-yourself/compare_invariant.py object/scheme.json ../reference262.json ../reference264.json ../perm-source65.json
python3 -B -E -s verify-it-yourself/fingerprint.py object/scheme.json ../reference262.json ../reference264.json ../perm-source65.json ../avivorly.json
```

The first command checks 264. The other two print structural counts. The pair traces distinguish the selected decomposition from each of the comparisons. A match in another example would be inconclusive.
