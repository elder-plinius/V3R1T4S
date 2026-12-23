# Novelty report: 22 lines in C^7, coherence 0.3210487025303
context: claude-code Agent subagent

Stance: rejected by default; accepted only because the checks below failed to find or build anything as good.

## 1. Primary table (fetched once, plain curl, User-Agent "V3R1T4S-novelty-check")
- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
- UTC 2026-12-23T16:38:04Z, HTTP 200, 57122 bytes, sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d (same as the claim's live_table_README.md hash)
- Row, quoted:
```
<tr><td>7</td><td>22</td><td>0.32172806</td><td>0.31943828</td><td>hlc</td><td><a href="CurrentBestPackings/7x22_hlc.txt">File</a></td><td></td></tr>
```
Not marked optimal (notes cell empty).

## 2. The object, recomputed
`check_submission.py` and my own numpy code (work script coh.py) agree:
```
file object/7x22_zthr.txt sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b
d 7 n 22 pairs 231
coherence 0.3210487025303190272134224830237872061629 at vectors 10 13 ; pairs within 1e-8: 216
below the table value 0.32172806 by 0.0006793575
below the best other public file 0.3212470867304 by 0.0001983842
above the lower bound 0.31943828 by 0.00161042
PASS
7x22 0.3210487025303 7x22_zthr.txt
```

## 3. Every public 7x22 file found, recomputed by me
Bare clone of gnikylime/GameofSloanes plus all refs/pull/*/head (PRs 1 to 33; PRs 1-10 closed, 11-33 open), every blob in the whole history whose path contains 7x22:
```
7x22 0.3212470867304 7x22_kfr__519dea99.txt
7x22 0.3215757297817 7x22_kfr__994a1f4d.txt
7x22 0.3215776478767 7x22_owhs__6fcc97be.txt
7x22 0.3216712177130 7x22_bmea__1e0ac538.txt
7x22 0.3217280551495 7x22_hlc__03561d8c.txt
7x22 0.3217280551495 7x22_hlc__f5b822cf.txt
7x22 0.3217291186747 7x22_hlc__77c53813.txt
```
(suffix = blob id; kfr 519dea99 is PR #24, 994a1f4d its superseded version, owhs PR #18, bmea PR #20, hlc = table and PRs #1, #2.)
Best public value 0.3212470867304. The claim is lower by 0.0001983842, and lower than the table by 0.0006793575. This is not a tie.
Branches of all 19 listed forks: no 7x22 blob beyond those above.
PR #20 was updated the same day (2026-12-23T14:16:02Z); its new cells are 7x24 and 7x31, not 7x22. PR #33 is 7x29 only. PR #32 is 6x49, 7x21, 4x49.

## 4. Third-party collections (cloned, path history searched for 7x22)
- https://github.com/TheBenMeadows/packing-records : game-of-sloanes/7x22.txt is the same blob as PR #20 (1e0ac538), 0.3216712177130.
- https://github.com/inSeas0n/complex-projective-frontier : artifacts/frontier/winning_frames/7x22.npy, recomputed 0.3217280551495, frame spectrum equal to the table's hlc file.
- https://github.com/RyanFDing/math-bounds-2026 : no 7x22 object; its own search log says "DONE 7x22 trials=834 best=0.322683927154 sota=0.321247086730".
- https://github.com/loopstudioapp/science : results/004-complex-line-packings has 7x18, 7x26, 7x31 but no 7x22.
- https://github.com/tretoef-estrella/sloane-coherence-records and /KADE : no 7x22 file.
- https://minmaxarena.com/en/problems/complex-projective-packing : instances d = 3 to 6 only; no d = 7.
- GitHub code search for "0.3210487" and "0.32104870": only unrelated files.

## 5. V3R1T4S project
- TROPHY_CASE.md and known-knowns/game-of-sloanes-complex-line-packings: grep for 7x22 and (7, 22) gives no hit.
- Pull requests of elder-plinius/V3R1T4S (all states, titles paged through): 43 mention this target; for d = 7 they cover n = 19, 20, 23, 24, 25, 26, 29, 30, 31, 32. None is (7,22); a body search of the 43 for 7x22, (7, 22) or 0.3210 gives none.

## 6. Literature
arXiv API queries (HTTP 200 each): "Game of Sloanes"; "complex projective" + packings + coherence; "Grassmannian frames"; Grassmannian + constellation + noncoherent, newest first. Web searches for new CP^6 packings and T=7, M=1 codebooks. No source gives 22 lines in C^7 at or below 0.3212.
- https://arxiv.org/abs/2504.21084 (abstract): genetic algorithm, configurations up to d = 6, n = 36.
- https://ar5iv.labs.arxiv.org/html/2207.06374 (table of tested sizes): for d = 7 only N = 7 to 19.
- https://arxiv.org/pdf/2608.16116v1 (text searched): 2d lines in C^d, so 14 lines for d = 7.
- 2612.22053, 2611.22763, 2605.04545, 2601.21009, 2510.25751, 2510.15070, 2410.15887 seen by title only.

## 7. Algebraic constructions and deletion
```
Welch bound C^7 n=21: 0.31622777
Welch bound C^7 n=22: 0.31943828
Welch bound C^7 n=23: 0.32232919
Welch bound C^7 n=24: 0.32494624
Welch bound C^7 n=25: 0.32732684
Welch bound C^7 n=26: 0.32950179
Welch bound C^7 n=27: 0.33149677
Welch bound C^7 n=28: 0.33333333
harmonic frames Z_22, 7-subsets 54264 best coherence 0.38342217
```
Every set of 23 or more lines in C^7 has coherence at least 0.32232919 (Welch), above the claim, so the object is not a larger known packing in disguise. That bounds the parent only, not its subsets; the best raw 22-subset values I found are in section 8 (column "raw best", all above 0.325). The 28-line equiangular tight frame has every overlap 1/3, so every subset of it has coherence 1/3. Harmonic frames from Z_22 reach only 0.38342217.

## 8. Derivation test: trivial edits plus local polish
Local descent (smoothed maximum, L-BFGS, all 22 vectors free, no symmetry) from every public 7x21 to 7x32 file in the clone: polish, small random kicks (scale 0.003 to 0.2), replace one vector, add one vector to 21, delete 1 to 10 vectors (all 23 for n = 23; the best 40 plus 20 random pairs of 276 for n = 24; greedy and random subsets above). Two smoothing schedules per start. Full output:
```
polish    7x22_bmea__1e0ac538      starts    1 raw best 0.3216712177 after local descent best 0.3216717642 median 0.3216722  t=10s
kick      7x22_bmea__1e0ac538      starts   40 raw best 0.3240992648 after local descent best 0.3216717237 median 0.3216720  t=14s
replace1  7x22_bmea__1e0ac538      starts   66 raw best 0.5671335279 after local descent best 0.3216717542 median 0.3261987  t=20s
polish    7x22_hlc__03561d8c       starts    1 raw best 0.3217280551 after local descent best 0.3217308546 median 0.3217311  t=20s
kick      7x22_hlc__03561d8c       starts   40 raw best 0.3245451415 after local descent best 0.3217292303 median 0.3217310  t=23s
replace1  7x22_hlc__03561d8c       starts   66 raw best 0.5764204669 after local descent best 0.3217303233 median 0.3264845  t=29s
polish    7x22_hlc__77c53813       starts    1 raw best 0.3217291187 after local descent best 0.3217308485 median 0.3217311  t=30s
kick      7x22_hlc__77c53813       starts   40 raw best 0.3238621677 after local descent best 0.3217300620 median 0.3217310  t=34s
replace1  7x22_hlc__77c53813       starts   66 raw best 0.5487976812 after local descent best 0.3217298080 median 0.3260550  t=54s
polish    7x22_hlc__f5b822cf       starts    1 raw best 0.3217280551 after local descent best 0.3217309702 median 0.3217312  t=54s
kick      7x22_hlc__f5b822cf       starts   40 raw best 0.3242312015 after local descent best 0.3217297596 median 0.3217310  t=60s
replace1  7x22_hlc__f5b822cf       starts   66 raw best 0.5502073026 after local descent best 0.3217301109 median 0.3260874  t=67s
polish    7x22_kfr__519dea99       starts    1 raw best 0.3212470867 after local descent best 0.3212521440 median 0.3212554  t=67s
kick      7x22_kfr__519dea99       starts   40 raw best 0.3234545356 after local descent best 0.3212477152 median 0.3212522  t=71s
replace1  7x22_kfr__519dea99       starts   66 raw best 0.5354282885 after local descent best 0.3212483382 median 0.3253227  t=78s
polish    7x22_kfr__994a1f4d       starts    1 raw best 0.3215757298 after local descent best 0.3215781953 median 0.3215785  t=79s
kick      7x22_kfr__994a1f4d       starts   40 raw best 0.3239955044 after local descent best 0.3215780066 median 0.3215783  t=82s
replace1  7x22_kfr__994a1f4d       starts   66 raw best 0.5358566338 after local descent best 0.3215778197 median 0.3260797  t=89s
polish    7x22_owhs__6fcc97be      starts    1 raw best 0.3215776479 after local descent best 0.3215786101 median 0.3215797  t=89s
kick      7x22_owhs__6fcc97be      starts   40 raw best 0.3237325840 after local descent best 0.3215784593 median 0.3215801  t=92s
replace1  7x22_owhs__6fcc97be      starts   66 raw best 0.5158170179 after local descent best 0.3215782036 median 0.3265738  t=98s
add1      7x21_gKmR__3b93b3b8      starts   40 raw best 0.5785023116 after local descent best 0.3228975035 median 0.3261488  t=102s
add1      7x21_hlc__09de72fd       starts   40 raw best 0.5371436568 after local descent best 0.3233867422 median 0.3267987  t=105s
add1      7x21_hlc__b66e9a00       starts   40 raw best 0.5566550660 after local descent best 0.3229381653 median 0.3264866  t=109s
add1      7x21_hlc__c79ec86c       starts   40 raw best 0.5474177212 after local descent best 0.3226001269 median 0.3266888  t=112s
add1      7x21_jde__c9f42e06       starts   40 raw best 0.5423177702 after local descent best 0.3227060888 median 0.3258832  t=116s
add1      7x21_kfr__34890b38       starts   40 raw best 0.5701157604 after local descent best 0.3228505309 median 0.3267530  t=119s
delete1   7x23_bmea__d478c655      starts   23 raw best 0.3253417037 after local descent best 0.3219267337 median 0.3236439  t=122s
delete1   7x23_hlc__1f59ffd1       starts   23 raw best 0.3253930683 after local descent best 0.3226217984 median 0.3237833  t=124s
delete1   7x23_kfr__27fc25b1       starts   23 raw best 0.3252839059 after local descent best 0.3224689011 median 0.3236414  t=125s
delete2   7x24_bmea__18f7f48a      starts   60 raw best 0.3285253026 after local descent best 0.3224295551 median 0.3246164  t=134s
delete2   7x24_bmea__5b64809a      starts   60 raw best 0.3288185345 after local descent best 0.3230906829 median 0.3253063  t=141s
delete2   7x24_bmea__bd0b5ba4      starts   60 raw best 0.3293574687 after local descent best 0.3220743157 median 0.3251420  t=148s
delete2   7x24_hlc__3cd0152a       starts   60 raw best 0.3296026881 after local descent best 0.3233854197 median 0.3251597  t=154s
delete2   7x24_hlc__428622ed       starts   60 raw best 0.3295997131 after local descent best 0.3224702186 median 0.3253376  t=159s
delete2   7x24_hlc__b1454770       starts   60 raw best 0.3295997131 after local descent best 0.3221594272 median 0.3251441  t=166s
delete2   7x24_kfkr__209d5b4f      starts   60 raw best 0.3293382078 after local descent best 0.3228717861 median 0.3246898  t=171s
delete2   7x24_kfr__078e74a9       starts   60 raw best 0.3290327352 after local descent best 0.3226995450 median 0.3251287  t=177s
delete2   7x24_kfr__b61fc392       starts   60 raw best 0.3288905936 after local descent best 0.3230868732 median 0.3249320  t=182s
delete2   7x24_kfr__b9eea5ce       starts   60 raw best 0.3291601136 after local descent best 0.3228216648 median 0.3250275  t=187s
delete2   7x24_owhs__f7e67888      starts   60 raw best 0.3293429575 after local descent best 0.3227739413 median 0.3250738  t=192s
delete3   7x25_bmea__e9a92136      starts   40 raw best 0.3320683282 after local descent best 0.3231376765 median 0.3261716  t=196s
delete3   7x25_hlc__47606a08       starts   40 raw best 0.3324800744 after local descent best 0.3229114599 median 0.3262084  t=199s
delete3   7x25_hlc__9c4bafec       starts   40 raw best 0.3324713811 after local descent best 0.3233983397 median 0.3266253  t=203s
delete3   7x25_hlc__e8a3ffda       starts   40 raw best 0.3324713811 after local descent best 0.3235947243 median 0.3262486  t=206s
delete3   7x25_kfkr__141999a4      starts   40 raw best 0.3320631403 after local descent best 0.3232063043 median 0.3259682  t=210s
delete3   7x25_kfr__1ea0b849       starts   40 raw best 0.3318724332 after local descent best 0.3232346039 median 0.3262758  t=213s
delete3   7x25_kfr__383ccb16       starts   40 raw best 0.3317489636 after local descent best 0.3231856882 median 0.3261125  t=217s
delete3   7x25_owhs__379fec3b      starts   40 raw best 0.3321199114 after local descent best 0.3232006667 median 0.3262599  t=221s
delete4   7x26_bmea__02de14aa      starts   40 raw best 0.3330718741 after local descent best 0.3238372034 median 0.3267313  t=225s
delete4   7x26_hlc__0fbada82       starts   40 raw best 0.3331543925 after local descent best 0.3229518035 median 0.3271889  t=228s
delete4   7x26_hlc__8bf398ae       starts   40 raw best 0.3331826964 after local descent best 0.3234182610 median 0.3270155  t=232s
delete4   7x26_hlc__bcd65b78       starts   40 raw best 0.3331543925 after local descent best 0.3235661869 median 0.3275177  t=235s
delete4   7x26_kfr__d75dad74       starts   40 raw best 0.3330718081 after local descent best 0.3235644700 median 0.3267745  t=239s
delete4   7x26_sol__e0c4ab23       starts   40 raw best 0.3331215137 after local descent best 0.3228631436 median 0.3265400  t=244s
delete5   7x27_AUTO__4900bfe4      starts   40 raw best 0.3333333333 after local descent best 0.3333334017 median 0.3333334  t=244s
delete5   7x27_hlc__922e31d6       starts   40 raw best 0.3333333272 after local descent best 0.3237054718 median 0.3278940  t=248s
delete5   7x27_jrr__03557739       starts   40 raw best 0.3333117118 after local descent best 0.3237463729 median 0.3277200  t=251s
delete5   7x27_jrr__732efddc       starts   40 raw best 0.3333117118 after local descent best 0.3237474784 median 0.3276327  t=255s
delete6   7x28_etf__db8c090b       starts   40 raw best 0.3333333333 after local descent best 0.3333334124 median 0.3333334  t=256s
delete7   7x29_bmea__c975d110      starts   15 raw best 0.3405428934 after local descent best 0.3239520493 median 0.3276229  t=257s
delete7   7x29_hlc__65834bbf       starts   15 raw best 0.3409042526 after local descent best 0.3236309302 median 0.3282977  t=258s
delete7   7x29_hlc__e48b79e2       starts   15 raw best 0.3408122838 after local descent best 0.3234158838 median 0.3278751  t=260s
delete7   7x29_hlc__edc43233       starts   15 raw best 0.3408122838 after local descent best 0.3243132992 median 0.3287366  t=262s
delete7   7x29_jrr__7a1bc7cf       starts   15 raw best 0.3407534234 after local descent best 0.3241789502 median 0.3282609  t=263s
delete7   7x29_jrr__c6b81c84       starts   15 raw best 0.3407621367 after local descent best 0.3229549576 median 0.3286685  t=264s
delete7   7x29_kfkr__235d957d      starts   15 raw best 0.3405523028 after local descent best 0.3240041383 median 0.3283371  t=265s
delete7   7x29_mxc__732ce7e2       starts   15 raw best 0.3403548925 after local descent best 0.3232241333 median 0.3275167  t=267s
delete7   7x29_oai__44738b15       starts   15 raw best 0.3406449649 after local descent best 0.3234922759 median 0.3271941  t=268s
delete7   7x29_oai__d8dc8686       starts   15 raw best 0.3406453969 after local descent best 0.3236579714 median 0.3285646  t=269s
delete7   7x29_owhs__f0dd1be0      starts   15 raw best 0.3405428931 after local descent best 0.3234500753 median 0.3273457  t=271s
delete7   7x29_sol__c4b1f64c       starts   15 raw best 0.3405452925 after local descent best 0.3244925143 median 0.3285011  t=272s
delete8   7x30_agf__7f392618       starts   15 raw best 0.3445250679 after local descent best 0.3231323896 median 0.3282547  t=274s
delete8   7x30_bmea__cf06555a      starts   15 raw best 0.3452270454 after local descent best 0.3239968836 median 0.3267554  t=275s
delete8   7x30_hlc__9e6bd1ec       starts   15 raw best 0.3463912141 after local descent best 0.3234317613 median 0.3276627  t=276s
delete8   7x30_kfkr__09be2551      starts   15 raw best 0.3461917040 after local descent best 0.3234753744 median 0.3277387  t=278s
delete8   7x30_kfkr__2166ee28      starts   15 raw best 0.3446171102 after local descent best 0.3233391452 median 0.3287857  t=279s
delete8   7x30_owhs__33ad5d4e      starts   15 raw best 0.3459604160 after local descent best 0.3241106006 median 0.3277598  t=280s
delete8   7x30_sol__f9bcfa48       starts   15 raw best 0.3459901688 after local descent best 0.3235275300 median 0.3278217  t=282s
delete9   7x31_bmea__152da8da      starts   15 raw best 0.3481332259 after local descent best 0.3239875107 median 0.3279473  t=283s
delete9   7x31_bmea__285da203      starts   15 raw best 0.3484800926 after local descent best 0.3242104239 median 0.3283210  t=284s
delete9   7x31_hlc__7374aa83       starts   15 raw best 0.3499031020 after local descent best 0.3228907533 median 0.3279353  t=285s
delete9   7x31_jrr__218e0a81       starts   15 raw best 0.3494156039 after local descent best 0.3235221438 median 0.3281817  t=286s
delete9   7x31_jrr__b3802069       starts   15 raw best 0.3494156039 after local descent best 0.3233442998 median 0.3277717  t=287s
delete9   7x31_kfr__83c855ab       starts   15 raw best 0.3487676273 after local descent best 0.3229313130 median 0.3277789  t=289s
delete9   7x31_lfrg__0059e27a      starts   15 raw best 0.3485089689 after local descent best 0.3233832816 median 0.3283361  t=290s
delete9   7x31_owhs__25ae6794      starts   15 raw best 0.3493594187 after local descent best 0.3239315707 median 0.3276091  t=291s
delete10  7x32_bmea__6e61eaa3      starts   15 raw best 0.3522003806 after local descent best 0.3230555095 median 0.3290466  t=293s
delete10  7x32_hlc__1ac17bdb       starts   15 raw best 0.3526071829 after local descent best 0.3237858567 median 0.3284249  t=295s
delete10  7x32_hlc__3f6171ef       starts   15 raw best 0.3526098207 after local descent best 0.3241564263 median 0.3281891  t=296s
delete10  7x32_hlc__578f4050       starts   15 raw best 0.3526071829 after local descent best 0.3231348320 median 0.3277095  t=297s
delete10  7x32_jrr__594fb773       starts   15 raw best 0.3522989653 after local descent best 0.3233705567 median 0.3279696  t=299s
delete10  7x32_jrr__a9f40918       starts   15 raw best 0.3522989651 after local descent best 0.3243163723 median 0.3284616  t=300s
delete10  7x32_kfr__565876a4       starts   15 raw best 0.3515186112 after local descent best 0.3235378264 median 0.3282049  t=301s
delete10  7x32_kfr__e11293f2       starts   15 raw best 0.3518993897 after local descent best 0.3234540246 median 0.3283818  t=303s
delete10  7x32_owhs__eb33849a      starts   15 raw best 0.3522962644 after local descent best 0.3233248937 median 0.3280532  t=304s
TOP derived, then LP polish
0.321247715234 -> 0.321247087082 kick 7x22_kfr__519dea99.txt
0.321248338234 -> 0.321247086863 replace1 7x22_kfr__519dea99.txt
0.321252143973 -> 0.321248481902 polish 7x22_kfr__519dea99.txt
DONE 307s
```
An earlier linear-programming polish run (stopped by me part-way, for speed) agrees on the best files:
```
POLISH 7x22_bmea__1e0ac538.txt      0.321671217713 -> 0.321671217713
   kicked polish best 0.321671217968
POLISH 7x22_hlc__03561d8c.txt       0.321728055149 -> 0.321728055149
   kicked polish best 0.321728055180
POLISH 7x22_hlc__77c53813.txt       0.321729118675 -> 0.321729118675
   kicked polish best 0.321729118675
POLISH 7x22_hlc__f5b822cf.txt       0.321728055149 -> 0.321728055149
   kicked polish best 0.321728055149
POLISH 7x22_kfr__519dea99.txt       0.321247086730 -> 0.321247086730
   kicked polish best 0.321247086730
POLISH 7x22_kfr__994a1f4d.txt       0.321575729782 -> 0.321575726564
```
No edit of a published object got below 0.3212470867. The claim is lower by 1.98e-4.

## 9. Invariants
```
7x22_zthr.txt
  mu 0.321048702530 active(1e-6) 216 inactive 15
  lowest overlaps [0.27796 0.27796 0.27796 0.30021 0.30021 0.30021 0.30623 0.30623 0.30623
 0.30963 0.30963 0.30963 0.3174  0.3174  0.3174 ]
  frame spectrum [2.96711  2.987476 3.072145 3.148565 3.188635 3.256624 3.379443]
7x22_bmea__1e0ac538.txt
  mu 0.321671217713 active(1e-6) 214 inactive 17
  lowest overlaps [0.24011 0.27126 0.27644 0.28994 0.3004  0.30048 0.3063  0.30876 0.30952
 0.30958 0.31372 0.31516 0.31626 0.31766 0.31914]
  frame spectrum [2.83023  2.99469  3.039751 3.143283 3.206763 3.357476 3.427805]
7x22_hlc__03561d8c.txt
  mu 0.321728055149 active(1e-6) 214 inactive 17
  lowest overlaps [0.22562 0.27346 0.28089 0.28303 0.28328 0.29611 0.30427 0.30478 0.30847
 0.31105 0.3142  0.31437 0.31751 0.31883 0.31928]
  frame spectrum [2.903851 2.96558  3.024866 3.126209 3.208917 3.316641 3.453935]
7x22_hlc__77c53813.txt
  mu 0.321729118675 active(1e-6) 214 inactive 17
  lowest overlaps [0.23162 0.26158 0.27684 0.28167 0.28949 0.29261 0.31047 0.31131 0.31204
 0.31308 0.31429 0.31555 0.3159  0.31611 0.31766]
  frame spectrum [2.900714 2.963256 3.017395 3.13002  3.211681 3.316084 3.460849]
7x22_hlc__f5b822cf.txt
  mu 0.321728055149 active(1e-6) 214 inactive 17
  lowest overlaps [0.22562 0.27346 0.28089 0.28303 0.28328 0.29611 0.30427 0.30478 0.30847
 0.31105 0.3142  0.31437 0.31751 0.31883 0.31928]
  frame spectrum [2.903851 2.96558  3.024866 3.126209 3.208917 3.316641 3.453935]
7x22_kfr__519dea99.txt
  mu 0.321247086730 active(1e-6) 217 inactive 14
  lowest overlaps [0.27591 0.28737 0.29092 0.29125 0.29257 0.29797 0.30866 0.30867 0.30942
 0.31055 0.3156  0.31742 0.31773 0.31959 0.32125]
  frame spectrum [2.869914 2.987204 3.049597 3.13873  3.211975 3.313513 3.429066]
7x22_kfr__994a1f4d.txt
  mu 0.321575729782 active(1e-6) 215 inactive 16
  lowest overlaps [0.23488 0.25821 0.26215 0.30003 0.3026  0.30286 0.30496 0.30776 0.30965
 0.31069 0.3113  0.31149 0.31466 0.31623 0.31876]
  frame spectrum [2.88934  2.971366 3.076273 3.129654 3.211638 3.301801 3.419928]
7x22_owhs__6fcc97be.txt
  mu 0.321577647877 active(1e-6) 216 inactive 15
  lowest overlaps [0.25789 0.27003 0.28801 0.28999 0.29198 0.29349 0.30569 0.30681 0.31171
 0.31285 0.31591 0.31704 0.31723 0.3175  0.32015]
  frame spectrum [2.850196 2.960785 3.04741  3.139774 3.215421 3.360424 3.425989]
```
The object's non-tight overlaps come in five equal triples, the mark of an order-3 symmetry; no public file shows this. Sorted overlaps differ from every public file by at least 1.3e-2 and spectra by at least 7.4e-2, so it is not a relabelling or unitary image of any of them.

## 10. Origin check
Running `find/orbit_search.py` with the command in REPRODUCE.md (it reads no packing from disk), then four other seeds with no public cutoff (bar 1.0):
```
after restarts 0.3210488979, after 361 hops 0.3210488038, written to orb.txt
after restarts 0.3218813643, after 150 hops 0.3218813643, written to orb_11.txt
after restarts 0.3212929213, after 150 hops 0.3212929213, written to orb_12.txt
after restarts 0.3215663813, after 181 hops 0.3215641071, written to orb_13.txt
after restarts 0.3215490568, after 367 hops 0.3215489099, written to orb_14.txt
orb.txt 0.3210488038 max diff of sorted overlaps vs claim 1.26e-04 spectrum diff 2.63e-04
```
After the linear-programming polish the first run gives:
```
orb_pol.txt 0.3210487025 max diff of sorted overlaps vs claim 6.46e-06 spectrum diff 1.37e-05
```
So the random-start run lands on the claimed packing, so the "no published seed" account is supported. The other seeds stop at worse packings, so this is one good seed of a random search, not a fault.

## 11. Coverage gaps
- A packing published without 7x22 in its path (inside an archive, or under another name), or on a site not indexed by the searches, could be missed. No .mat file in the main repository's history has 7x22 to 7x39 in its path. Fork trees were listed with errors suppressed, so a failed listing would not have shown.
- arXiv papers marked "title only" were not read in full; no paywalled literature was searched.
- For n = 24 and above only some of the 22-subsets were tried; local descent is a heuristic, so section 8 is evidence, not proof.
- Descent values in section 8 stop about 1e-6 to 5e-6 above a true local optimum; the top three were finished with the linear-programming polish. The gap to the claim is far larger.
- Bodies of V3R1T4S pull requests were searched only for those naming this target in the title.

## 12. Defects in the claim (minor, none affects novelty)
- Its list of other public files leaves out superseded versions (kfr 0.3215757297817, hlc 0.3217291186747) and the copy in complex-projective-frontier. All are worse than the best file it does name.

Verdict: strictly better than everything found, by 1.98e-4, and not obtained by trivial edits of any public object tested.

pass: true
