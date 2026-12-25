# REPRODUCE skeptic: (16, 80) packing

context: claude-code Agent subagent
Input read: the claim folder only. My checker (`my_check.py`) was written and run on the object before I opened `check_submission.py` or `find/`.

## Definition used
From `live_table_README.md`: "Let Phi = (phi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<=j<k<=n} |<phi_j, phi_k>|" (LaTeX transcribed to plain text).
Layout, same file: "A .txt file consisting of a newline-separated list of the 2dn entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector."

## My checker (mpmath, 60 working digits, 40 printed; pairs are 0-based)
```
== object/16x80_zsix.txt
sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf
entries 2560 CR bytes 0 min sig digits 18 count<16: 0 count<18: 0
max |norm-1| 2.0273e-16
mu 0.2342346774333669677375659685890890964307 pair (18, 49)
table-mu 0.000394282566633032  mu-lb 0.00921709743336697  Welch 0.225017580185205
VERDICT OK
== public-files/16x80_kfkr.txt
sha256 d367ff2385b510f9f76094e8ecfe3bef8df27498511ff98e326527ef4bff883b
entries 2560 CR bytes 0 min sig digits 14 count<16: 29 count<18: 2560
max |norm-1| 2.6662e-16
mu 0.2346256774858542254859532601755872833364 pair (37, 52)
table-mu 3.28251414577451e-6  mu-lb 0.00960809748585423  Welch 0.225017580185205
VERDICT FAIL digits<16
== public-files/16x80_bmea.txt
sha256 631c34c1c08c49badbb8979c24fda7fe0cb426a4d2047b94c5d2d20e3d26c1bd
entries 2560 CR bytes 0 min sig digits 15 count<16: 2 count<18: 11
max |norm-1| 7.9478e-21
mu 0.2346257540668467557400305827515295784327 pair (14, 70)
table-mu 3.20593315324426e-6  mu-lb 0.00960817406684676  Welch 0.225017580185205
VERDICT FAIL digits<16
```
- The object has 2560 entries, one per line, all with 18 significant digits; its norms are 1 to 2.1e-16. The sha256 and 0.2342346774333... match the claim.
- FAIL on the two public files concerns digits only (some entries under 16 significant digits); it is not part of the claim. Their values match the stated 0.2346256775 and 0.2346257541.
- Row in `live_table_README.md` (number of rows found: 1), whose sha256 is 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d as stated:
```
<tr><td>16</td><td>80</td><td>0.23462896</td><td>0.22501758</td><td>jrr</td><td><a href="CurrentBestPackings/16x80_jrr.txt">File</a></td><td></td></tr>
```
- Table minus mu = 0.00039428, so "more than 0.00039" is right, also against the lower 0.2346256774859 (0.00039100). mu is above the listed lower bound. The Notes cell is empty, so the row is not marked optimal. (16, 80) is outside the d <= 7, n <= 49 grid, so p1 applies, not the full criterion.

## Tampered copies, my checker
```
untouched                          rc=0 | VERDICT OK
one line missing                   rc=0 | VERDICT FAIL entries 2559 != 2560
one line extra                     rc=0 | VERDICT FAIL entries 2561 != 2560
last digit changed, sha given      rc=0 | VERDICT FAIL sha256 mismatch
one entry sign flipped             rc=0 | VERDICT FAIL no improvement of 1e-8
one entry rounded to 6 digits      rc=0 | VERDICT FAIL digits<16
NaN entry                          rc=0 | VERDICT FAIL non-numeric lines [9]
zero vector                        rc=0 | VERDICT FAIL digits<16; no improvement of 1e-8
vector 2 = copy of vector 1        rc=0 | VERDICT FAIL no improvement of 1e-8
real/imag interleaved              rc=0 | VERDICT FAIL no improvement of 1e-8
real/imag halves swapped (conj*i)  rc=0 | VERDICT OK
all scaled by 2 (same lines)       rc=0 | VERDICT OK
table value below mu               rc=0 | VERDICT FAIL no improvement of 1e-8
lower bound above mu               rc=0 | VERDICT FAIL below lower bound
```
Both tampers that still give OK are the same packing: the halves swap is the entrywise map z -> i*conj(z), scaling is removed by normalising.

