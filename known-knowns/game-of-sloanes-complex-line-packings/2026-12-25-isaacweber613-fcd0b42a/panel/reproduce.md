# Reproduce panel: 64 lines in C^4, Game of Sloanes row (4, 64)
context: claude-code Agent subagent

**Verdict: the claimed coherence and the improvement over the saved table row are confirmed.** My checker was written and run before I read `check_submission.py` or `find/`. File names are relative to `claim/`; `t/`, `mycheck.py`, `orbit*.py` and `refound.txt` are my scratch files.

## Definition used (quoted from `live_table_README.md`)
> Let Phi = (phi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<=j<k<=n} |<phi_j, phi_k>|.

> A .txt file consisting of a newline-separated list of the 2 d n entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector.

(LaTeX markup simplified.) The maximum is computed with mpmath at 40 digits after normalising. The comparisons with the table and lower bound are done in exact rational arithmetic on the squares.

## My checker on the object and the two public files
```
object/4x64_v3z4.txt
sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9 LF only ascii True
entries 512 = 2*4*64 significant digits histogram {18: 512}
norm range before normalising: max|norm-1| = 2.1648e-16
after normalising: max|norm-1| = 2.2959e-41
pairs 2016 mu (mpmath, 40 digits) = 0.6847324523474146757233341097958826782122 at vectors 26 35
pairs within 1e-9 of max: 372
exact rational mu^2 agrees: |sqrt(mu2)-mu| = 0.0
table 0.68716020  table - mu = 0.00242774765258532
exact: mu <= table-1e-8: True ; mu >= lower bound 0.60000000 : True
RESULT OK
```
```
public-files/4x64_ARC.txt
sha256 7276ee8d32453283f4da1fd44a4efe486ccee00af92a0f0042048036a6972b3d LF only ascii True
entries 512 = 2*4*64 significant digits histogram {13: 9, 14: 76, 15: 427}
norm range before normalising: max|norm-1| = 5.7227e-16
after normalising: max|norm-1| = 2.2959e-41
pairs 2016 mu (mpmath, 40 digits) = 0.6858451926652546627590312258801049303464 at vectors 45 56
pairs within 1e-9 of max: 370
exact rational mu^2 agrees: |sqrt(mu2)-mu| = 1.15e-41
table 0.68716020  table - mu = 0.00131500733474534
exact: mu <= table-1e-8: True ; mu >= lower bound 0.60000000 : True
RESULT OK
```
```
public-files/4x64_bmea.txt
sha256 6127dfbfbd667754bb6d14affcfe057045177b5ad7df0a273e73d81d18aec041 LF only ascii True
entries 512 = 2*4*64 significant digits histogram {17: 2, 18: 8, 19: 99, 20: 403}
norm range before normalising: max|norm-1| = 7.7526e-21
after normalising: max|norm-1| = 2.2959e-41
pairs 2016 mu (mpmath, 40 digits) = 0.6862170850746932665575524422696998388345 at vectors 46 48
pairs within 1e-9 of max: 370
exact rational mu^2 agrees: |sqrt(mu2)-mu| = 1.15e-41
table 0.68716020  table - mu = 0.000943114925306733
exact: mu <= table-1e-8: True ; mu >= lower bound 0.60000000 : True
RESULT OK
```

All stated values match: 0.68473245234741..., 0.6858451927 (ARC) and 0.6862170851 (bmea).

