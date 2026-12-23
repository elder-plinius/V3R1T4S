# Verification receipts

An independent skeptic checked the byte-identical source PR object using a separate verifier. Real output:

```text
PASS: 8326 distinct words; 299736 seven-subsets unique
```

The original contributor's `verify.py` also reported `OK` after checking all 34,656,975 word pairs. The independent skeptic did not rerun the two-hour search.

The packaged checker returned:

```text
A(27,6,9) >= 8326: 299736 subsets checked
PASS
```
