# REPRODUCE report: (7, 22) complex line packing
context: claude-code Agent subagent

File names are relative to claim/. My checker was written and run before I opened check_submission.py or find/.

## Definition used (quoted from live_table_README.md)
> Let Phi=(phi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<=j<k<=n} |<phi_j, phi_k>|.

> A .txt file consisting of a newline-separated list of the $2 d n$ entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector.

(LaTeX in the first quote is transcribed to ASCII.)

## Own checker (mpmath, mp.dps = 40): object/7x22_zthr.txt
```
sha f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b CR False
entries 308 sigdigits min/max 18 18 count<16: 0 <17: 0
max|norm-1| 1.9032e-16
mu 0.32104870253031902721342248302378721 pair (9, 12) npairs 231
pairs within 1e-12 216
pairs within 1e-9 216
pairs within 1e-6 216
welch 0.31943828249997 mu>=listed lb True mu>=welch True
table-mu 0.000679357469681 ACCEPT
```
The bound printed as welch is sqrt((n-d)/(d(n-1))), which matches the listed lower bound to 8 decimals.

## public-files/7x22_kfr.txt
```
sha 66243762d3f1ead06bfdd4955d1718e023d1be52f9d6f141b7dc6b6c096d0149 CR False
entries 308 sigdigits min/max 14 17 count<16: 5 <17: 32
max|norm-1| 1.3744e-16
mu 0.32124708673035103307510612215577744 pair (8, 19) npairs 231
pairs within 1e-12 217
pairs within 1e-9 217
pairs within 1e-6 217
welch 0.31943828249997 mu>=listed lb True mu>=welch True
table-mu 0.000480973269649 ACCEPT
```
Matches the stated 0.3212470867304.

## Table page
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
334:<tr><td>7</td><td>22</td><td>0.32172806</td><td>0.31943828</td><td>hlc</td><td><a href="CurrentBestPackings/7x22_hlc.txt">File</a></td><td></td></tr>
```
Hash, value, bound, creator and empty notes match CLAIM.md; the row is not marked optimal.

## Tampered copies (mine, then the author checker)
```
bump.txt | mine: ['mu 0.32562510334735474987522146322452329 pair (0, 19) npairs 231', 'table-mu -0.00389704334735 REJECT']
     author exit 1 FAIL
drop.txt | mine: ['REJECT count 307 != 308']
     author exit 1 FAIL: expected 308 numbers, got 307
dup.txt | mine: ['mu 1.0 pair (0, 1) npairs 231', 'table-mu -0.67827194 REJECT']
     author exit 1 FAIL
extra.txt | mine: ['REJECT count 309 != 308']
     author exit 1 FAIL: expected 308 numbers, got 309
imagrev.txt | mine: ['mu 0.75522471434404739251914195635253199 pair (2, 16) npairs 231', 'table-mu -0.433496654344 REJECT']
     author exit 1 FAIL
interleaved.txt | mine: ['mu 0.96475210856182653180159664998862093 pair (14, 16) npairs 231', 'table-mu -0.643024048562 REJECT']
     author exit 1 FAIL
nan.txt | mine: ['REJECT bad lines [10]']
     author exit 1 ValueError: Invalid literal for Fraction: 'nan'
round5.txt | mine: ['mu 0.32105938234476449935936241090478931 pair (8, 20) npairs 231', 'table-mu 0.000668677655236 ACCEPT']
     author exit 0 PASS
scaled.txt | mine: ['mu 0.32104870253031904139835767687783768 pair (9, 12) npairs 231', 'table-mu 0.000679357469681 ACCEPT']
     author exit 0 PASS
twoperline.txt | mine: ['REJECT bad lines [3]']
     author exit 1 FAIL: expected 308 numbers, got 309
zero.txt | mine: ['REJECT zero vector']
     author exit 1 FAIL: zero vector
