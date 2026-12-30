# Reproduction Guide: Partial Win (p2)

This package can be verified directly with the standalone clean-room Python 3 checker (standard library only, covering all four `object/` certificates):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
CERTIFICATE (18, 6) [select_6th_of_18_31cmp.rs]: functions=1556 exact_worst=31 verified.
CERTIFICATE (18, 7) [select_7th_of_18_34cmp.rs.gz]: functions=8204 exact_worst=34 verified.
CERTIFICATE (18, 8) [select_8th_of_18_35cmp.rs.gz]: functions=16271 exact_worst=35 verified.
CERTIFICATE (18, 9) [select_9th_of_18_34cmp.rs.gz]: functions=4053 exact_worst=34 verified.
ALL 4 SELECTION CERTIFICATES VERIFIED: PASS
PASS
```

## Optional Cross-Check with Upstream Cremer Tools
In a checkout of Jonathan Cremer's upstream repository (`https://github.com/JCremerr/selection-7-of-16`), both of Cremer's checkers (`code/verifier/verify_rs_algorithm.py` and `code/independent_checks/checker/pathcheck.py`, SHA-256 `4897eb4d2af7182b50c31fe42a463f6d3cb82e36510fa4dce8f1d2da0cc72b67`) can also be run on the decompressed `object/*.rs` files via `how-we-built-it/verify.py`.
