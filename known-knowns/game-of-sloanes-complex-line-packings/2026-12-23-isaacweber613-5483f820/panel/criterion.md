# Criterion skeptic report: (7, 18)

context: claude-code Agent subagent

confirmed_scope: The 18 vectors in C^7 stored in object/7x18_zthr.txt (sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5), after normalisation, have coherence 0.304086075497503... (mpmath, 40 digits), which is at least the listed lower bound 0.30403450 and lower by 0.0000842845 than the Best Coherence 0.30417036 listed for the row (7, 18), not marked provably optimal, in the Game of Sloanes README table as fetched on 2026-12-23T16:52:38Z.

Verdict: the FULL success criterion is met. No partial win is claimed or needed; optimality is neither claimed nor shown.

## Clause by clause
| Clause | Finding | Met |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 7, n = 18; 252 = 2*7*18 numbers; norms within 2.4e-16 of 1 and normalised before use | yes |
| a (d,n) row of the live table | row (7, 18) is in the main table, README line 330 | yes |
| re-fetched live immediately before claiming | CLAIM.md states a fetch at 16:35:47Z; its file time is 16:37Z. My single fetch at 16:52:38Z has the same sha256 as live_table_README.md | yes |
| mpmath, 40 digits, after normalising | 0.304086075497503099839628322072 by my own code; the supplied exact-rational checker agrees | yes |
| strictly lower by at least 1e-8 | margin 8.4285e-5 | yes |
| not marked provably optimal | Notes cell empty (the legend's circle mark is absent; it is present on rows (7, 14) and (7, 15)) | yes |
| at least the listed lower bound | above 0.30403450 by 5.158e-5; also above the Welch bound I recomputed, 0.30403449605 | yes |
| at least 16 significant digits | every entry has 18; rounding all entries to 16 leaves the coherence unchanged to 1e-16 | yes |
| repository file format | one number per line, real parts vector by vector, then imaginary parts, the layout the README states; file name fits dxn_init.txt with a four-letter tag | yes |

## Wording and origin
- The claim compares with the live table's listed value, as the criterion does. It does not claim optimality or a proof.
- It also beats the two other public files supplied, 7x18_kfr.txt (0.3040927083726) and 7x18_lpcl.txt (0.3041178742869). The values quoted for 7x18_yhua.txt, 7x18_bmea.txt and 7x18_hlc.txt were not checked, as those files are not in the folder; the criterion does not depend on them.
- Origin is worded as the contributor's account and is not part of the criterion. Checked: the order-3 symmetry holds up to sine 1.51e-5 (claimed at most about 2e-5), permuting the vectors in 6 cycles of length 3 with none fixed; find/orbit_search.py and find/engine_ab.py read no packing from disk; the triple-product phases differ from both supplied public files, so the object is not a copy of either up to unitary equivalence, conjugation, phases or order.
- Not checked: the search in find/ was not rerun, because numpy, numba and scipy are not available here. The random-start origin is therefore not confirmed, and it is left out of confirmed_scope.

Defects: none affecting the criterion.

## Command output
Live table fetch (plain curl, one request, User-Agent V3R1T4S), started 2026-12-23T16:52:38Z, HTTP 200:
```
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  my fetch
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  live_table_README.md
5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5  object/7x18_zthr.txt
<tr><td>7</td><td>18</td><td>0.30417036</td><td>0.30403450</td><td>hlc</td><td><a href="CurrentBestPackings/7x18_hlc.txt">File</a></td><td></td></tr>
```
Own mpmath check (40 digits):
```
object/7x18_zthr.txt lines 252 CR 0 mu 0.304086075497503099839628322072 pair (2, 17) pairs 153 min pair 0.30408608 within1e-8 153
  T-mu 8.42845024969002e-5 >=1e-8 True mu-L 5.15754975030998e-5 max|norm-1| 2.3293e-16 sig digits min/max 18 18
  all lines one number: True
public-files/7x18_kfr.txt lines 252 CR 0 mu 0.304092708372616965317788354949 pair (15, 17) pairs 153 min pair 0.30409271 within1e-8 153
  T-mu 7.76516273830347e-5 >=1e-8 True mu-L 5.82083726169653e-5 max|norm-1| 2.02e-16 sig digits min/max 15 17
public-files/7x18_lpcl.txt lines 252 CR 0 mu 0.304117874286855149686839901226 pair (6, 11) pairs 153 min pair 0.30411787 within1e-8 153
  T-mu 5.24857131448503e-5 >=1e-8 True mu-L 8.33742868551497e-5 max|norm-1| 1.7697e-16 sig digits min/max 13 17
Welch 0.30403449605253
symmetry worst sine 1.5032824e-5 perm [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9, 13, 14, 12, 16, 17, 15] fixed 0 bijection True
```
Own invariants check:
```
mu with entries rounded to 16 significant digits 0.3040860754975030475
frame potential 46.29531244130619 Welch minimum 46.285714285714285
kfr sorted |triple-product phase| (816 triples): max diff 0.171057 mean diff 0.058887 rad frame potential 46.29654683731832
lpcl sorted |triple-product phase| (816 triples): max diff 0.216571 mean diff 0.053336 rad frame potential 46.30123052696477
```
Supplied checker, `python check_submission.py` with the arguments in REPRODUCE.md:
```
file object/7x18_zthr.txt sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5
d 7 n 18 pairs 153
coherence 0.3040860754975030998396283220715120889913 at vectors 2 17 ; pairs within 1e-8: 153
below the table value 0.30417036 by 0.0000842845
below the best other public file 0.3040927083726 by 0.0000066329
above the lower bound 0.30403450 by 0.00005158
PASS
```

pass: true