## Table row in the saved page
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d
<tr><td>4</td><td>64</td><td>0.68716020</td><td>0.60000000</td><td>hlc</td><td><a href="CurrentBestPackings/4x64_hlc.txt">File</a></td><td></td></tr>
```
Best Coherence, lower bound, creator and empty notes column match the claim, as does the page's sha256. The lower bound 0.6 equals the Levenstein value sqrt((2n-d^2-d)/((n-d)(d+1))) = sqrt(108/300).

## Tampered copies (my checker)
```
t/duplicate.txt
pairs 2016 mu (mpmath, 40 digits) = 1.0 at vectors 1 2
RESULT NOT AN IMPROVEMENT
t/entry.txt
pairs 2016 mu (mpmath, 40 digits) = 0.8253901646704158175746465034944620163773 at vectors 2 19
RESULT NOT AN IMPROVEMENT
t/nan.txt
AssertionError: ('bad lines', [3])
t/one_vec_conj.txt
pairs 2016 mu (mpmath, 40 digits) = 0.8854991343235734265388592115199812265301 at vectors 1 2
RESULT NOT AN IMPROVEMENT
t/short.txt
AssertionError: ('count', 511)
t/zero.txt
ZeroDivisionError
```
None is accepted.

## Origin: union of 16 free orbits of g = diag(1,i,-1,-i)
In the saved coordinates (mpmath):
```
sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9 LF only ascii True
entries 512 = 2*4*64 significant digits histogram {18: 512}
permutation of lines: True
orbits 16 lengths [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
max 1-|<g phi_j,phi_pi(j)>| = 1.2215e-7  max vector distance up to phase = 0.00049427  largest second-best overlap = 0.6850499337
exact orbits of vector 1 of each block: coherence 0.68490242394285177658
exact orbits of vector 2 of each block: coherence 0.68504993366571198872
exact orbits of vector 3 of each block: coherence 0.68495434216942141595
exact orbits of vector 4 of each block: coherence 0.68494113885276384736
```
After allowing one global unitary change of basis (double precision):
```
max | |<j,k>| - |<pi j,pi k>| | = 2.3550605909861133e-14
best unitary h with h phi_j = phase*phi_pi(j): max residual = 3.2243369225586927e-14  ||h-g|| = 0.0005132753483722412
eigenvalues of h up to a scalar: [ 1.+0.j  0.-1.j -1.-0.j  0.+1.j] max error to {1,i,-1,-i} = 2.0225391908569184e-15
coherence of EXACT diag(1,i,-1,-i) orbits of the 16 representatives in the rotated basis = 0.684732452347417
```
The orbits are the consecutive blocks 1-4, 5-8, ..., 61-64. In the saved coordinates they are orbits of the literal diagonal matrix only to about 5e-4. Rebuilding exact diag(1,i,-1,-i) orbits from the saved vectors gives 0.6849 to 0.6850, not the claimed value. The lines are, however, invariant to about 3e-14 under a unitary h that is conjugate to g and about 5.1e-4 away from it. In h's eigenbasis, exact diagonal orbits reproduce 0.684732452347. So the origin statement is true up to a change of basis, which does not affect coherence.

That "random starting points" were used and that no published packing was a starting point cannot be proved from files. The script does start from random points only.

## One run of `find/find_packing.py` (75 s, seed 7, 3 threads)
```
71s full 0.684732919397
73s full 0.684732736174
coherence 0.684732736174 written to refound.txt
sha256 d7dbd089864dbd78867566daaa7d684146b8419fbf1de0ed4817801bf4b3d952 LF only ascii True
pairs 2016 mu (mpmath, 40 digits) = 0.6847327361738030907675125819411505988465 at vectors 6 63
exact: mu <= table-1e-8: True ; mu >= lower bound 0.60000000 : True
RESULT OK
```
The search independently reaches a packing within 3e-7 of the claimed coherence and also beats the table. It does not rebuild the file, as `REPRODUCE.md` says. Different runs give different files, and this is disclosed.

## The author's checker (read last)
```
file object/4x64_v3z4.txt sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9
d 4 n 64 pairs 2016
coherence 0.6847324523474146757233341097958826782122 at vectors 26 35 ; pairs within 1e-8: 372
below the table value 0.68716020 by 0.0024277477
below the best other public file 0.6858451926652547 by 0.0011127403
above the lower bound 0.60000000 by 0.08473245
PASS

4x64_ARC.txt: FAIL
duplicate.txt: FAIL
entry.txt: FAIL
nan.txt: ValueError: Invalid literal for Fraction: 'nan'
one_vec_conj.txt: FAIL
short.txt: FAIL: expected 512 numbers, got 511
zero.txt: FAIL: zero vector
```
It is sound: correct layout, all 2016 pairs, exact rational squared overlaps, and a 60-digit square root. It agrees with mine to all 40 digits. It rejects every tampered copy (the `nan` one by a traceback). Limits: the table value, lower bound and best public value are typed on the command line and not read from the page; it does not check digits per entry or one number per line; it does not test the orbit structure.

## Minor defects (none changes the claimed value)
1. **Origin wording.** "Optimised over the 16 orbit representatives" omits the last stage in `find/find_packing.py`, which kicks and relaxes all 64 vectors without the symmetry. Suggested wording: "a union of 16 free orbits of a group conjugate to diag(1,i,-1,-i) (within 5.1e-4 of it in the saved coordinates), followed by a relaxation of all 64 vectors".
2. **File name.** The README asks for a three- or four-character string of alphabet characters only; `v3z4` contains digits. Rename before any submission.
3. **Which criterion.** Row (4, 64) is a sporadic row outside the n <= 49 grid. It meets the literal main criterion (a listed row with 3 <= d <= 7), but partial win p1 also describes sporadic listed rows. The claim should say which one it is claiming.

## Not checked
The live table and pull requests were not fetched. The values given for `4x64_ral.txt` and `4x64_hlc.txt`, the pull-request numbers and states, and the fetch times are not verifiable from the folder. This verdict is about the saved table page.

pass: true
