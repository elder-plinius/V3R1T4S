# Criterion skeptic report
context: claude-code Agent subagent

confirmed_scope: The 64 vectors in C^4 in object/4x64_v3z4.txt (sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9), normalised, have coherence 0.68473245234741..., which is 0.00242774... below the Best Coherence 0.68716020 listed for the sporadic, not-marked-optimal row (4, 64) of the Game of Sloanes README table as fetched 2026-12-23T15:13:22Z, and this is partial win p1 (first alternative), not an optimality result.

## Decision: partial win p1, not the full criterion
- Read alone, every clause of the full criterion is met: d = 4 is in 3..7, (4, 64) is a listed row, and the "3 <= d <= 7" sentence has no explicit limit on n.
- But p1 names this exact case: a listed sporadic (d,n) "outside the d <= 7, n <= 49 grid". n = 64 > 49, so (4, 64) is outside it. The table describes itself the same way: "Packings for all 2 <= d <= 7 and d+2 <= n <= 49, plus sporadic packings."
- If d <= 7 rows with n > 49 counted as full wins, the words "n <= 49" in p1 would do no work. Those words matter only for the listed rows (4,64), (5,50) and (5,85). The specific clause governs, and the narrower label is the safe one. The claim should say p1.
- p1's second alternative (matching a lower bound to 1e-10) is not met: mu is 0.0847 above the bound. p2 is not met: there is no optimality certificate.

## Clause by clause
| clause | finding | met |
|---|---|---|
| 3 <= d <= 7 | d = 4 | yes |
| row of the live table | (4, 64) is listed once | yes (sporadic) |
| re-fetched live | my single fetch at 2026-12-23T15:13:22Z: HTTP 200, byte-identical to live_table_README.md | yes; must be repeated immediately before any later public claim |
| mpmath, 40 digits, after normalising | own code: 0.68473245234741467572... over all 2016 pairs | yes |
| lower by >= 1e-8 | lower by 0.0024277476525853 | yes |
| not marked provably optimal | notes cell is empty | yes |
| mu >= lower bound | listed 0.60000000; I recomputed the Levenstein value as 0.6 | yes |
| >= 16 significant digits | all 512 numbers have 18 | yes |
| file format | 512 newline-separated numbers, real parts then imaginary parts, unit norm to 2.2e-16 | yes |

"Same rules" in p1 means the same checks, and they all hold. The table's rule about evidence of true optimality applies to (d,n) not listed; (4, 64) is listed.

## Defects and stretched wording
1. The origin statement is not literally true of this file. CLAIM.md calls the object "a union of 16 free orbits of diag(1, i, -1, -i), optimised over the 16 orbit representatives". The file is only invariant to about 4.9e-4, far above rounding error. Exact orbit unions rebuilt from it have coherence 0.684732469344 (averaged representatives) or 0.684902423943 (first vectors), not 0.684732452347. find/find_packing.py explains this: its last stage relaxes all 64 vectors without the symmetry. Correct wording: "found as a union of 16 free orbits, then relaxed over all 64 vectors without the symmetry; the final file is only approximately invariant". This is not a criterion clause and does not change mu, but it must be corrected before publication.
2. "Found from random starting points" and "No published packing was used" cannot be proved from the files. The search script does start from random points. The object's sorted overlap list differs from the two supplied public files by up to 0.0223 and 0.0289, so it is not a unitary copy or tiny perturbation of either. This is excluded from the confirmed scope.
3. The comparison with other public files is limited to those "known to us". I confirmed the values of the two supplied files (0.6858451927 and 0.6862170851), and the object is lower than both. The files for the 0.6870339312 and 0.6871602015 entries are not in the folder, so those values are unchecked. "Best known" or "record" beyond the table is not confirmed.
4. File name: the table's submission rules ask for a 3 or 4 character creator string with "only alphabet characters". "v3z4" contains digits. This is outside the criterion's layout clause, but rename the file before submitting it.
5. REPRODUCE.md says the search finds packings of nearly the same coherence. I did not run the search.

