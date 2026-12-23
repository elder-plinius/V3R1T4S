# Novelty report: 16 lines in C^7

context: claude-code Agent subagent
date: 2026-12-23, 17:49 to 17:59 UTC

Verdict: the object is strictly below every public value I found, is not equivalent to any public packing of this cell, and none of the
trivial edits I ran on public files reaches it. The margin over the best public file is small (1.21e-7) but both ends are converged, so it is real.

## 1. Primary table (one fetch, no retry)
- URL https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md, HTTP 200, started 2026-12-23T17:49:13Z,
  sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d (byte-identical to live_table_README.md)
- Row as fetched: `7 | 16 | 0.29278206 | 0.29277002 | jrr | 7x16_jrr.txt | (notes empty)`; not marked optimal.

## 2. Public files for the cell, recomputed (own script, exact rational arithmetic, square root at 50 digits)
```
pub/3608e9_7x16_jrr.txt 0.2927820573339132512842
pub/7x16_jde.txt 0.2927809151409455124948
pub/7x16_zthr.txt 0.2927724917909520755745
pub/9ba926_7x16_sol.txt 0.2927809151082274722035
pub/a55377_7x16_owhs.txt 0.2927726127172442331096
pub/a69bfb_7x16_hlc.txt 0.2927931252214590087040
```
Sources: 3608e9 jrr = table file; a69bfb hlc = PR #1/#2; 9ba926 sol = PR #14; a55377 owhs = PR #18; 7x16_jde = inSeas0n/complex-projective-frontier; zthr = the object.
The object is 1.209e-7 below owhs, 8.42e-6 below sol and 9.57e-6 below the table. The two copies in public-files/ are byte-identical to the originals.

## 3. Where I looked
- gnikylime/GameofSloanes: bare clone plus all 33 pull requests (`refs/pull/1..33/head`, open, closed and merged); every ref listed by file
  name. Only the four files above exist for 7x16. Newest is #33 (2026-12-23, 7x29).
- All branches of 19 forks on the fork list (47 refs), including commits pushed today: no other 7x16 file. No fork I queried has a release.
- https://github.com/loopstudioapp/science (only 7x18 at these sizes), https://github.com/TheBenMeadows/packing-records (7x18, 7x19; no 7x16),
  https://github.com/RyanFDing/math-bounds-2026 (d=7: 19, 21, 29), https://github.com/inSeas0n/complex-projective-frontier (7x16_jde,
  0.29278091514; its release v1.0.0 TeX source also lists (7,16) but nothing lower in the text I searched), https://github.com/tretoef-estrella/sloane-coherence-records (no 7x16).
- GitHub repository and code search for Game of Sloanes, Grassmannian packing and 7x16: nothing further.
- arXiv API query, submissions 2024-12-23 to 2026-12-23, on Game of Sloanes, Grassmannian frames/constellations/codebooks, ETFs, low coherence
  frames, complex projective packings (HTTP 200, up to 100 newest titles read). Opened: https://arxiv.org/html/2504.21084 (genetic algorithm,
  up to d=7; says it did not match or beat the table), https://arxiv.org/abs/2608.16116 (only 2d lines in C^d, so 14 in C^7),
  https://arxiv.org/html/2610.05302 (keyword scan, nothing for this cell), https://ar5iv.labs.arxiv.org/html/2207.06374 (no (7,16) value).
- V3R1T4S: 41 pull requests of elder-plinius/V3R1T4S with this target in the title, open, closed and merged: none for (7,16). TROPHY_CASE.md
  and the known-knowns folder of this target: no (7,16) entry.

## 4. Algebraic constructions
- Welch bound for (7,16) is 0.29277002188, 2.47e-6 below the object. An ETF would beat the claim, but none is known: the tables of
  https://ar5iv.arxiv.org/html/1504.00253 have (4,16), (6,16), (8,16) and (7,15) but no (7,16) or (9,16), and
  https://arxiv.org/pdf/1607.04528 reports a numerical search up to N=19 that finds only the known ETF classes. That is evidence, not a proof.
