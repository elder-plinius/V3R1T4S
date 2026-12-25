# REPRODUCE panel report: (d, n) = (5, 48)

context: claude-code Agent subagent

Verdict: the claimed value is reproduced. No blocking defect. Two wording points and three unverified items are listed at the end.

## Definition used
From `live_table_README.md`: "Let Phi=(phi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1<= j < k<= n} |<phi_j, phi_k>|." (TeX markup removed.)
Layout, same page: "A .txt file consisting of a newline-separated list of the 2dn entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector."

My checker (mpmath, complex arithmetic written out in real parts, table row parsed from the saved page) was written and run before I opened `check_submission.py` or `find/`. I had read `CLAIM.md` and `REPRODUCE.md`.

## 1. My checker on object/5x48_zthr.txt (40 digits; indices from 0)
```
sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc
CR bytes 0 non-ascii 0 ends with newline True
entries 480 expected 480
significant digits min/max 18 18
norm min/max 0.99999999999999991574 1.0000000000000002084 max|norm-1| 2.0845e-16
pairs 1128 mu 0.5337573702966071005302944542811611235736 at (19, 33) ; pairs within 1e-9 of mu: 459
Levenstein bound 0.505780538859 mu>=bound True
table rows matching 1 [['5', '48', '0.54097140', '0.50578054', 'hlc', 'File', '']]
table best 0.54097140 other numbers ['0.50578054'] margin 0.0072140297033928994697
BAD []
VERDICT ok
```
Same run at 80 digits:
```
pairs 1128 mu 0.53375737029660710053029445428116112357363634249522539331148505998722305982952751 at (19, 33) ; pairs within 1e-9 of mu: 459
```
So there are 480 = 2*5*48 entries, one per line, 18 significant digits each. The value matches 0.53375737029..., the margin 0.00721403 exceeds both 0.0072 and 1e-8, the value is above the lower bound (which I recomputed as the Levenstein bound), and the Notes cell is empty, so the row is not marked optimal. The saved page has sha256:
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
```

## 2. public-files/
```
== public-files/5x48_krf.txt
sha256 6813da35d957253a3122bbd3644a9c9ae3ecb67698213a26e2064cd45d350726
entries 480 expected 480
pairs 1128 mu 0.534705234973621811482777903422440217687 at (38, 46) ; pairs within 1e-9 of mu: 294
== public-files/5x48_ARC.txt
sha256 911534d8d45349046ad53555b382e8e3f160ad2ec6d60373902a6ccd692c4bd8
entries 480 expected 480
pairs 1128 mu 0.5347052463725372506335674885207654986033 at (13, 40) ; pairs within 1e-9 of mu: 308
```
Both match the stated 0.5347052350 and 0.5347052464. The object is lower than both.

## 3. Tampered copies (my checker with --digits 16, then the author checker without --sha256)
```
t_bump: mine [VERDICT fail] author [FAIL]
t_componentfirst: mine [VERDICT fail] author [FAIL]
t_crlf: mine [VERDICT ok] author [PASS]
t_drop: mine [VERDICT fail] author [FAIL: expected 480 numbers, got 479]
t_dup: mine [VERDICT fail] author [FAIL]
t_extra: mine [VERDICT fail] author [FAIL: expected 480 numbers, got 481]
t_interleaved: mine [VERDICT fail] author [FAIL]
t_nan: mine [VERDICT fail] author [ValueError: Invalid literal for Fraction: 'nan']
t_noise: mine [VERDICT fail] author [FAIL]
t_perturb_ok: mine [VERDICT ok] author [PASS]
t_scaled: mine [VERDICT ok] author [PASS]
t_short: mine [VERDICT fail] author [PASS]
t_swap: mine [VERDICT fail] author [FAIL]
t_text: mine [VERDICT fail] author [ValueError: Invalid literal for Fraction: 'abc']
t_zero: mine [VERDICT fail zero] author [FAIL: zero vector]
```
Expected passes: `crlf`, `scaled` (lengths changed, same lines) and `perturb_ok` (1e-6 noise, still beats the table). With the expected sha256 supplied, `perturb_ok` fails in both checkers. My first version tested the digit count only together with the sha256, so it passed `short` (6 decimals); I fixed that and the lines above are from the fixed version.

## 4. Origin of the object
Matrix D = diag(1,1,1,w,w^2) applied to the lines, nearest line in the set:
```
== object/5x48_zthr.txt
diag(1,1,1,w,w^2): max sin 4.557215e-04, permutation True, orbit lengths {3: 16}, second nearest min sin 0.845
all diagonal order-3 elements, 3 best: [('4.557e-04', (0, 0, 0, 2, 1)), ('4.557e-04', (0, 0, 0, 1, 2)), ('6.030e-01', (0, 1, 0, 0, 1))]
```
The stated structure (16 free orbits) and "sine at most about 5e-4" are correct for D in the file coordinates. I also solved for a unitary U that permutes the 48 lines, and compared overlaps and triple products under the permutation:
```
object/5x48_zthr.txt max change under the order-3 permutation: overlaps 2.998e-15, triple products 1.504e-15
two smallest singular values 6.54e-15 3.90e+00; |UU*-1| 3.5e-15; max sin(U x_j, x_p(j)) 2.80e-15; eigenvalue angles/120deg [-1.  0.  0.  0.  1.]; |U-D| 7.32e-04 |U-D*| 2.45e+00
```
So the packing itself has the order-3 symmetry to rounding error (3e-15). U has the same eigenvalues (1,1,1,w,w^2) as D and differs from D by 7.3e-4: the polish only tilted the axes.

By reading, `find/orbit_search.py` starts from normal random vectors, optimises 16 representatives and reads no packing from disk. That the contributor used no published seed cannot be proved from files.

## 5. Optional commands of REPRODUCE.md, on a copy, one thread
First run (compiles), then a second run of the same command and seed (cached compile), then the polish:
```
after restarts 0.5440151468, after 216 hops 0.5337576101, written to out.txt
after restarts 0.5440151574, after 212 hops 0.5337576096, written to out2.txt
de7235d8385f45d5bb78dddabaf75c57131defaeac87c7235a25a0bf43b10fc9 *out.txt
d5cfd15f24b5a3ac37ed8478cec37837ff6e00fc77d89f21d2b32d17fbdd28af *out2.txt
0.533757370297
0.533757370297
```
Repeats of the same command: 16 with the cache present, 4 with a fresh copy each time:
```
      4 after restarts 0.5440151468, after 216 hops 0.5337576101
     16 after restarts 0.5440151574, after 212 hops 0.5337576096
