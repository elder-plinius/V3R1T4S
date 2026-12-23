# Run it yourself

From this folder, in a fresh shell (python3 3.8 or later, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

The last line should be `ALL CHECKS PASS`. The checker alone:

```sh
python3 -I verify-it-yourself/check_det.py object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt 2162897555231082049798834993796033279114137960386362436200469570917630303164899 the-record-we-beat/records.json --require "Orrick MaxDet archive=1.877483842E78" --require "PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497"
```

It computes the determinant three independent ways (Bareiss, 14-prime CRT, Fraction elimination) and prints the normalised value, the Barba ratio and the comparison with the records. For each `--require NAME=VALUE` it also reports whether the reference file lists exactly one record whose source contains NAME with that value, and whether the determinant is above it. Run time: a few seconds to about a minute.

## Rebuilding the object

The search code that produced the object is in `how-we-built-it/`; its README says which commands are recorded and which are not. The object itself is shipped in `object/`, so checking it does not need a rebuild.
