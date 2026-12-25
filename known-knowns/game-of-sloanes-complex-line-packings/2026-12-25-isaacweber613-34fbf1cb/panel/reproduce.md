# Reproduce skeptic: (d,n) = (7,17)
context: claude-code Agent subagent

Verdict: every property and value checkable from the claim folder was confirmed. No mismatch, missing object or non-determinism found.

## Definition used (quoted)
From `live_table_README.md`: "Let Phi=(varphi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<=j<k<=n} |<varphi_j, varphi_k>|" (LaTeX flattened).
Layout, same file: "A .txt file consisting of a newline-separated list of the 2dn entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector."
From `CLAIM.md`: "computed in mpmath at 40 digits after normalising each vector".

## Own checker (written and run before reading the author's code; mpmath, 40 digits)
Two runs gave byte-identical output. Vector indices are 0-based. `mindig` is the fewest significant digits in any entry; `n_lt16` counts entries with fewer than 16.
In the jrr file 17 entries are exact zeros, hence its `mindig 0`. TAMPER lines are altered copies of the object, showing coherence, mindig and errors raised.
```
OBJECT
    sha 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82
    entries 238
    blank_lines 0
    mindig 18
    n_lt16 0
    n_lt17 0
    maxnormdev 1.4403e-16
    mu 0.298821709650508410245330463936
    pair (14, 16)
    within1e12 136
    next 0.298821709650508
    margin 1.81803494916e-5
    errs []
kfr
    sha 6fe7c36e1af3656bb35e48317b9e57271762e6c1fb3936e08f02cf62bd57ab35
    entries 238
    blank_lines 0
    mindig 16
    n_lt16 0
    n_lt17 15
    maxnormdev 1.6217e-16
    mu 0.298828337137496532439356872836
    pair (13, 15)
    within1e12 136
    next 0.29882833713731
    margin None
    errs []
jrr
    sha 5ccb596bb4fa7998beb798655984881a8174b6bd6f60c5062c0f30abaf366fae
    entries 238
    blank_lines 0
    mindig 0
    n_lt16 238
    n_lt17 238
    maxnormdev 7.2934e-16
    mu 0.298839887672205403835976698743
    pair (4, 15)
    within1e12 136
    next 0.298839887672201
    margin None
    errs []
welch 0.298807152333598
TAMPER entry1e-3 0.299314548679283524546566507721 17 ['sha', 'not better']
TAMPER entry1e-9 0.29882171014351476334950016533 17 ['sha']
TAMPER missing None None ['sha', 'count 237']
TAMPER extra None None ['sha', 'count 239']
TAMPER dupvec 1.0 18 ['sha', 'not better']
TAMPER nan None None ['sha', "bad token 'nan'"]
TAMPER signflip 0.61376917574569793551219538353 18 ['sha', 'not better']
TAMPER interleaved 0.682195123788584840830057465605 18 ['sha', 'not better']
TAMPER scaled2_vec0 0.298821709650508410245330463936 16 ['sha']
```
All 136 pairs lie within 1e-12 of the maximum. The bad copies are rejected; the 1e-9 change and the rescaled vector fail only on sha256, as they should, since they are still valid packings below the table value.

## Table row in `live_table_README.md`
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d live_table_README.md
<tr><td>7</td><td>17</td><td>0.29883989</td><td>0.29880715</td><td>jrr</td><td><a href="CurrentBestPackings/7x17_jrr.txt">File</a></td><td></td></tr>
```
Notes column empty, so not marked provably optimal. 0.29883989 - mu = 1.81803e-5, above both 1e-8 and the claimed 0.000018. mu is above the lower bound 0.29880715 (Welch bound computed: 0.298807152333598).

## Optional rebuild command, exactly as written, three fresh copies (exit code, seconds, sha256, byte comparison with the object)
```
run 1
start 5850: coherence 0.2988217096505, exact local minimum: True, 136 pairs at the maximum, smallest curvature 9.3e-04
exit 0 sec 10
34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82 out.txt
identical
run 2
start 5850: coherence 0.2988217096505, exact local minimum: True, 136 pairs at the maximum, smallest curvature 9.3e-04
exit 0 sec 11
34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82 out.txt
identical
run 3
start 5850: coherence 0.2988217096505, exact local minimum: True, 136 pairs at the maximum, smallest curvature 9.3e-04
exit 0 sec 11
34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82 out.txt
identical
done
```

## Origin statement
- Reading `find/`: no packing is read from disk; the start is drawn from a generator seeded with [seed, d, n, index]; the rebuild passes 9 as cutoff, so no public value enters it.
- In search mode the public value is used only as an early-stop cutoff and for labels. Running start 5850 with that cutoff (0.2988283371375 x 1.00012) gives the same file:
```
with search cutoff 0.2988217096505085 True 136 0.0009284792602918695
34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82  cut.txt
```
- Own floating-point test: is the object distinct from the two saved public files (unitary-invariant triple-product phases), and is it a local minimum (non-negative multipliers, then 3000 random perturbations per size)?
```
float mu 0.2988217096505085 min pair 0.2988217096505082 gram eig [2.40037  2.410541 2.422837 2.42811  2.433997 2.445795 2.45835 ]
kfr max diff of sorted triple phases vs object 0.09931697893859814
jrr max diff of sorted triple phases vs object 0.08919883624019054
stationarity residual 3.362434380236276e-17 min weight 0.0068454960391307875 positive 136 rank 135
perturb 0.01 lowest coherence minus mu 0.021674232772433744
perturb 0.001 lowest coherence minus mu 0.0021016967384723806
perturb 0.0001 lowest coherence minus mu 0.00020448858773869372
perturb 1e-05 lowest coherence minus mu 2.028756281508004e-05
```
It differs from both public files, satisfies the first-order condition with 136 positive multipliers, and no perturbation lowered the coherence.

## Author's checker `check_submission.py`
```
file object/7x17_zthr.txt sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82
d 7 n 17 pairs 136
coherence 0.2988217096505084102453304639359492461702 at vectors 15 17 ; pairs within 1e-8: 136
below the table value 0.29883989 by 0.0000181803
below the best other public file 0.2988283371375 by 0.0000066275
above the lower bound 0.29880715 by 0.00001456
PASS
```
Sound. It uses exact rational overlaps with rounding only in the final square root, the correct layout, normalisation, and the 1e-8 and lower-bound tests. It agrees with my value to all 30 digits I printed. It rejected every tampered copy when given the sha256 (the `nan` copy by an exception, not a FAIL line), and it returns FAIL for the kfr file. It does not check digits per entry; I did.

## Not checkable from the folder (no defect found)
- The fetch times and HTTP status of the table page, and whether the table is unchanged now.
- The values quoted for the jde, bmem and hlc files, which are not included. The success criterion does not depend on them.
- That the contributor's full search happened as described; only the rebuild of start 5850 is confirmed.

pass: true
