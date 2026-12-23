# Criterion report: (d,n) = (5,48)

context: claude-code Agent subagent

confirmed_scope: The 48 vectors in C^5 in `object/5x48_zthr.txt` (sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc), read in the repository's file format and normalised, have coherence 0.53375737029660710053... at 40-digit mpmath precision, which is lower by 0.00721402970339... than the Best Coherence 0.54097140 listed for the row (5, 48), not marked provably optimal and with lower bound 0.50578054, in the live Game of Sloanes README table as fetched on 2026-12-23 at 16:17:56 UTC (sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d).

Verdict on scope: the FULL success criterion is met. No partial win is needed (p1 and p2 are not claimed and not met by this evidence: the row is inside the main grid, no lower bound is attained, and there is no optimality certificate).

## Clause by clause
| Clause | Finding | Met |
|---|---|---|
| 3 <= d <= 7 | d = 5 | yes |
| a (d,n) row of the live table | exactly one row (5,48) | yes |
| re-fetched live | own fetch, HTTP 200, 2026-12-23 16:17:56 UTC, byte-identical to `live_table_README.md` | yes, provided nothing changes before the claim is sent |
| mpmath, 40 digits, after normalising | own code, all 1128 pairs | yes |
| lower by at least 1e-8 | lower by 7.2e-3 | yes |
| not marked provably optimal | Notes cell is empty; the legend's mark is a circle (&#9675;) | yes |
| at least the listed lower bound | above it by 0.02798; the bound agrees with the Levenstein formula | yes |
| at least 16 significant digits | every one of the 480 numbers is written with 18 | yes |
| file format | 480 numbers, one per line, LF, real parts vector by vector, then imaginary parts; wrong layouts give 0.958 and 0.907, so the layout is not ambiguous | yes |

Subsumption: no table row with d <= 5 and n >= 48 has a value as low as this one, so it does not follow by deleting vectors from, or embedding, a listed packing. It is also lower than the two other public files supplied, and is not equivalent to either (the sorted moduli of inner products differ by up to 0.10).

## Output: own check (`check.py`, mpmath at 40 digits)
```
bytes 11754 CR 0 lines 480 ends with newline True tokens 480 one per line True
written significant digits min/max 18 18 zeros 0
short ones []
max |norm-1| 2.0845e-16
coherence (mp.dps=40) 0.5337573702966071005302944542811611235736 pair 20 34
misread as interleaved 0.958266232832
misread as transposed 0.90671170303
live rows (5,48): 1 [['5', '48', '0.54097140', '0.50578054', 'hlc', '<a href="CurrentBestPackings/5x48_hlc.txt">File</a>', '']]
table - mu 0.0072140297033928994697 >=1e-8 True
mu - lower bound 0.02797683029660710053 True
Levenstein formula 0.5057805389
provably optimal mark False
subsuming rows (d<=5,n>=48, value<=mu): []
d=5 rows n>=47: [['5', '47', '0.53660699', '0.50395263', 'oai'], ['5', '48', '0.54097140', '0.50578054', 'hlc'], ['5', '49', '0.54164128', '0.50751922', 'oai'], ['5', '50', '0.55173030', '0.50917508', 'hlc'], ['5', '85', '0.57735027', '0.54006172', 'BGMP']]
ARC 0.53470524637253725063 minus mu 0.00094787607593
  max diff of sorted |Gram| vs object 0.102424
krf 0.53470523497362181148 minus mu 0.000947864677015
  max diff of sorted |Gram| vs object 0.102424
symmetry: permutation True fixed 0 order3 True max sine 0.000455721
pairs within 1e-8 / 1e-12 of max 459 459
```
Live fetch (one plain curl, no retry):
```
Wed Dec 23 16:17:56 UTC 2026
200
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live.md
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc *object/5x48_zthr.txt
```
The supplied `check_submission.py` (exact rationals) was also run: same coherence, last line PASS.

## Origin statement
The search command in `REPRODUCE.md` was rerun on a copy of `find/`:
```
after restarts 0.5440151468, after 216 hops 0.5337576101, written to out.txt
after restarts 9.0000000000, after 0 hops 9.0000000000, written to out2.txt
```
(line 1: the documented seed; line 2: another seed, 777, which found nothing, as the claim warns.) Comparison with the object:
```
object 0.533757370297 rerun 0.533757610121 sorted |Gram| max diff rerun vs object 1.02e-03
rerun orbit symmetry max sine 1.5e-08
rerun vs object, line by line: same line order False max sine 1.52e-01
polished rerun 0.533757370297 sorted |Gram| max diff vs object 3.16e-15
```
So the supplied code, starting from pseudo-random numbers and reading no packing file, does arrive at the claimed packing (same inner-product moduli to 3e-15 after polishing). The stated approximate symmetry also holds: 16 orbits of size 3, no fixed line, largest sine 4.56e-4.

## Limits and wording defects (none affects the criterion)
1. The origin is history, reported "by the contributor's account". The rerun shows the route works, not that it was the route taken. It is left out of the confirmed scope.
2. The search takes a published coherence value (0.5347052349736) as its stopping bar for bad starts. That is a number, not a packing, so "without any published packing as a seed" stands, but the search was not blind to public results.
3. The values for pull requests #14 and #17 and for the table's own file (0.5409714007), and the open status of the pull requests, cannot be checked from the folder. The comparison here is with the table's listed value.
4. "Other public files known to us" is not a completeness statement. Nothing here shows that this is the best known packing anywhere, or that it is optimal.

pass: true