## Origin: 5 orbits
D = diag(1, w, ..., w^15), w = exp(2 pi i/16), blocks of 16 consecutive vectors, sines at 50 digits:
```
step 1 max sine(D^step v_j, v_j+1 cyclic) 4.089759e-6
step -1 max sine(D^step v_j, v_j+1 cyclic) 0.97537158
step 1 per block: from first | from mean representative | any pair
    4.1274395e-6 2.4395581e-6 4.1274395e-6
    3.5418268e-6 2.0917402e-6 3.6690777e-6
    3.7522107e-6 2.1824722e-6 3.7522107e-6
    3.6012358e-6 2.324083e-6 3.7964708e-6
    3.7278138e-6 2.1707507e-6 3.9128937e-6
step -1 per block: from first | from mean representative | any pair
    0.99022748 0.85867526 0.99022752
    0.98334108 0.90086055 0.98334108
    0.97537156 0.9372639 0.97537159
    0.97971105 0.84486028 0.97971105
    0.99048092 0.94092591 0.99048097
shift from v_0 to v_j, block 0: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
min/max entry modulus 0.0211159 0.468607
coherence of exact 5-orbit union built from v_0 of each block 0.23423615381213889621
```
Vector j of a block is D^j times vector 0, up to phase. The largest sine is 4.09e-06 between neighbours and 4.13e-06 from the first vector: consistent with "at most about 4e-06". The orbits are free. An exact orbit union built from the first vectors has coherence 0.2342362, so the free polish matters only in the sixth decimal.

## Rebuild command (run once, one thread, on a copy of `find/`)
```
14s 16x80 A=16 k=5 seed=26100821 restart 0.23492989 hop(345) 0.2342348771 diff=-3.91e-04
group 16 chains 1 lowest [0.23423488]
RSS MB 239
rc=0 secs=15
```
It gives 0.2342348771, as stated. In the code the starts are random normal vectors, no packing is loaded (START unset), and the bar only stops bad starts. Rebuilt packing against the object and the public files:
```
object mu float64 0.2342346774334 rank 16 frame eig min/max [4.494828 5.508433]
rebuilt mu 0.2342348770834 max/mean |sorted overlap diff| vs object 5.069e-06 5.070e-07 direct best-match |<.,.>| min 1.0000
kfkr mu 0.2346256774859 max/mean |sorted overlap diff| vs object 7.413e-02 1.105e-03 direct best-match |<.,.>| min 0.4644
bmea mu 0.2346257540668 max/mean |sorted overlap diff| vs object 7.413e-02 1.105e-03 direct best-match |<.,.>| min 0.4644
duplicate lines in object: max offdiag overlap 0.234234677433367
rebuilt vs object: sine of worst matched line 3.697e-03 matching is a permutation True
```
The rebuilt packing is line by line the object, to a sine of 3.7e-03, and it differs from both public files. Extra: `polish.py` on the rebuilt packing (stopped by me before it finished; first number is the coherence at the start of each step):
```
0 0.23423487708335 pred 9.6e-08 got -2.9e-06 tr 1e-03 act 2640
1 0.23423487708335 pred 9.6e-08 got -1.2e-07 tr 3e-04 act 2400
2 0.23423487708335 pred 9.6e-08 got 7.8e-08 tr 9e-05 act 2256
3 0.23423471041421 pred 1.8e-08 got -2.5e-08 tr 1e-04 act 2336
4 0.23423471041421 pred 1.8e-08 got 1.4e-08 tr 4e-05 act 2224
5 0.23423468116390 pred 4.3e-09 got -7.4e-09 tr 6e-05 act 2256
6 0.23423468116390 pred 4.3e-09 got 3.5e-09 tr 2e-05 act 2200
7 0.23423467375239 pred 8.5e-10 got -7.2e-10 tr 3e-05 act 2216
```
It moves toward the claimed value; I did not run it to the end.