- Pure deletion cannot work: the Welch bound for n lines in C^7 is already above the object for every n >= 17:
```
16 Welch C^7 0.29277002
17 Welch C^7 0.29880715
18 Welch C^7 0.30403450
19 Welch C^7 0.30860670
```

## 5. Is it a trivial edit of a published file?
Own code: smoothed maximum with L-BFGS, then Newton on the optimality conditions. Polish of the files as published
(value, converged, active pairs, smallest multiplier):
```
jrr   0.2927820573339 -> 0.2927809148598  True 120 0.00797
sol   0.2927809151082 -> 0.2927809148598  True 120 0.00797
jde   0.2927809151409 -> 0.2927809148598  True 120 0.00797
hlc   0.2927931252215 -> 0.2927931252204  True 120 0.00763
owhs  0.2927726127172 -> 0.2927726127172  True 120 0.00809
zthr  0.2927724917910 -> 0.2927724917910  True 120 0.00818
```
owhs is already converged; its polish does not close the gap. jrr, sol and jde are one packing.

Invariants (all 120 overlaps are equal in each converged packing, so sorted overlaps say nothing beyond the value):
```
frame spectrum zthr 2.294554 2.29455  2.288798 2.287186 2.281254 2.277665 2.275992
frame spectrum owhs 2.295834 2.292841 2.292091 2.282718 2.281115 2.280112 2.275288
frame spectrum sol  2.310187 2.297729 2.293301 2.283744 2.278747 2.273636 2.262655
symmetry (from triple products): zthr order 3, one fixed line; owhs order 3, one fixed line; jrr/sol/jde/hlc trivial
max difference of sorted triple-product phases to the object: owhs 0.2715, jrr/sol/jde 0.1467, hlc 0.1966
equivalent to the object (permutation, unitary, conjugation): False for all five public files
```
Perturb-and-polish, deletion and extension: 1165 runs, 0 reached the object, 0 went below it. "hits" are runs at or below the object + 1e-10.

