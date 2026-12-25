# Reproduce report: 16 lines in C^7, `object/7x16_zthr.txt`

context: claude-code Agent subagent

My checker was written and run before I opened `check_submission.py` or `find/`. File names are relative to the claim folder; `tamper/` and `rbN/` are my own scratch copies.

## Definition used (quoted from `live_table_README.md`)
> The coherence mu of Phi is defined to be mu(Phi) = max_{1 <= j < k <= n} |<phi_j, phi_k>|.

(markup simplified; Phi is "a set of unit norm vectors")

> A .txt file consisting of a newline-separated list of the $2 d n$ entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector.

## Own checker (mpmath, 40 digits) on the object
```
sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc
entries 224 min/max sig digits (leading zeros dropped) 18 18
max |norm-1| 1.8858e-16
coherence 0.292772491790952075574506167457
smallest |ip| 0.292772491790951889159066383961
row [['7', '16', '0.29278206', '0.29277002', 'jrr', '<a href="CurrentBestPackings/7x16_jrr.txt">File</a>', '']]
Welch 0.29277002188455995381 table-mu 9.56820904792e-6 mu-LB 2.47179095208e-6 mu-Welch 2.46990639212e-6
MYPASS
```
- Layout: 224 = 2*7*16 entries, one per line, LF endings, final newline, 18 significant digits each (16 needed).
- Value matches the claimed 0.29277249179...; the margin 9.568e-6 exceeds both 0.0000095 and the required 1e-8.
- Exactly one (7,16) row, notes cell empty, so not marked provably optimal. The value is above the listed lower bound and above the Welch bound I computed.
- `live_table_README.md` has sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d, as stated.

## Public files
```
7x16_owhs.txt  coherence 0.292772612717244233109620521495   (stated 0.2927726127172)
7x16_jrr.txt   coherence 0.292782057333913251284259211136   (stated 0.2927820573339)
```
Both match. The author's checker gives 0.0000001209 below the best public file, matching "about 1.21e-7".

## Tampered copies (own checker, no hash given unless noted)
```
t1_missing                     MYFAIL entries 223
t2_extra                       MYFAIL entries 225
t3_nudge1e-5                   coherence 0.292775084617279927849562438277  MYPASS
t3_nudge1e-5 with the sha256   MYFAIL
t4_dupvector                   coherence 1.0  MYFAIL
t5_swapped_re_im_interleave    coherence 0.776494431594655917572789452703  MYFAIL
t6_nan                         MYFAIL bad entry 'nan'
t7_12digits                    MYFAIL
t8_scaled3 (all entries * 3)   coherence 0.292772491790952111664947847495  MYPASS
t9 (identical content)         MYPASS
```
The two passes on altered content are correct: t3 is a worse packing that still beats the table by more than 1e-8, and t8 has the same lines after normalisation. The hash separates them from the claimed file.

## Origin statement
Symmetry was tested by a full backtracking search for permutations that preserve all triple products G_ij G_jk G_ki (this ignores phases and unitary changes of basis). Each entry is (order, fixed lines, residual).
```
object/7x16_zthr.txt           tol 1e-10  [(1,16,0.0), (3,1,1.7e-15), (3,1,1.7e-15)]  antiunitary 0
public-files/7x16_owhs.txt     tol 1e-09  [(1,16,0.0)]                                antiunitary 0
public-files/7x16_owhs.txt     tol 1e-08  [(1,16,0.0), (3,1,3.7e-09), (3,1,3.7e-09)]  antiunitary 0
```
- The object has a symmetry group of order exactly 3 with one fixed line, so 5 free orbits plus one fixed line, as stated. The result is the same at every tolerance from 1e-10 to 1e-3.
- `7x16_owhs.txt` has the stated order 3 symmetry with one fixed line, but only to 3.7e-9, not to file precision. My first run at tolerance 1e-9 missed it; it is found at every tolerance from 1e-8 to 1e-3.
- The object is not a relabelled, conjugated or polished copy of either public file: 0 matches at tolerances 1e-9, 1e-6, 1e-4 and 1e-3.
- Local minimum, own floating-point test (not a proof):
```
active 120 KKT resid 1.3828764522383352e-12 min lam 0.008179521606605011 sum 0.9999999999999992 rank J 119
tangent dim 105 gauge dims expected 80 reduced Hessian eig: n<-1e-5 0 |e|<1e-5 80 smallest above [0.00204875 0.00204876 0.00215716 0.00497865]
```
  All multipliers are positive and the only flat directions are the 80 trivial ones. Mine is the curvature of |ip|; times 2*mu it is 1.2e-3 for |ip|^2, the author's figure.

Optional command from `REPRODUCE.md`, exactly as written, on three fresh copies (Python 3.14.5, numpy 2.4.6, numba 0.68.1, scipy 1.18.1); identical each time, 8.0 s, 7.6 s and 10.8 s:
```
start 753 (m3 w0001122 f1): coherence 0.2927724917910, exact local minimum: True, 120 pairs at the maximum, smallest curvature 1.2e-03
exit 0
18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc *out.txt
```
`cmp` found all three outputs byte-identical to the object. The `find/` code opens no file for reading (its only `open` call writes the output), and rebuild mode uses the fixed cutoff 9, so it does not use the best public value.

## Author's checker (read afterwards)
```
coherence 0.2927724917909520755745061674573787414977 at vectors 2 7 ; pairs within 1e-8: 120
below the table value 0.29278206 by 0.0000095682
below the best other public file 0.2927726127172 by 0.0000001209
above the lower bound 0.29277002 by 0.00000247
PASS
```
Sound. It uses exact rational arithmetic up to one 60-digit division and square root, the right layout, and normalises each vector. It agrees with mine to every digit I printed. With the sha256 option it rejected all eight altered copies (the nan copy by an uncaught ValueError, not a FAIL line) and passed the identical one. Without the hash, t3 also fails, because it is worse than `7x16_owhs.txt`.
Minor limits, none affecting this file: it takes the table values from the command line rather than from the saved page, does not check digits per entry, and splits on any whitespace rather than requiring one number per line.

## Not checkable from the files
- The fetch times and HTTP status, and whether the live table is still the same now (I made no network access).
- The stated values for `7x16_sol.txt` and `7x16_hlc.txt`, which are not in `public-files/`.
- The history of the search: that no published packing was a seed, and that only the symmetry idea came from `7x16_owhs.txt`. The rebuild from a random stream is consistent with this. `CLAIM.md` words it as the contributor's account.

## Notes on my run
My runs were at normal, not below-normal, priority. `python` used one thread for the rebuild (set by the script itself).

## Verdict
No mismatch, missing object or non-determinism found in what is claimed.

pass: true
