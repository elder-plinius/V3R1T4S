# REPRODUCE skeptic: 21 lines in C^7
context: claude-code Agent subagent

File names are relative to claim/. My own checker was written and run before I opened check_submission.py or find/.

## Definition used (quoted from live_table_README.md)
> Let Phi be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<=j<k<=n} |<phi_j, phi_k>|.

> A .txt file consisting of a newline-separated list of the 2dn entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector.

(LaTeX and HTML markup simplified.) My checker: strict one-number-per-line parsing, exact count 2dn, significant digits counted without leading zeros, mpmath at 40 digits, each vector normalised, all pairs.

## My checker on object/7x21_zthr.txt
```
sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa
entries 294 min sig digits 18 CR False
mu 0.31701708969000880219702597546622113 pair (6, 16) pairs 210
max norm dev 2.3284e-16
pairs within 1e-9 201 within 1e-6 201
table-mu 0.000277780309991 mu-lb 0.000789319690009
RESULT PASS
```
"table-mu" is 0.00027778, so "more than 0.000277" is right and far above 1e-8; mu is above the lower bound.

## Table page
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
333:<tr><td>7</td><td>21</td><td>0.31729487</td><td>0.31622777</td><td>hlc</td><td><a href="CurrentBestPackings/7x21_hlc.txt">File</a></td><td></td></tr>
```
Best Coherence, lower bound, creator and the empty notes cell (no optimality mark) match CLAIM.md, as does the sha256.

## public-files/ (my checker; RESULT lines omitted, these are comparison files, not submissions)
```
7x21_jde.txt
entries 294 min sig digits 0 CR False
mu 0.31713407685488555783840928793864147 pair (14, 18) pairs 210
7x21_0.317134884513.txt
entries 294 min sig digits 15 CR False
mu 0.31713488451320393373410141778251131 pair (16, 18) pairs 210
```
Stated 0.3171340768549 and 0.3171348845132: both agree to every digit given. The object is lower than both.

## Tampered copies
Mine = my checker without a sha256; author = check_submission.py without --sha256; author+sha = with it.
```
dup.txt | mine: RESULT FAIL | author: FAIL | author+sha: FAIL
extra.txt | mine: AssertionError: count 295 | author: FAIL: expected 294 numbers, got 295 | author+sha: FAIL: expected 294 numbers, got 295
nan.txt | mine: AssertionError: bad nan | author: ValueError: Invalid literal for Fraction: 'nan' | author+sha: ValueError: Invalid literal for Fraction: 'nan'
perturb.txt | mine: RESULT FAIL | author: FAIL | author+sha: FAIL
scaled.txt | mine: RESULT PASS | author: PASS | author+sha: FAIL
short.txt | mine: AssertionError: count 293 | author: FAIL: expected 294 numbers, got 293 | author+sha: FAIL: expected 294 numbers, got 293
sign.txt | mine: RESULT FAIL | author: FAIL | author+sha: FAIL
swapreim_interleave.txt | mine: RESULT FAIL | author: FAIL | author+sha: FAIL
trunc8.txt | mine: RESULT FAIL | author: PASS | author+sha: FAIL
```
scaled.txt (all entries doubled) is the same packing after normalisation, so a pass without the hash is right.
trunc8.txt (8 digits) passes the author's checker without the hash, because it does not count digits.

## Origin: orbits of diag(1,1,1,w,w,w^2,w^2)
For each vector u, nearest vector to g*u and the sine of the angle between the lines (mpmath, 40 digits).
out1.txt and pol1.txt are my own rerun before and after polishing.
```
object/7x21_zthr.txt is permutation True orbits [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11), (12, 13, 14), (15, 16, 17), (18, 19, 20)] max sine 8.120577e-5 min 3.4965332e-5
out1.txt is permutation True orbits [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11), (12, 13, 14), (15, 16, 17), (18, 19, 20)] max sine 4.4051629e-16 min 1.6297501e-16
pol1.txt is permutation True orbits [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11), (12, 13, 14), (15, 16, 17), (18, 19, 20)] max sine 0.00015360724 min 7.2598966e-5
```
The object is 7 free orbits of size 3, stored consecutively, up to sine 8.12e-5, within the stated "at most about 9e-5". The unpolished search output has the symmetry to rounding.
Comparison with the object by absolute Gram entries in stored order (the "max sine" column depends on the choice of basis and is not a defect):
```
out1.txt mu 0.317017210239443598 max sine to object 0.136606 max |Gram| diff 9.28806e-5
pol1.txt mu 0.317017089685578586 max sine to object 0.136626 max |Gram| diff 6.54273e-6
```
So the rerun reaches the same packing, up to a change of basis and a |Gram| difference of 6.5e-6.

## Commands in REPRODUCE.md, run on a copy
Required command:
```
file object/7x21_zthr.txt sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa
d 7 n 21 pairs 210
coherence 0.3170170896900088021970259754662211298653 at vectors 7 17 ; pairs within 1e-8: 201
below the table value 0.31729487 by 0.0002777803
below the best other public file 0.3171340768549 by 0.0001169872
above the lower bound 0.31622777 by 0.00078932
PASS
exit 0
```
Optional commands, three full runs, one thread, below-normal priority (out.txt hash, then the polish one-liner, then the hash of the polished vectors I saved):
```
after restarts 0.3170172265, after 225 hops 0.3170172102, written to out.txt
exit 0 secs 49
da4ddb91e0f00b3dff2f1d63e9b65a42fd52a359d2bceb5ae2e67a58631b4b86 *out.txt
0.317017089686
218285b8288ee51aa4f6423d6666d456c9da8160fcd5b0fded39cb3b9ad0f3d2 *pol1.txt
after restarts 0.3170172265, after 225 hops 0.3170172102, written to out.txt
exit 0 secs 18
da4ddb91e0f00b3dff2f1d63e9b65a42fd52a359d2bceb5ae2e67a58631b4b86 *out.txt
0.317017089686
218285b8288ee51aa4f6423d6666d456c9da8160fcd5b0fded39cb3b9ad0f3d2 *pol2.txt
after restarts 0.3170172265, after 225 hops 0.3170172102, written to out.txt
exit 0 secs 16
da4ddb91e0f00b3dff2f1d63e9b65a42fd52a359d2bceb5ae2e67a58631b4b86 *out.txt
0.317017089686
218285b8288ee51aa4f6423d6666d456c9da8160fcd5b0fded39cb3b9ad0f3d2 *pol3.txt
ALLDONE
```
All three runs are byte-identical and match the stated 0.3170172102 and 0.317017089686. The difference in coherence from the object is about 4e-12, within the stated 1e-11.

## Author's code
check_submission.py is sound for the claim: correct layout, exact rational squared overlaps normalised by exact squared norms, all 210 pairs, one 60-digit square root, thresholds in the right direction, exit code set. It agrees with my value to all 35 digits I printed.
orbit_search.py starts from normal random vectors and reads no packing. BAR enters only the early-stop test. polish.py reads only the file it is given and moves all vectors.

## Notes, none affecting the claim
- check_submission.py does not enforce the 16-digit rule, and --sha256 is optional. The documented command passes the hash, and I counted at least 18 digits per entry in the object.
- "about 9e-5" is a loose bound; I measure 8.12e-5.
- Not checkable from the folder: the fetch times and HTTP status, the pull request details, the values of 7x21_kfr.txt and 7x21_hlc.txt (not included; the table row agrees with the latter to 8 digits), and that the object itself came from the cached-code run. CLAIM.md gives the origin as the contributor's account.

No mismatch, missing object or non-determinism found in what is claimed.

pass: true
