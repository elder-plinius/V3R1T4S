# REPRODUCE report: (7, 18) complex line packing

context: claude-code Agent subagent

Environment: Windows 11, one thread, lowered priority. Python 3.14.5, numpy 2.4.6, scipy 1.18.1, numba 0.68.1; separate Python with mpmath 1.4.1.
File names are relative to claim/. My own checker was written and run before I opened `check_submission.py` or `find/`.

## Definition used (quoted from `live_table_README.md`)
> Let Phi = (phi_j)_{j=1}^n be a set of unit norm vectors. The coherence mu of Phi is defined to be mu(Phi) = max_{1 <= j < k <= n} |<phi_j, phi_k>|.

(formula transcribed from LaTeX to plain text)

> A .txt file consisting of a newline-separated list of the $2 d n$ entries of the (unit-norm) vectors, starting with the real parts of the components of the first vector, then the real parts of the components of the second vector, and so on before working through the imaginary parts of each vector.

> A new packing is considered better if it beats the previous packing in at least the eighth decimal place.

## File hashes and file count
```
5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5 *object/7x18_zthr.txt
95a4c3b73163f6667e24b4604d2616d3dc82be0011350bde44ba64f03f00af7d *public-files/7x18_kfr.txt
e7e32f215bf5b06af443546bcb697440ce3f9ff460e5d95a47f06cd5617998f0 *public-files/7x18_lpcl.txt
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
bdfc7cb26510dc64d4c24d4cf5042f3f7651cc5898f29d9eaf42e66c2119b4ab *check_submission.py
1b310932701d0c24ac5374bd4e4ca71edd708bac759cb74aadb38cf4ca159204 *find/engine_ab.py
c6f87afdab96267d2bc9e227f66b3efd617c6b471aaedaa35e89cee67fd9b39d *find/orbit_search.py
7d7fc4c7ba93416f9515c1e62d4b574f4e9936efd0259d9f5e1ec7cc67527b33 *find/polish.py
10
```
## Own checker (mpmath, 40 digits): object, public files, orbit test
The orbit test applies diag(1,1,1,w,w,w^2,w^2) to each normalised vector and reports the sine of the angle to the nearest vector in the set.
```
sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5 bytes 6170
entries 252 sig digits min/max 18 18
max |norm-1| 2.3293e-16
coherence 0.30408607549750309983962832207151208899 pair 2 17
coherence without normalising 0.304086075497503108484138
table rows for (7,18): [['7', '18', '0.30417036', '0.30403450', 'hlc', '<a href="CurrentBestPackings/7x18_hlc.txt">File</a>', '']]
table - mu = 8.42845024969002e-5  mu - bound = 5.15754975030998e-5  Welch bound 0.30403449605253
margin > 0.0000842: True  truncation 0.30408607549: True  beats best public: 0.000006632875096900160371677928487911008660085
VERDICT OK
exit 0
== kfr
sha256 95a4c3b73163f6667e24b4604d2616d3dc82be0011350bde44ba64f03f00af7d bytes 5207
entries 252 sig digits min/max 15 17
max |norm-1| 2.02e-16
coherence 0.30409270837261696531778835494908783692 pair 15 17
coherence without normalising 0.3040927083726170586716052
== lpcl
sha256 e7e32f215bf5b06af443546bcb697440ce3f9ff460e5d95a47f06cd5617998f0 bytes 5104
entries 252 sig digits min/max 13 17
max |norm-1| 1.7697e-16
coherence 0.30411787428685514968683990122558962934 pair 6 11
coherence without normalising 0.3041178742868552222963481
== orbit
is permutation True orbits [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]]
max sine 1.5032824e-5 min sine 8.5642948e-6
== all pairs of the object
pairs 153 min overlap 0.30408607549746784544 max 0.30408607549750309984
```
All 153 overlaps agree to about 3.5e-14, so the maximum does not depend on one delicate pair.
The Welch bound recomputed from sqrt((n-d)/(d(n-1))) rounds to the table's lower bound.
The object's largest sine, 1.5032824e-5, agrees with "at most about 2e-5". The set is 6 free orbits of size 3 to that precision, not exactly, as the claim says.

## Own checker on tampered copies of the object
```
== t/crlf.txt
    if strict and (b'\r' in b or not b.endswith(b'\n')): raise ValueError('line endings')
ValueError: line endings
== t/drop_entry.txt
    if len(L)!=2*d*n: raise ValueError('entries %d != %d'%(len(L),2*d*n))
ValueError: entries 251 != 252
== t/dup_vector.txt
coherence 1.0 pair 1 2
VERDICT BAD
== t/extra_entry.txt
    if len(L)!=2*d*n: raise ValueError('entries %d != %d'%(len(L),2*d*n))
ValueError: entries 253 != 252
== t/few_digits.txt
    if strict and min(digs)<16: raise ValueError('only %d significant digits'%min(digs))
ValueError: only 8 significant digits
== t/nan.txt
    if not m: raise ValueError('bad token line %d'%(i+1))
ValueError: bad token line 11
== t/perturb.txt
coherence 0.30823540769108277445746957587017241174 pair 2 15
VERDICT BAD
== t/scaled_vector.txt
coherence 0.30408607549750309983962832207151208899 pair 2 17
VERDICT BAD
== t/trailing_space.txt
    if not m: raise ValueError('bad token line %d'%(i+1))
ValueError: bad token line 6
== t/wrong_layout_interleaved.txt
coherence 0.97733988077039017281692961798543003052 pair 1 3
VERDICT BAD
== t/zero_vector.txt
    if strict and min(digs)<16: raise ValueError('only %d significant digits'%min(digs))
ValueError: only 0 significant digits
```
All 11 were rejected. `scaled_vector` keeps the right coherence, since vectors are normalised, and is rejected by the sha256 only.