```
Polishing a cached-run output (c_1) and a fresh-run output (f_1), compared with the saved object:
```
== c_1.txt coh 0.533757609589 polished 0.533757370297
  orbit residual before 7.358e-16 after 4.669e-04
  before polish vs saved object: max nearest-line sin 1.550e-03, bijection True sorted overlap profile distance 1.017e-03
  after polish vs saved object: max nearest-line sin 8.432e-05, bijection True sorted overlap profile distance 2.498e-15
== f_1.txt coh 0.533757610121 polished 0.533757370297
  orbit residual before 8.102e-16 after 1.187e-03
  before polish vs saved object: max nearest-line sin 1.522e-01, bijection True sorted overlap profile distance 1.021e-03
  after polish vs saved object: max nearest-line sin 1.522e-01, bijection True sorted overlap profile distance 4.441e-15
```
Seeds 1, 2, 3 (9.0 means nothing found):
```
after restarts 0.5439227810, after 367 hops 0.5433537285, written to s_1.txt
after restarts 0.5435938680, after 163 hops 0.5435930627, written to s_2.txt
after restarts 9.0000000000, after 0 hops 9.0000000000, written to s_3.txt
```
The documented numbers 0.5337576101 and 0.533757370297 are reproduced. Both variants polish to the same coherence and the same overlap profile as the saved object, up to 4.4e-15. The remaining difference in line positions fits a change of coordinates.

## 6. The author's checker
```
file object/5x48_zthr.txt sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc
d 5 n 48 pairs 1128
coherence 0.5337573702966071005302944542811611235736 at vectors 20 34 ; pairs within 1e-8: 459
below the table value 0.54097140 by 0.0072140297
below the best other public file 0.5347052349736 by 0.0009478647
above the lower bound 0.50578054 by 0.02797683
PASS
```
It is sound for the coherence: correct layout, exact rational squared overlaps, all pairs, one final square root, correct comparisons, and all 40 digits agree with mine. Two runs gave identical output. Limits: it does not check the number of digits (6-decimal copy passes without --sha256), and it takes the table value, bound and other best value from the command line instead of the saved page. Bad tokens end in a traceback, not a FAIL line. None of these affects this object, which I checked for each.

## Defects, not blocking
1. `CLAIM.md`, origin: "that symmetry holds only up to an angle with sine at most about 5e-4" is true for the matrix diag(1,1,1,w,w^2) in the file coordinates, but reads as if the packing were only approximately symmetric. It is symmetric to 3e-15 under a slightly rotated copy of that matrix. Suggested addition: "in these coordinates; after a small change of basis it is exact to rounding".
2. `REPRODUCE.md`: on one machine, the same command gives 0.5337576101 when it compiles and 0.5337576096 when rerun from the numba cache. The file warns only about differences between machines. Each mode was repeatable, and the final polished value is the same. The claim itself rests on the saved file, whose check is deterministic.

## Not verified
- The values for `5x48_sol.txt`, `5x48_grai.txt` and `5x48_hlc.txt`: those files are not in the folder (0.5409714007 does agree with the table's rounded 0.54097140).
- The fetch times and HTTP status, and whether the live table still equals the saved copy. I used no network.
- Whether other public (5, 48) packings exist.

pass: true