## Author's checker
```
file object/16x80_zsix.txt sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf
d 16 n 80 pairs 3160
coherence 0.2342346774333669677375659685890890964306 at vectors 19 50 ; pairs within 1e-8: 2133
below the table value 0.23462896 by 0.0003942826
below the best other public file 0.2346256774859 by 0.0003910001
above the lower bound 0.22501758 by 0.00921710
PASS
rc=0
file object/16x80_zsix.txt sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf
d 16 n 80 pairs 3160
coherence 0.2342346774333669677375659685890890964306 at vectors 19 50 ; pairs within 1e-8: 2133
below the table value 0.23462896 by 0.0003942826
below the best other public file 0.2346256774859 by 0.0003910001
above the lower bound 0.22501758 by 0.00921710
PASS
rc=0
```
Two runs, identical. On the public files:
```
file public-files/16x80_kfkr.txt sha256 d367ff2385b510f9f76094e8ecfe3bef8df27498511ff98e326527ef4bff883b
d 16 n 80 pairs 3160
coherence 0.2346256774858542254859532601755872833364 at vectors 38 53 ; pairs within 1e-8: 7
below the table value 0.23462896 by 0.0000032825
below the best other public file 0.2346256774859 by 0.0000000000
above the lower bound 0.22501758 by 0.00960810
FAIL
rc=1
file public-files/16x80_bmea.txt sha256 631c34c1c08c49badbb8979c24fda7fe0cb426a4d2047b94c5d2d20e3d26c1bd
d 16 n 80 pairs 3160
coherence 0.2346257540668467557400305827515295784326 at vectors 15 71 ; pairs within 1e-8: 1
below the table value 0.23462896 by 0.0000032059
below the best other public file 0.2346256774859 by -0.0000000766
above the lower bound 0.22501758 by 0.00960817
FAIL
rc=1
```
Tampers:
```
untouched                          rc=0 | PASS
one line missing                   rc=1 | FAIL: expected 2560 numbers, got 2559
one line extra                     rc=1 | FAIL: expected 2560 numbers, got 2561
last digit changed, sha given      rc=1 | FAIL
one entry sign flipped             rc=1 | FAIL
one entry rounded to 6 digits      rc=0 | PASS
NaN entry                          rc=1 | ValueError: Invalid literal for Fraction: 'nan'
zero vector                        rc=1 | FAIL: zero vector
vector 2 = copy of vector 1        rc=1 | FAIL
real/imag interleaved              rc=1 | FAIL
real/imag halves swapped (conj*i)  rc=0 | PASS
all scaled by 2 (same lines)       rc=0 | PASS
table value below mu               rc=1 | FAIL
lower bound above mu               rc=1 | FAIL
```
Sound for the coherence: exact rational squared overlaps, right layout, all 3160 pairs, normalised by exact norms, one rounded square root. It agrees with mine to 39 digits.

## Remarks (none changes the verdict)
1. `check_submission.py` does not test digits per entry (a copy with one entry cut to 6 digits passes when no sha256 is given). I checked digits separately, and the sha256 fixes the file.
2. Not checkable from the folder: the value of `16x80_jrr.txt` (file not included; the stated 0.2346289551 rounds to the table's 0.23462896), the two older history values, the pull request states and the fetch times.
3. "Every time" for the rebuild was tested by one run, as instructed. The "orbit replacement" step before the last polish has no command, so the exact final file is not regenerated by the folder; `REPRODUCE.md` does not claim that it is.
4. The origin account (random starts, no published seed) is the contributor's; the rebuild supports it.

pass: true
