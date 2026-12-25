# Run it yourself

From this package folder in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough laptop time: under 2 seconds. Requirements: Python 3.8+ standard library, POSIX shell. The script first verifies every package file against `SHA256SUMS`.

The standalone checker runs its self-test (known good repetition [3,1,3]_4 and [5,1,5]_4; known bad hull-nonzero [3,1] code; wrong-distance claim rejection) and then checks `object/object.json`: GF(4) row rank of G = 10, Hermitian dual S = phi(C0^perp_H) 34 x 54 over GF(2) with rank 34, symplectic Gram rank 32 (c = 16), isotropic part dimension 2 (4 vectors), and full exact enumeration of all 2^20 = 1,048,576 vectors of span(S)^perp excluding the 4 isotropic vectors, giving minimum symplectic weight d = 10 with 9 minimum-weight vectors; independently, full enumeration of all 4^10 = 1,048,576 classical codewords of C0 gives d = 10 with 9 words.

To rebuild the object from scratch (optional): `python how-we-built-it/search_n27_hull1.py 6000` (seed 270107) prints the hit on try 7 (`HIT tries=7 hull1=3 evals=3 d=10 ...`) and writes object_n27_hull1.json with the same G, S and numbers. `how-we-built-it/search_lcd.py` and `search_symplectic.py` are the first-round method code for the earlier cell (26,10,16); that cell was later found superseded by arXiv:2607.02170 Table IV row 49 ([[26,10,10;16]]_2) and is not claimed.
