# Criterion skeptic report: (7, 21) complex line packing
context: claude-code Agent subagent

confirmed_scope: The 21 vectors in C^7 of `object/7x21_zthr.txt` (sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa), after normalisation, have coherence 0.31701708969000880..., which is more than 0.000277 below the Best Coherence 0.31729487 listed for (d,n) = (7,21) in the Game of Sloanes README table fetched 2026-12-23T16:37:59Z, a row with an empty Notes column, and is above its listed lower bound 0.31622777; no optimality is shown.

Criterion met: the FULL success criterion (row (7, 21)). Not p1 (the row is inside the main grid and the value does not meet the lower bound) and not p2 (no optimality certificate).

## Clause by clause
| clause | finding | result |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 7, n = 21, 294 = 2*7*21 numbers, norms 1 to 2.4e-16 before normalising | met |
| a (d,n) row of the live table | exactly one (7,21) row | met |
| re-fetched live immediately before claiming | claim's last fetch 16:35:47Z; my own single fetch 16:37:59Z has the same sha256 as `live_table_README.md` | met |
| mu as defined, mpmath at 40 digits, after normalising | 0.3170170896900088021970259754662211298654 over all 210 pairs | met |
| strictly lower than Best Coherence by >= 1e-8 | lower by 0.000277780309991 | met |
| row not marked provably optimal | Notes cell empty (the mark is &#9675;, seen on row (7,28)) | met |
| mu >= listed lower bound | above 0.31622777 by 0.000789319690009; also above the Welch bound I recomputed | met |
| >= 16 significant digits | every number has 18 | met |
| file format | one number per line, real parts vector by vector, then imaginary parts; the name fits dxn_init.txt with a 4-letter string | met |

## Command output
`curl -s -A "V3R1T4S" .../gnikylime/GameofSloanes/master/README.md` (once), then sha256sum
```
http=200 bytes=57122
2026-12-23T16:37:59Z
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d live table, my fetch
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d live_table_README.md
a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa object/7x21_zthr.txt
```
My own mpmath script (mp.dps = 40; parses my fetched table and the object file)
```
rows for (7,21): 1
<tr><td>7</td><td>21</td><td>0.31729487</td><td>0.31622777</td><td>hlc</td><td><a href="CurrentBestPackings/7x21_hlc.txt">File</a></td><td></td></tr>
table rows 296 ; d=7 n=22..30: [('22', '0.32172806', 'hlc', ''), ('23', '0.32539307', 'hlc', ''), ('24', '0.32959971', 'hlc', ''), ('25', '0.33247138', 'hlc', ''), ('26', '0.33315439', 'hlc', ''), ('27', '0.33331171', 'jrr', ''), ('28', '0.33333333', 'etf', '&#9675;'), ('29', '0.34064551', 'oai', ''), ('30', '0.34639121', 'hlc', '')]
mu(40 digits)= 0.3170170896900088021970259754662211298654
table - mu = 0.000277780309991  >=1e-8: True
mu - listed LB = 0.000789319690009  Welch sqrt((n-d)/(d(n-1)))= 0.316227766017  mu-Welch= 0.000789323673171
norm error max 2.3284e-16 ; pairs 210 ; within 1e-8 of max 201
tokens 294 min/max sig digits 18 18 ; nonstandard tokens []
CR bytes 0 newlines 294 ascii True blank lines 0
7x21_jde.txt 0.31713407685488555784 minus mu 0.00011698716
7x21_0.317134884513.txt 0.31713488451320393373 minus mu 0.00011779482
```
The claim's `check_submission.py`, with the arguments in `REPRODUCE.md`
```
file object/7x21_zthr.txt sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa
d 7 n 21 pairs 210
coherence 0.3170170896900088021970259754662211298653 at vectors 7 17 ; pairs within 1e-8: 201
below the table value 0.31729487 by 0.0002777803
below the best other public file 0.3171340768549 by 0.0001169872
above the lower bound 0.31622777 by 0.00078932
PASS
```
My own symmetry and comparison script (plain Python, double precision)
```
image map [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9, 13, 14, 12, 16, 17, 15, 19, 20, 18]
permutation True fixed 0 order 3 True max sine 8.1206e-05
object: pairs within 1e-6 of max 201 five smallest [0.295164, 0.295165, 0.295165, 0.312337, 0.312337]
public-files/7x21_jde.txt within 1e-6 of max 210 five smallest [0.317134, 0.317134, 0.317134, 0.317134, 0.317134] max sorted-overlap difference 0.0220
public-files/7x21_0.317134884513.txt within 1e-6 of max 203 five smallest [0.316523, 0.316523, 0.316523, 0.316523, 0.316523] max sorted-overlap difference 0.0214
```

## Wording and origin
- "Lower than the live table's Best Coherence" is literal. The claim does not say optimal, and nothing here shows optimality.
- The margin is far larger than the table's rounding (5e-9), so rounding of 0.31729487 plays no part.
- No subsumption by removing a vector from a larger listed packing: every d = 7 row from n = 22 to 30 lists a value above mu.
- Both public files copied in `public-files/` are also worse, by more than 1.16e-4, and their sorted overlaps differ from the object's by up to about 0.02, so the object is neither file nor a tiny perturbation of one.
- Symmetry statement: the map diag(1,1,1,w,w,w^2,w^2) sends the 21 lines to each other in 7 free 3-cycles, with largest sine 8.12e-5, consistent with "at most about 9e-5".
- "Found from random starting points" is the contributor's own account. By reading, `find/orbit_search.py` starts from random normals and loads no packing, and the public value enters only as a stopping cutoff. I did NOT rerun the search or the polish (numpy, numba and scipy were not available), so the origin is not confirmed and is left out of confirmed_scope. The criterion has no origin clause.

## Minor defects (none touches a clause)
- The quoted coherences of `7x21_kfr.txt` and `7x21_hlc.txt`, and the "all open" status of the pull requests, cannot be checked from the claim folder. I did not check them, or whether other public files exist.
- `REPRODUCE.md` ends with a printed value, not with a file, and `find/polish.py` saves in a different number format (%.17g) from the object (%.17e), so the exact writing step of the submitted file is not included.

pass: true