Perturbations of owhs that keep its order-3 symmetry (relative size at the end of the name):
```
owhs symmetric 0.01          runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 36
owhs symmetric 0.03          runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 36
owhs symmetric 0.1           runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 36
owhs symmetric 0.2           runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 34
owhs symmetric 0.3           runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 33
owhs symmetric 0.5           runs   36 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 7
owhs symmetric 0.4           runs   53 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 37
owhs symmetric 0.6           runs   53 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 2
owhs symmetric 0.8           runs   53 best 0.2927828904118 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
owhs symmetric 1.0           runs   52 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 1
```
Generic perturbations of owhs, sol, hlc, and owhs with 1 to 4 lines replaced by random ones:
```
hlc generic 0.01             runs    7 best 0.2927931252204 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
hlc generic 0.03             runs    6 best 0.2927931252204 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
hlc generic 0.1              runs    6 best 0.2927931252204 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
hlc generic 0.2              runs    6 best 0.2927931252204 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
hlc generic 0.3              runs    6 best 0.2927931252204 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
hlc generic 0.5              runs    6 best 0.2928825854629 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
owhs generic 0.01            runs   21 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 21
owhs generic 0.03            runs   21 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 21
owhs generic 0.1             runs   18 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 18
owhs generic 0.2             runs   18 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 18
owhs generic 0.3             runs   18 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 17
owhs generic 0.5             runs   18 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 1
sol generic 0.01             runs    7 best 0.2927809148598 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
sol generic 0.03             runs    7 best 0.2927809148598 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
sol generic 0.1              runs    6 best 0.2927809148598 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
sol generic 0.2              runs    6 best 0.2927809148598 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
sol generic 0.3              runs    6 best 0.2927809148598 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
sol generic 0.5              runs    6 best 0.2928906294195 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
owhs replace 1               runs   34 best 0.2927726127172 hits<=object+1e-10: 0 below object: 0 hits owhs value: 2
owhs replace 2               runs   34 best 0.2928075437653 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
owhs replace 3               runs   34 best 0.2928044055629 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
owhs replace 4               runs   34 best 0.2928051062419 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
```
Deletion from public 17 to 21 line files, one line added to the 7x15 ETF, then polish; and plain random starts:
```
del runs 145 secs 38
del1 76a965_7x17_hlc.txt     runs   17 best 0.2928080632372 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del1 7d4c95_7x17_kfr.txt     runs   17 best 0.2928103684286 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del1 921f07_7x17_bmem.txt    runs   17 best 0.2927847128287 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del1 ae2dc9_7x17_jrr.txt     runs   17 best 0.2928077215999 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del1 e8ed77_7x17_bmem.txt    runs   17 best 0.2927847128287 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del2 4ccdc5_7x18_yhua.txt    runs   60 best 0.2927921013647 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
del2 runs 96 secs 30
delrand 09de72_7x21_hlc.txt  runs    7 best 0.2928270120155 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 30d480_7x20_bmea.txt runs    7 best 0.2927935995825 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 34890b_7x21_kfr.txt  runs    7 best 0.2928149444934 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 3b93b3_7x21_gKmR.txt runs    7 best 0.2928070680106 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 4ccdc5_7x18_yhua.txt runs    7 best 0.2928111999291 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 62a6c0_7x18_kfr.txt  runs    7 best 0.2928274686346 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 92c9d6_7x19_kfr.txt  runs    7 best 0.2928062097557 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand 9eefe7_7x19_hlc.txt  runs    7 best 0.2928036868642 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand b58f3c_7x19_bmea.txt runs    7 best 0.2927916274591 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand b66e9a_7x21_hlc.txt  runs    7 best 0.2928131721570 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand b8fdb2_7x18_hlc.txt  runs    7 best 0.2927841208447 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand c9f42e_7x21_jde.txt  runs    7 best 0.2928169140784 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand e18c65_7x18_bmea.txt runs    6 best 0.2927929523529 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
delrand eaa3a8_7x20_hlc.txt  runs    6 best 0.2928249466951 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
add15 runs 38 secs 12
add1 6ec68d_7x15_etf.txt     runs   38 best 0.2928108209683 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
random generic               runs  134 best 0.2927893156824 hits<=object+1e-10: 0 below object: 0 hits owhs value: 0
```
Small and medium perturbations fall back to the published value; large ones land in other, worse minima. The object is a different local minimum.

## 6. Origin
The claim names owhs as the source of the idea to try order 3, and says no packing was used as a seed. The rebuild command
(`find/sym_newton.py rebuild 7 16 1 753 out.txt 3`) ran here and gave the object exactly:
```
start 753 (m3 w0001122 f1): coherence 0.2927724917910, exact local minimum: True, 120 pairs at the maximum, smallest curvature 1.2e-03
18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc *out.txt
```

## 7. Minor defect
- CLAIM.md says inSeas0n's file has "the same value" as `7x16_sol.txt`. It is 0.2927809151409 against 0.2927809151082: the same packing up to
  polish, but not the same value. No effect on the claim.

## 8. Coverage gaps
- Papers behind paywalls, private collections and unindexed files were not searched; the arXiv step was titles plus the papers listed.
  Work that gives only plots or bit error rates for T=7, M=1 could not be compared.
- Files were found by name; a 7x16 packing stored under an unusual name could be missed.
- The forks ayanava314 and bastmas6 were fetched but their releases were not queried.
- Deletion from 18 to 21 lines was sampled, not exhaustive; deletion of one line from all five public 7x17 files was exhaustive.
- Local minimality and convergence are floating-point tests. The perturbation counts are samples and do not prove that no edit of owhs can reach the object.

pass: true
