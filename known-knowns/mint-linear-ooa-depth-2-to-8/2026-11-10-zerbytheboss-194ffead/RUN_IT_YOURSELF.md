# Run It Yourself

## 1. Verify the Claimed Object (`< 1` second, Python 3.8+ stdlib only)

From the package root folder in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```text
Calibration (negative corrupted 8x16 copy rejected): OK
Rao/Hamming bound for k=8 verified: M >= 7457 > 3^8 = 6561 (so t >= 1, k <= 7)
Matrix ranks and orthogonality: rank(G)=8, rank(H)=8, G*H^T = 0 (mod 3): OK
Primal OOA check: all 1016 left-justified selections (sum d_i = 7) have rank 7 over F_3: OK
Dual NRT check: all 6560 nonzero codewords have RT weight >= 8 (d_RT = 8): OK
Comparison vs live MinT (b=3, T=2, m=8, s=8): k = 7 > 6 (t = 1 < 2), matching Rao bound t = 1
PASS
```

## 2. Rebuild the Object from Scratch (`~15` seconds, standard C99 compiler + Python 3)

From the package root folder (even after moving `object/ooa_b3_T2_m8_s8_k7.tsv` aside):

```sh
mv object/ooa_b3_T2_m8_s8_k7.tsv object/ooa_b3_T2_m8_s8_k7.tsv.bak
cc -O3 -std=c99 how-we-built-it/search_ooa_f3.c -o search_ooa_f3
./search_ooa_f3 | python3 how-we-built-it/build_ooa_tsv.py --output object/ooa_b3_T2_m8_s8_k7.tsv
rm -f search_ooa_f3
cmp object/ooa_b3_T2_m8_s8_k7.tsv.bak object/ooa_b3_T2_m8_s8_k7.tsv && rm -f object/ooa_b3_T2_m8_s8_k7.tsv.bak
shasum -a 256 object/ooa_b3_T2_m8_s8_k7.tsv
sh verify-it-yourself/run_checks.sh
```

`search_ooa_f3.c` fixes a canonical `GL_8(F_3)` basis prefix across the first `floor(k/2) = 3` blocks plus block 3's first column, maintains an exact `3^8 = 6,561`-element minimum-selection-cost dynamic-programming table over `F_3^8`, restricts candidates to projective representatives in `PG(7, 3)`, and finds the explicit `OOA(3^8, 8, F_3, 2, 7)` column pairs on deterministic Xorshift64 restart `10`. `how-we-built-it/build_ooa_tsv.py` assembles the `8 x 16` generator matrix `G` from those pairs and computes the canonical Euclidean nullspace parity-check matrix `H` over `F_3` using free columns `[7, 9, 10, 11, 12, 13, 14, 15]` (0-based, in order), reproducing `object/ooa_b3_T2_m8_s8_k7.tsv` with the exact `INDEX.csv` digest (`194ffead9a4b890088a7fd74dcaacdeb200e2b6f22f70081d38b141a6503e025`) and passing both `check_ooa.py` checks.
