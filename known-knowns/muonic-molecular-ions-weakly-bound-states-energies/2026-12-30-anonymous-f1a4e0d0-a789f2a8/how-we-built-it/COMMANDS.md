# How to rebuild the basis, vectors, and certificate

1. Regenerate closed-form L=1 matrix-element header (requires SymPy):
   ```sh
   python3 how-we-built-it/gen.py 1
   ```
   (produces `elems_L1.h`, byte-identical to `verify-it-yourself/elems_L1.h`).

2. Compile the 2-matrix GMP eigensolver (`engine2.cpp`, requires GMP C++ headers and `libgmpxx`/`libgmp`):
   ```sh
   clang++ -O3 -std=c++17 -Ihow-we-built-it -Iverify-it-yourself how-we-built-it/engine2.cpp -lgmpxx -lgmp -o engine2
   ```

3. Optimize 11-box bounds and counts (`object/boxes.json` was obtained by splitting `dt1600_final.json`'s diffuse Box 4 into 3 `a`-tiers and running 25 + 20 generations of `opt_boxes.py` at `N = 1,600`, `PREC = 384`, `scale0 = 0.08` then `0.05`, `8` workers):
   ```sh
   python3 how-we-built-it/opt_boxes.py split1600.json 2 -0.4820 25 0.08 8 1 384 6
   python3 how-we-built-it/opt_boxes.py split1600.json 2 -0.4820 20 0.05 8 1 384 6
   ```

4. Generate `basis.txt` (`N = 9,600`) bit-for-bit from `object/boxes.json`:
   Scale every `"n"` in `object/boxes.json` by `6` and set `"prec": 448`, then run:
   ```sh
   python3 how-we-built-it/mkbasis.py boxes_9600.json > basis.txt
   ```
   Verify `sha256` = `a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9`.

5. Compute `vector_second.txt` (`N = 9,600`, ~33 min, 9.65 GB RAM) and `vector_first.txt` (`x2` sub-basis `N = 3,200`, ~95 s, 1.08 GB RAM, zero-padded into each box's `6*n` block):
   ```sh
   NT=8 PREC=448 ./engine2 basis.txt eig -0.4820 8 vector_second.txt
   NT=8 PREC=448 ./engine2 basis_3200.txt eig -0.5232 8 vector_first_3200.txt
   ```
   (Embed `vector_first_3200.txt` into `R^9600` by placing each box's `2*n` entries at the start of its `6*n` slice and zeros in the remaining `4*n` entries.)

6. Certify via `sh verify-it-yourself/run_checks.sh`.
