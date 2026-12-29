# Run it yourself (from this folder, fresh shell)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected: calibration of BLJ_60_prim, BLJ_256_prim and BLJ_320_prim to within 1e-5 of -7.490330, -7.428094 and -7.501546; for `object/BLJ_720_p1_record.ascii`, N=720 (576A+144B), E/N about -7.515428084743, max|F| below 1e-8, max|S| below 1e-7, rmin about 0.8337; C and Python E/N agreeing to better than 1e-11; NC1 to NC6 each REJECTED; last line `PASS`.

Individual checks:
```sh
sha256sum -c SHA256SUMS
cc -O2 -o ../verify_c_local verify-it-yourself/verify_c.c -lm    # compile outside the package
../verify_c_local --claim object/BLJ_720_p1_record.ascii
python3 verify-it-yourself/verify_py.py --claim object/BLJ_720_p1_record.ascii --decimal
```

Rebuild the object (optional, contributor code, not needed for checking): see `how-we-built-it/README.md`.
