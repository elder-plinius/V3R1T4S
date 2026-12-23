# Criterion skeptic report: (7, 22) complex line packing

context: claude-code Agent subagent

confirmed_scope: The 22 vectors in C^7 stored in `object/7x22_zthr.txt` (sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b), read in the Game of Sloanes file layout and normalised, have coherence 0.3210487025303190... (mpmath, 40 digits), which is lower by 0.000679357... than the Best Coherence 0.32172806 listed for the row (7, 22), not marked provably optimal, in the README table fetched 2026-12-23T16:37:40Z; optimality is not shown.

Criterion met: the FULL success criterion is met. Neither partial win applies (p1: the row is inside the main grid and mu is 0.00161 above the bound; p2: no optimality certificate).

## Clause by clause
| clause | finding | result |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 7, n = 22, 308 numbers, stored norms within 1.91e-16 of 1 | met |
| a (d,n) row of the live table | row (7, 22) present | met |
| re-fetched live | fetched once by me; byte-identical to `live_table_README.md` | met |
| mu in mpmath at 40 digits after normalising | own code: 0.321048702530319027213422483023787206163 | met |
| strictly lower by at least 1e-8 | lower by 0.000679357469680973 | met |
| not marked provably optimal | notes cell is empty (the legend's circle and triangle are both absent) | met |
| mu at least the listed lower bound | above 0.31943828 by 0.00161042253031903 | met |
| at least 16 significant digits | 18 in every one of the 308 lines | met |
| file format | one number per line, real parts vector by vector, then imaginary parts | met |

## Output: live table (one plain curl, no retry)
```
2026-12-23T16:37:40Z
HTTP 200 bytes 57122
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  (my fetch)
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  live_table_README.md
334:<tr><td>7</td><td>22</td><td>0.32172806</td><td>0.31943828</td><td>hlc</td><td><a href="CurrentBestPackings/7x22_hlc.txt">File</a></td><td></td></tr>
335:<tr><td>7</td><td>23</td><td>0.32539307</td><td>0.32232919</td><td>hlc</td><td><a href="CurrentBestPackings/7x23_hlc.txt">File</a></td><td></td></tr>
```
The columns are d, n, Best Coherence, Lower Bound, Creator, Text File, Notes. The listed (7, 23) value is higher, so dropping a vector from that entry does not subsume this result.

## Output: my own mpmath check (mp.dps = 40; complex inner products of normalised vectors, all 231 pairs)
```
live row cells ['7', '22', '0.32172806', '0.31943828', 'hlc', '<a href="CurrentBestPackings/7x22_hlc.txt">File</a>', '']
lines 308 badly formed 0 significant digits min/max 18 18 CR bytes 0
max |norm-1| as stored 1.9032e-16
mu (mpmath 40 digits) 0.321048702530319027213422483023787206163 pair 10 13
table - mu 0.000679357469680973 >=1e-8: True ; > 0.000679: True
mu - lower bound 0.00161042253031903 True
Welch bound sqrt((n-d)/(d(n-1))) 0.31943828249997 mu-Welch 0.00161042003
kfr mu 0.32124708673035103308 kfr - mu 0.0001983842
pairs within 1e-8 of max: object 216 kfr 217
max difference of sorted overlap lists object/kfr 0.0129504
symmetry image [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9, 13, 14, 12, 16, 17, 15, 19, 20, 18, 21] worst sine 7.01975e-5 fixed [21] cube is identity True
```
The supplied `check_submission.py` (exact rational arithmetic) agrees:
```
coherence 0.3210487025303190272134224830237872061629 at vectors 10 13 ; pairs within 1e-8: 216
PASS
```

## Wording and origin
- Symmetry statement: correct. diag(1,1,1,w,w,w^2,w^2) permutes the 22 lines as 7 three-cycles and one fixed line, with sine at most 7.02e-5.
- Not a copy of `public-files/7x22_kfr.txt`: the sorted overlap lists, which do not change under unitary maps, reordering or phases, differ by up to 0.013. The object is also strictly better than that file.
- Origin: `find/orbit_search.py` starts from Gaussian random points and reads no packing. I ran the documented command three times, and once with the cutoff set to 1.0 so that no public value enters:
```
after restarts 0.3210488926, after 223 hops 0.3210488203   (documented command, first run, includes compilation)
after restarts 0.3210488979, after 361 hops 0.3210488038   (documented command, second run)
after restarts 0.3210488979, after 361 hops 0.3210488038   (documented command, third run)
after restarts 0.3210488979, after 361 hops 0.3210488038   (cutoff 1.0, no public value used)
```
- Polishing those outputs with `find/polish.py` (40 iterations per pass):
```
first-run output  start 0.3210488203 polish x1 0.321048703997 x2 0.321048702611 x3 0.321048702529 max overlap-list difference vs object 1.30e-06
cutoff-1.0 output start 0.3210488038 polish x1 0.321048702532 x2 0.321048702527 x3 0.321048702526 max overlap-list difference vs object 1.01e-05
```
So the origin account is reproducible. How the contributor actually worked is still their statement, which the files cannot prove; the criterion does not depend on it.

## Defects (none affects the criterion)
1. `REPRODUCE.md` gives 0.3210488038 and then 0.32104870253 to within 1e-11. My first run gave 0.3210488203, and one polish of it gave 0.321048703997, which is 1.5e-9 away; the later runs matched. The file does warn about floating-point differences.
2. The values for pull requests #18 and #20, the table file's 0.3217280551495, and the status "all open" are not backed by files in the folder. I did not check them, nor that the kfr file is what pull request #24 holds. They are outside the confirmed scope.
3. The result is an improvement on the listed table value only. It is not a proof of optimality, and I did not check for better packings published elsewhere.

pass: true
