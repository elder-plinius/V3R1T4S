# Run it yourself (from this folder, fresh shell)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected: `SHA256SUMS` all OK; the six CCD files downloaded to, or reused from, a cache outside the package and matching their pinned sha256 values; calibration 10/10 per variant within 1e-4; the regenerated table identical byte for byte to `object/sc_p2_audit.csv`; rows not reproduced within 1e-4 when reading block 1: 9-6 N = 23 and 10-8 N = 21; polished drops > 1e-3 measured against the table energy: none; the Python cross-check agrees to about 5e-7; NC1 to NC9 each REJECTED; last line `PASS`.

Audit summary: 2 failing files plus 1 format defect. Of the 234 posted files, reading block 1 of each file under the true parameters of its variant, exactly 2 fail to reproduce their table energy within 1e-4: `9-6/points/23` (which is the 10-8 N = 23 file) and `10-8/points/21` (block 1 of an 8-frame trajectory; blocks 6 to 8 do reproduce its table energy). `10-8/points/12` has a format defect (its block-1 header reads n = 0, m = 0) and a second block with slightly different coordinates, but both blocks reproduce its table energy. No polished block ends more than 1e-3 below its table energy. NUMERICAL.

The cache is `${V3R_CACHE:-$HOME/.cache/v3r1t4s-sc-p2}` and must be outside the package. Each missing CCD file is downloaded once with a plain request. Any HTTP error, blocked request or sha256 mismatch stops the check; requests are not retried. Later runs reuse and reverify the cached files. To download afresh, set `V3R_CACHE` to a new empty directory outside the package.

The full table is regenerated once. Negative controls mutate temporary copies of the package or of the cached baseline data, refresh the copied package's `SHA256SUMS`, and rerun only the content checks (recomputing the affected row for a mutated baseline).

Individual checks:
```sh
sha256sum -c SHA256SUMS
sh baselines/fetch_baselines.sh
BASE="${V3R_CACHE:-$HOME/.cache/v3r1t4s-sc-p2}/data"
cc -O2 -std=c99 -o ../sc_p2_verify_local verify-it-yourself/sc_p2_verify.c -lm    # compile outside the package
../sc_p2_verify_local "$BASE" --out ../regen.csv --check object/sc_p2_audit.csv
python3 verify-it-yourself/crosscheck_py.py "$BASE" object/sc_p2_audit.csv
../sc_p2_verify_local "$BASE" --probe 10-8 21
../sc_p2_verify_local "$BASE" --only 12-6 40 --check object/sc_p2_audit.csv
../sc_p2_verify_local --compare ../regen.csv object/sc_p2_audit.csv
```

Rebuilding the object: the object is the audit table itself, regenerated deterministically by `verify-it-yourself/sc_p2_verify.c` from the cached baseline directory `$BASE` above. Contributor sources from the search run are in `how-we-built-it/`; see `how-we-built-it/README.md`.