```
round5 (rounded to 5 decimals) and scaled are still valid packings below the table value, so accepting their coherence is correct. My checker reports digits separately.

## Symmetry under diag(1,1,1,w,w,w^2,w^2)
```
perm [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9, 13, 14, 12, 16, 17, 15, 19, 20, 18, 21] bijection True
sines max 7.019748e-5
cycles [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11], [12, 13, 14], [15, 16, 17], [18, 19, 20], [21]]
fixed 21 weights by eigenspace ['0.99999999864', '5.51738889124e-10', '8.07983549118e-10']
```
Indices are 0-based. 7 orbits of size 3 and 1 fixed line, largest sine 7.02e-5, as stated ("at most about 7e-5").

## Optional commands from REPRODUCE.md, 3 runs (runs 1 and 2 in one copy, run 3 in a fresh copy), 1 thread, lowered priority
```
run 1 in copy1
after restarts 0.3210488926, after 223 hops 0.3210488203, written to out.txt
0.321048703997
9b03ac4d33063350e2d0bb0dc98cfab5d74a582cf3b93af59ed7104981616c00 *out.txt
sec 53
run 2 in copy1
after restarts 0.3210488926, after 223 hops 0.3210488203, written to out.txt
0.321048703997
9b03ac4d33063350e2d0bb0dc98cfab5d74a582cf3b93af59ed7104981616c00 *out.txt
sec 23
run 3 in copy2
after restarts 0.3210488926, after 223 hops 0.3210488203, written to out.txt
0.321048703997
9b03ac4d33063350e2d0bb0dc98cfab5d74a582cf3b93af59ed7104981616c00 *out.txt
sec 23
done
```
All three outputs are byte-identical and both printed values match REPRODUCE.md.

## Reproduced packing against the object
```
same-index max | |G_obj|-|G_out| |: raw 1.21e-02 polished 1.15e-02
object repolished 0.321048702527 (from 0.321048702530)
kfr polished 0.321247086730 from 0.321247086730
max symmetry sine: out raw 2.11e-08 out polished 3.61e-04 object 7.02e-05 kfr 8.40e-01
max sorted-profile diff object vs kfr 0.012950422334795597
out1.txt raw 0.321048820291 polished 0.321048703997 profile diff to object 1.18e-04 aligned? max|raw-object| 1.26e+00
out2.txt raw 0.321048820291 polished 0.321048703997 profile diff to object 1.18e-04 aligned? max|raw-object| 1.26e+00
out3.txt raw 0.321048820291 polished 0.321048703997 profile diff to object 1.18e-04 aligned? max|raw-object| 1.26e+00
```
The rerun does not regenerate the object file itself. The sorted overlaps of the polished rerun agree with the object to 1.18e-4, and its coherence is about 1.5e-9 higher, as REPRODUCE.md says. The object is clearly different from the public kfr file, which does not improve under the same polish. The sine test above depends on coordinates, so for kfr I rely on overlaps instead: with 7 free orbits and one fixed line every overlap value must occur in multiples of three, as in the object, while the lowest kfr overlaps are all different:
```
object lowest overlaps [0.27796498 0.27796498 0.27796498 0.30021124 0.30021124 0.30021124
 0.30623    0.30623    0.30623    0.30963241 0.30963241 0.30963241
 0.31740332 0.31740332 0.31740332 0.3210487 ]
kfr lowest overlaps [0.27591345 0.28737103 0.2909154  0.29124604 0.29256601 0.29796927
 0.30865809 0.30867237 0.30942004 0.31055303 0.31559618 0.31741657
 0.31773344 0.31958697 0.32124709]
```

## Author checker
Command from REPRODUCE.md:
```
file object/7x22_zthr.txt sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b
d 7 n 22 pairs 231
coherence 0.3210487025303190272134224830237872061629 at vectors 10 13 ; pairs within 1e-8: 216
below the table value 0.32172806 by 0.0006793575
below the best other public file 0.3212470867304 by 0.0001983842
above the lower bound 0.31943828 by 0.00161042
PASS
```
Sound for the claimed value: correct layout, exact rational squared overlaps over all pairs, normalisation by exact squared norms, one final square root. The conjugation is right and it agrees with mine to 35 digits. Minor gaps, none affecting this object: it does not check digits per entry or one entry per line, and `nan` ends in a traceback (exit 1) rather than a FAIL line.

## Not verifiable from the files
- The values for the owhs, bmea and hlc files and the open state of the pull requests: those files are not in the folder. The hlc value does round to the table entry.
- The fetch times and HTTP status, and that the table is still unchanged now. I did not go online.
- The origin account as history. orbit_search.py starts from np.random.normal and reads no packing file, which is consistent with it. The cached-compilation explanation for the 1.5e-9 difference was not tested.

## Verdict
No mismatch, missing object or non-determinism found in what is claimed.

pass: true