## Optional commands from `REPRODUCE.md`, on a copy
Search, three runs of the stated command (only the output name differs):
```
search run 1
after restarts 0.3040861046, after 150 hops 0.3040861046, written to out1.txt
exit 0 seconds 45
search run 2
after restarts 0.3040861046, after 150 hops 0.3040861046, written to out2.txt
exit 0 seconds 18
search run 3
after restarts 0.3040861046, after 150 hops 0.3040861046, written to out3.txt
exit 0 seconds 17
```
Polish, run twice on `out1.txt` (pol1, pol2), printed values:
```
0.304086075501
0.304086075501
```
Output hashes:
```
0c8807ada8db24189ded775b98dc858ac4764a8de7aa6ff846621af49ef129cd out1.txt
0c8807ada8db24189ded775b98dc858ac4764a8de7aa6ff846621af49ef129cd out2.txt
0c8807ada8db24189ded775b98dc858ac4764a8de7aa6ff846621af49ef129cd out3.txt
79cc0b8433c39da13cf4fc2de5d94247f1429c714297054ba7b7f5d949d3922e pol1.txt
79cc0b8433c39da13cf4fc2de5d94247f1429c714297054ba7b7f5d949d3922e pol2.txt
```
My checker on these outputs:
```
== out1
coherence 0.30408610457618462287949132717883152548 pair 15 18
is permutation True orbits [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]]
max sine 4.3223473e-16 min sine 1.4926264e-16
== pol1
coherence 0.30408607550087281210646790644627610361 pair 3 16
is permutation True orbits [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]]
max sine 3.3633405e-5 min sine 1.2586323e-5
```
The three searches are byte-identical, as are the two polishes, and they match both stated values. The polished rerun is 3.4e-12 above the object, inside the stated 1e-11.
Comparison of sorted absolute triple-product phases (unchanged by unitary maps, vector phases, reordering and conjugation), object against pol1, `7x18_kfr.txt`, `7x18_lpcl.txt`:
```
max diff of sorted |triple phases|: 4.566e-05 over 816
max diff of sorted |triple phases|: 1.711e-01 over 816
max diff of sorted |triple phases|: 2.166e-01 over 816
```
So the rerun is numerically consistent with being the same packing, and the object is not a copy of either public file.
The search code starts from normal random vectors and reads no packing; the best public value enters only as the cutoff. This supports the origin statement but cannot prove how the saved file was actually made.

## Author's checker, run twice on the object
```
file object/7x18_zthr.txt sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5
d 7 n 18 pairs 153
coherence 0.3040860754975030998396283220715120889913 at vectors 2 17 ; pairs within 1e-8: 153
below the table value 0.30417036 by 0.0000842845
below the best other public file 0.3040927083726 by 0.0000066329
above the lower bound 0.30403450 by 0.00005158
PASS
exit 0
file object/7x18_zthr.txt sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5
d 7 n 18 pairs 153
coherence 0.3040860754975030998396283220715120889913 at vectors 2 17 ; pairs within 1e-8: 153
below the table value 0.30417036 by 0.0000842845
below the best other public file 0.3040927083726 by 0.0000066329
above the lower bound 0.30403450 by 0.00005158
PASS
exit 0
```
On the tampered copies (last output line, run without --sha256):
```
== crlf.txt
PASS
== drop_entry.txt
FAIL: expected 252 numbers, got 251
== dup_vector.txt
FAIL
== extra_entry.txt
FAIL: expected 252 numbers, got 253
== few_digits.txt
PASS
== nan.txt
ValueError: Invalid literal for Fraction: 'nan'
== perturb.txt
FAIL
== scaled_vector.txt
PASS
== trailing_space.txt
PASS
== wrong_layout_interleaved.txt
FAIL
== zero_vector.txt
FAIL: zero vector
```
Sound for the coherence: correct layout, exact rational squared overlaps, exact normalisation, one final square root; its value agrees with mine in all 38 digits mine prints.
Limits, none affecting this claim:
- it does not check significant digits (`few_digits` passes without --sha256); my checker counts 18 on every line of the object
- it accepts any whitespace layout, including CRLF
- table value, bound and best public value are typed in by hand rather than read from the table page; I read the row from the page and they match

## Not checkable from the folder
- the fetch times and HTTP status of the table page, and whether the live table still matches it (I made no network request)
- the values for `7x18_yhua.txt`, `7x18_bmea.txt` and `7x18_hlc.txt`, which are not in the folder; the stated hlc value does round to the table entry
- the pull request numbers and states, and the remark that the original run used cached compiled code

## Verdict
Every checkable statement matches. No mismatch, missing object or non-determinism found.

pass: true
