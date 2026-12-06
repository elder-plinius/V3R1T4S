# Run It Yourself

From this package folder, run the standalone clean-room Python 3 checker (standard library only, checks all four `object/` certificates for ranks 6, 7, 8, and 9):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```
CERTIFICATE (18, 6) [select_6th_of_18_31cmp.rs]: functions=1556 exact_worst=31 verified.
CERTIFICATE (18, 7) [select_7th_of_18_34cmp.rs.gz]: functions=8204 exact_worst=34 verified.
CERTIFICATE (18, 8) [select_8th_of_18_35cmp.rs.gz]: functions=16271 exact_worst=35 verified.
CERTIFICATE (18, 9) [select_9th_of_18_34cmp.rs.gz]: functions=4053 exact_worst=34 verified.
ALL 4 SELECTION CERTIFICATES VERIFIED: PASS
PASS
```

Optionally, to cross-check against Jonathan Cremer's upstream tools (`https://github.com/JCremerr/selection-7-of-16`), run his static checker `code/verifier/verify_rs_algorithm.py` and path checker `code/independent_checks/checker/pathcheck.py` (SHA-256 `4897eb4d2af7182b50c31fe42a463f6d3cb82e36510fa4dce8f1d2da0cc72b67`) on the decompressed `object/*.rs` files.
