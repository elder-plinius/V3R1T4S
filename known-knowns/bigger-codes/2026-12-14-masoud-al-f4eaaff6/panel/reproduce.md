# REPRODUCE

context: subagent

The [submitted witness](../object/code.txt) establishes `A(27,6,9) >= 8328`. I independently checked its cardinality, binary length, weight, distinctness, and pairwise Hamming distances. Each hexadecimal value must fit in 27 bits and have exactly 9 set bits. I computed Hamming distance for every unordered pair by counting the set bits of its XOR.

The file contains 8,328 distinct valid words. The minimum over all 34,673,628 pairs was 6, attained by lines 1 and 2 (`000001FF` and `00000EDE`). The file's SHA-256 is `f4eaaff63bde6e623230bad9f56b865fec10c277810fc48397c0726af49d8946`.

I ran the [independent checker](../verify-it-yourself/check_code.py) on the packaged `object/code.txt`. It returned exit code 0 and ended with `PASS`. To repeat the check from the package root, run the following command with Python 3.10 or later.

```sh
python3 verify-it-yourself/check_code.py object/code.txt 27 6 9 8328
```

This verdict covers the explicit witness for the lower bound.

pass: true
