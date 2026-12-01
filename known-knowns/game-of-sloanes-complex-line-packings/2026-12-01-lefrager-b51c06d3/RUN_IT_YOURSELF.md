# Run it yourself

## Check the object (a few seconds, Python 3 standard library only)

From this folder, in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads `object/7x31_lfrg.txt` (434 numbers, one per line: the 217 real parts vector by
vector, then the 217 imaginary parts), normalises each vector, and computes the coherence with `decimal.Decimal`
at 80 significant digits. It requires the coherence to be at least 1e-8 below both the table value `0.34941560`
and the best published file `0.3485093138521599`, and above the lower bound. It also checks that a copy with one
coordinate changed by 0.05 is rejected. Full output: `verify-it-yourself/RECEIPTS.md`.

## Compare with the published files

Download any file listed in `the-record-we-beat/README.md`, check its sha256, and run

```sh
python3 verify-it-yourself/check_submission.py --file <downloaded file> --d 7 --n 31 --table 0.34941560 --lb 0.33806170 --no-digits-check
```

## Rebuilding

The object is not rebuilt by this package: the perturb-and-polish search that produced it ran on a separate server
over many rounds and its seeds and intermediate points are not included (`HOW_WE_FOUND_IT.md`). The two local
optimisers it used are in `how-we-built-it/`, with a description of the step around them; they document the
method and are not a rebuild script.
