# REPRODUCE

context: Independent reproduction from packaged witness

# REPRODUCE

The [submitted witness](../object/code.txt) establishes `A(26,6,12) >= 15131`. I independently checked its cardinality, binary length, weight, distinctness, and pairwise Hamming distances. Each hexadecimal value must fit in 26 bits and have exactly 12 set bits. I computed Hamming distance for every unordered pair by counting the set bits of its XOR.

The file contains 15,131 distinct valid words. The minimum over all 114,466,015 pairs was 6, attained by lines 1 and 2 (`00016DCF` and `00016EF3`). The file's SHA-256 is `7ac49d5d095f5c386ccf573be4b27d281de7e0e6bc5a144eb8c89d2ce37a1f14`.

I ran the [independent checker](../verify-it-yourself/check_code.py) on the packaged `object/code.txt`. It returned exit code 0 and ended with `PASS`. To repeat the check from the package root, run the following command with Python 3.10 or later.

```sh
python3 verify-it-yourself/check_code.py object/code.txt 26 6 12 15131
```

This verdict covers the explicit witness for the lower bound.

pass: true