## Command output
Table fetch (one plain curl, no retry), then sha256sum:
```
2026-12-23T15:13:22Z
200
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  my fetch
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  live_table_README.md
```
Own mpmath script (40 digits):
```
rows parsed 296 cells per row Counter({7: 296})
rows with (d,n)=(4,64): [['4', '64', '0.68716020', '0.60000000', 'hlc', '<a href="CurrentBestPackings/4x64_hlc.txt">File</a>', '']]
rows outside d<=7,n<=49: [(4, 64), (5, 50), (5, 85), (8, 15), (8, 16), (8, 57), (8, 64), (9, 13), (9, 19), (9, 37), (9, 73), (9, 81), (10, 12), (10, 16), (10, 19), (10, 25), (10, 91), (10, 100), (11, 23), (11, 121), (12, 16), (12, 23), (12, 45), (12, 144), (13, 169), (14, 16), (14, 196), (15, 18), (15, 225), (16, 21), (16, 80), (16, 256), (18, 20), (18, 324), (19, 361)]
  of these with 3<=d<=7: 3  with d>7: 32  d=2: 0
4-dim rows, n>=40: [['4', '40', '0.57735027', '0.57735027', 'Lev', '&#9675;'], ['4', '41', '0.62179172', '0.57890857', 'jrr', ''], ['4', '42', '0.62416041', '0.58038100', 'hlc', ''], ['4', '43', '0.62689046', '0.58177447', 'hlc', ''], ['4', '44', '0.63028266', '0.58309519', 'hlc', ''], ['4', '45', '0.63206547', '0.58434871', 'bmem', ''], ['4', '46', '0.63583204', '0.58554004', 'hlc', ''], ['4', '47', '0.63981695', '0.58667371', 'hlc', ''], ['4', '48', '0.64342772', '0.58775381', 'hlc', ''], ['4', '49', '0.64632850', '0.58878406', 'hlc', ''], ['4', '64', '0.68716020', '0.60000000', 'hlc', '']]
Levenstein bound sqrt((2n-d^2-d)/((n-d)(d+1))) = 0.6
Welch 0.4879500364742665896771923181200500947969  orthoplex 0.5

object/4x64_v3z4.txt fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9
 count 512 mu 0.68473245234741467572333410979588267821 pair (26, 35) pairs 2016
 table - mu 0.0024277476525853242767  mu - lb 0.0847324523474  >=1e-8: True
 max |norm-1| 2.1648e-16  CR bytes 0  trailing newline True
 significant digits histogram {18: 512}
 all match %.17e layout: True  min pair overlap 0.031471391
 diag(1,i,-1,-i): max 1-overlap of image with a member 1.2215081e-7  distinct images 64  fixed 0
 g^2 fixes a line: False

public-files/4x64_ARC.txt 7276ee8d32453283f4da1fd44a4efe486ccee00af92a0f0042048036a6972b3d
 count 512 mu 0.68584519266525466275903122588010493035 pair (45, 56) pairs 2016
 table - mu 0.001315007334745337241  mu - lb 0.0858451926653  >=1e-8: True
 max |norm-1| 5.7227e-16  CR bytes 0  trailing newline True
 significant digits histogram {15: 427, 14: 76, 13: 9}

public-files/4x64_bmea.txt 6127dfbfbd667754bb6d14affcfe057045177b5ad7df0a273e73d81d18aec041
 count 512 mu 0.68621708507469326655755244226969983883 pair (46, 48) pairs 2016
 table - mu 0.00094311492530673344245  mu - lb 0.0862170850747  >=1e-8: True
 max |norm-1| 7.7526e-21  CR bytes 0  trailing newline True
 significant digits histogram {20: 403, 19: 99, 18: 8, 17: 2}
```
Own symmetry and comparison script (double precision, standard library):
```
object coherence 0.684732452347 ; deviation from invariance under diag(1,i,-1,-i): max 4.943e-04, distinct images 64
ARC coherence 0.685845192665 ; deviation from invariance under diag(1,i,-1,-i): max 5.823e-01, distinct images 52
bmea coherence 0.686217085075 ; deviation from invariance under diag(1,i,-1,-i): max 5.814e-01, distinct images 51
object, consecutive blocks of 4 as orbits: max deviation 4.595e-04
exact orbit union rebuilt from vectors 1,5,9,...: coherence 0.684902423943
exact orbit union rebuilt from averaged representatives: coherence 0.684732469344
sorted overlap lists, max difference: object-ARC 0.0223, object-bmea 0.0289, ARC-bmea 0.0146
```
Supplied checker, run as in REPRODUCE.md:
```
file object/4x64_v3z4.txt sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9
d 4 n 64 pairs 2016
coherence 0.6847324523474146757233341097958826782122 at vectors 26 35 ; pairs within 1e-8: 372
below the table value 0.68716020 by 0.0024277477
below the best other public file 0.6858451926652547 by 0.0011127403
above the lower bound 0.60000000 by 0.08473245
PASS
```

The result is a genuine strict improvement on a listed sporadic row, so it passes as p1 only, within the confirmed scope above.

pass: true
