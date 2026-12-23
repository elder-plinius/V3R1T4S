# Novelty report: 48 lines in C^5, coherence 0.53375737029...
context: claude-code Agent subagent
role: novelty skeptic (default: reject)

## Result
The claimed object (`object/5x48_zthr.txt`, sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc) is strictly lower than every public (5,48) packing found: by 0.0072140304 against the table and by 0.0009478647 against the best open pull request. None of the trivial edits tried on published files reached it.

## Primary table (one plain curl, User-Agent `V3R1T4S-novelty-check`, no retry)
- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
- HTTP 200, requested 2026-12-23T16:18:24Z (server Date header: Wed, 23 Dec 2026 16:18:24 GMT), sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d (same hash as the one in CLAIM.md)
- row, verbatim: `<tr><td>5</td><td>48</td><td>0.54097140</td><td>0.50578054</td><td>hlc</td><td><a href="CurrentBestPackings/5x48_hlc.txt">File</a></td><td></td></tr>`

## Exact value of the object
`claim exact rational, sqrt at 50 digits 0.53375737029660710053029445428116112357363634249522` (own code: exact rational squared overlaps)

## Recomputed coherence of public files (own code, double precision)
These are the distinct file versions for n = 47 to 50 and 85 found in the full git history of the main repository, all its pull request heads (#1 to #33) and the branches of 18 forks, plus third-party files. `__xxxxxxx` is the git blob. `5x48_jde` comes from inSeas0n/complex-projective-frontier, `5x49_lpcl` from loopstudioapp/science, `5x50_bm` from TheBenMeadows/packing-records, `5x47_rfd` from RyanFDing/math-bounds-2026, `5x47_v3r` and `5x49_v3r` from V3R1T4S pull requests 856 and 847.
```
5x47_rfd.txt               n= 47 mu=0.528990641284 within1e-8=433 frame-spectrum [8.899   8.95316 9.71595 9.71595 9.71595]
5x47_v3r.txt               n= 47 mu=0.536548351067 within1e-8=124 frame-spectrum [8.70028 9.15722 9.49813 9.76302 9.88133]
5x48_jde.npy               n= 48 mu=0.534712703288 within1e-8=330 frame-spectrum [9.26006 9.3717  9.61815 9.81522 9.93487]
5x48_jde.txt               n= 48 mu=0.534712703288 within1e-8=330 frame-spectrum [9.26006 9.3717  9.61815 9.81522 9.93487]
5x49_jde.txt               n= 49 mu=0.540249950810 within1e-8=361 frame-spectrum [ 9.44716  9.52409  9.80255 10.07628 10.14992]
5x49_lpcl.txt              n= 49 mu=0.540083405662 within1e-8=369 frame-spectrum [ 9.31989  9.6434   9.87613 10.01391 10.14666]
5x49_v3r.txt               n= 49 mu=0.541460305643 within1e-8=1 frame-spectrum [ 9.34976  9.56234  9.75131 10.04897 10.28761]
5x50_bm.txt                n= 50 mu=0.546861547804 within1e-8=377 frame-spectrum [ 9.53958  9.6857   9.85246 10.33569 10.58657]
5x47_ejk__b3657f7.txt      n= 47 mu=0.552433745657 within1e-8=1 frame-spectrum [8.85469 9.22147 9.52401 9.60193 9.79789]
5x47_grai__147faa4.txt     n= 47 mu=0.534569966962 within1e-8=1 frame-spectrum [9.17256 9.20145 9.34408 9.53427 9.74764]
5x47_grai__f7a63be.txt     n= 47 mu=0.535734419104 within1e-8=1 frame-spectrum [9.12158 9.1924  9.29914 9.63235 9.75454]
5x47_hlc__2aad80d.txt      n= 47 mu=0.537198950775 within1e-8=353 frame-spectrum [ 8.76089  9.00679  9.35673  9.85688 10.01871]
5x47_hlc__381cae6.txt      n= 47 mu=0.537198950775 within1e-8=353 frame-spectrum [ 8.76089  9.00679  9.35673  9.85688 10.01871]
5x47_hlc__b242587.txt      n= 47 mu=0.537318711092 within1e-8=353 frame-spectrum [ 8.75305  9.18844  9.38008  9.60483 10.0736 ]
5x47_jrr__386dbdd.txt      n= 47 mu=0.536995612342 within1e-8=1 frame-spectrum [8.69344 9.16327 9.49206 9.76882 9.8824 ]
5x47_jrr__774dc99.txt      n= 47 mu=0.536995612342 within1e-8=1 frame-spectrum [8.69344 9.16327 9.49206 9.76882 9.8824 ]
5x47_oai__0853da4.txt      n= 47 mu=0.536606993011 within1e-8=3 frame-spectrum [8.70452 9.16049 9.4942  9.7609  9.87989]
5x47_oai__c9c95a4.txt      n= 47 mu=0.536606993011 within1e-8=3 frame-spectrum [8.70452 9.16049 9.4942  9.7609  9.87989]
5x47_sol__42cb8e1.txt      n= 47 mu=0.528990641284 within1e-8=433 frame-spectrum [8.899   8.95316 9.71595 9.71595 9.71595]
5x48_ARC__5c50878.txt      n= 48 mu=0.534705246373 within1e-8=308 frame-spectrum [9.32902 9.33685 9.59466 9.8121  9.92737]
5x48_ejk__61f445a.txt      n= 48 mu=0.553537488075 within1e-8=1 frame-spectrum [ 8.59552  9.55559  9.78832  9.88958 10.17099]
5x48_grai__2a92cc4.txt     n= 48 mu=0.535375253362 within1e-8=1 frame-spectrum [9.20611 9.38057 9.75305 9.78829 9.87199]
5x48_hlc__17be014.txt      n= 48 mu=0.540982295450 within1e-8=348 frame-spectrum [ 8.91923  9.02576  9.8779  10.00354 10.17357]
5x48_hlc__2a0d0e3.txt      n= 48 mu=0.540971400702 within1e-8=349 frame-spectrum [ 8.92554  9.02312  9.85596  9.97269 10.22269]
5x48_hlc__3ccc1af.txt      n= 48 mu=0.540971400702 within1e-8=349 frame-spectrum [ 8.92554  9.02312  9.85596  9.97269 10.22269]
5x48_krf__f838e70.txt      n= 48 mu=0.534705234974 within1e-8=313 frame-spectrum [9.29681 9.33592 9.63484 9.79903 9.9334 ]
5x48_sol__25eb678.txt      n= 48 mu=0.534715736242 within1e-8=318 frame-spectrum [9.26849 9.34573 9.64147 9.7782  9.96611]
5x49_ejk__e6c7e61.txt      n= 49 mu=0.557602317207 within1e-8=1 frame-spectrum [ 9.36811  9.61041  9.83097  9.99752 10.19299]
5x49_hlc__157e008.txt      n= 49 mu=0.543510999962 within1e-8=372 frame-spectrum [ 9.1433   9.42899  9.75861 10.07469 10.59441]
5x49_jrr__6da17db.txt      n= 49 mu=0.542761672051 within1e-8=2 frame-spectrum [ 9.37819  9.48677  9.84264 10.14279 10.14962]
5x49_jrr__c0b9e82.txt      n= 49 mu=0.542761672051 within1e-8=2 frame-spectrum [ 9.37819  9.48677  9.84264 10.14279 10.14962]
5x49_krf__546c678.txt      n= 49 mu=0.540053511847 within1e-8=1 frame-spectrum [ 9.32509  9.65905  9.82049 10.05562 10.13975]
5x49_krf__66cbc44.txt      n= 49 mu=0.540031930177 within1e-8=369 frame-spectrum [ 9.33238  9.64514  9.82386 10.05089 10.14772]
5x49_krf__68cef26.txt      n= 49 mu=0.540038526752 within1e-8=1 frame-spectrum [ 9.33275  9.64498  9.82426 10.05063 10.14737]
5x49_oai__40bfd53.txt      n= 49 mu=0.541641284682 within1e-8=1 frame-spectrum [ 9.3531   9.56486  9.7511  10.04949 10.28145]
5x49_oai__f78f4f4.txt      n= 49 mu=0.541641284682 within1e-8=1 frame-spectrum [ 9.3531   9.56486  9.7511  10.04949 10.28145]
5x49_sol__910ce90.txt      n= 49 mu=0.540083591144 within1e-8=362 frame-spectrum [ 9.31679  9.63945  9.88197 10.0193  10.14248]
5x50_ARC__95a45c5.txt      n= 50 mu=0.543124090732 within1e-8=377 frame-spectrum [ 9.49712  9.81391 10.11186 10.18882 10.38829]
5x50_JJ__15222a4.txt       n= 50 mu=0.561910707118 within1e-8=1 frame-spectrum [ 9.42628  9.63993 10.01761 10.22889 10.68729]
5x50_bmea__cb2f82d.txt     n= 50 mu=0.546861547804 within1e-8=377 frame-spectrum [ 9.53958  9.6857   9.85246 10.33569 10.58657]
5x50_djma__e79804d.txt     n= 50 mu=0.543162544859 within1e-8=1 frame-spectrum [ 9.50735  9.82881  9.89026 10.22788 10.54571]
5x50_grai__2e06ca2.txt     n= 50 mu=0.543160102273 within1e-8=11 frame-spectrum [ 9.50735  9.82881  9.89026 10.22788 10.54571]
5x50_grai__4b3796a.txt     n= 50 mu=0.546509244850 within1e-8=1 frame-spectrum [ 9.32097  9.8523  10.00333 10.33012 10.49328]
5x50_hlc__34f215d.txt      n= 50 mu=0.551730298648 within1e-8=377 frame-spectrum [ 9.58177  9.77054 10.04839 10.20045 10.39886]
5x50_hlc__ab68fb3.txt      n= 50 mu=0.551730298648 within1e-8=377 frame-spectrum [ 9.58177  9.77054 10.04839 10.20045 10.39886]
5x50_kfkr__457a1c3.txt     n= 50 mu=0.543105589234 within1e-8=377 frame-spectrum [ 9.46301  9.79477 10.10404 10.19053 10.44766]
5x50_sol__b373658.txt      n= 50 mu=0.543194178168 within1e-8=354 frame-spectrum [ 9.54001  9.77442  9.97882 10.1754  10.53135]
5x85_BGMPV__1b15ff0.txt    n= 85 mu=0.577350269190 within1e-8=1320 frame-spectrum [17. 17. 17. 17. 17.]
5x48_zthr.txt              n= 48 mu=0.533757370297 within1e-8=459 frame-spectrum [ 8.94732  9.13547  9.15912 10.37905 10.37905]
5x48_ARC.txt               n= 48 mu=0.534705246373 within1e-8=308 frame-spectrum [9.32902 9.33685 9.59466 9.8121  9.92737]
5x48_krf.txt               n= 48 mu=0.534705234974 within1e-8=313 frame-spectrum [9.29681 9.33592 9.63484 9.79903 9.9334 ]
```
The empty `5x47_oai__c9c95a4.txt` is reported as UNPARSED: it is 0 bytes in my copy; the version in the table's own folder was read.

## Trivial edits of published objects (own local optimiser, final smoothing leaves about 1e-6)
Local polish of the (5,48) files, 1 start without noise, 8 starts per noise level:
```
5x48_krf__f838e70.txt noise 0                        0.5347061951  best 0.5347061951  claim 0.5337573703 
5x48_krf__f838e70.txt noise 0.001                    0.5347061946  best 0.5347061946  claim 0.5337573703 
5x48_krf__f838e70.txt noise 0.01                     0.5347061952  best 0.5347061946  claim 0.5337573703 
5x48_krf__f838e70.txt noise 0.03                     0.5347139872  best 0.5347061946  claim 0.5337573703 
5x48_krf__f838e70.txt noise 0.1                      0.5347139858  best 0.5347061946  claim 0.5337573703 
5x48_krf__f838e70.txt noise 0.2                      0.5347155182  best 0.5347061946  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0                        0.5347061950  best 0.5347061946  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0.001                    0.5347061922  best 0.5347061922  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0.01                     0.5347061940  best 0.5347061922  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0.03                     0.5347139614  best 0.5347061922  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0.1                      0.5347139753  best 0.5347061922  claim 0.5337573703 
5x48_ARC__5c50878.txt noise 0.2                      0.5347170623  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0                                 0.5347136620  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0.001                             0.5347136293  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0.01                              0.5347136354  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0.03                              0.5347139490  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0.1                               0.5347141789  best 0.5347061922  claim 0.5337573703 
5x48_jde.npy noise 0.2                               0.5347139726  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0                        0.5347177633  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0.001                    0.5347175433  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0.01                     0.5347173869  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0.03                     0.5347170431  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0.1                      0.5347143174  best 0.5347061922  claim 0.5337573703 
5x48_sol__25eb678.txt noise 0.2                      0.5347139226  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0                       0.5347170500  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0.001                   0.5347170475  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0.01                    0.5347170338  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0.03                    0.5347170611  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0.1                     0.5347142316  best 0.5347061922  claim 0.5337573703 
5x48_grai__2a92cc4.txt noise 0.2                     0.5347150564  best 0.5347061922  claim 0.5337573703 
```
Deletion of one vector (every choice) from 49-line files, or of two (100 sampled pairs per file) from 50-line files, then polish. "raw" is the best value before polish:
```
5x49_krf__66cbc44.txt delete 1 (raw 0.54003193)      0.5347170678  best 0.5347170678  claim 0.5337573703 
5x49_krf__68cef26.txt delete 1 (raw 0.54003849)      0.5347170651  best 0.5347170651  claim 0.5337573703 
5x49_krf__546c678.txt delete 1 (raw 0.54005311)      0.5347170906  best 0.5347170651  claim 0.5337573703 
5x49_lpcl.txt delete 1 (raw 0.54008341)              0.5348309853  best 0.5347170651  claim 0.5337573703 
5x49_sol__910ce90.txt delete 1 (raw 0.54008359)      0.5349136723  best 0.5347170651  claim 0.5337573703 
5x49_jde.txt delete 1 (raw 0.54024995)               0.5349168470  best 0.5347170651  claim 0.5337573703 
5x49_v3r.txt delete 1 (raw 0.54146028)               0.5376746506  best 0.5347170651  claim 0.5337573703 
5x49_oai__f78f4f4.txt delete 1 (raw 0.54163860)      0.5376746050  best 0.5347170651  claim 0.5337573703 
5x50_kfkr__457a1c3.txt delete 2 (raw 0.54310559)     0.5386354177  best 0.5347170651  claim 0.5337573703 
5x50_ARC__95a45c5.txt delete 2 (raw 0.54312409)      0.5376453295  best 0.5347170651  claim 0.5337573703 
5x50_grai__2e06ca2.txt delete 2 (raw 0.54316010)     0.5376747125  best 0.5347170651  claim 0.5337573703 
5x50_djma__e79804d.txt delete 2 (raw 0.54316139)     0.5387206054  best 0.5347170651  claim 0.5337573703 
5x50_sol__b373658.txt delete 2 (raw 0.54319418)      0.5385893736  best 0.5347170651  claim 0.5337573703 
time stop
```
Adding one vector to 47-line files (40 tries each), then polish:
```
5x47_rfd.txt add 1                                   0.5347177513  best 0.5347177513  claim 0.5337573703 
5x47_grai__147faa4.txt add 1                         0.5347151225  best 0.5347151225  claim 0.5337573703 
5x47_grai__f7a63be.txt add 1                         0.5347164989  best 0.5347151225  claim 0.5337573703 
5x47_v3r.txt add 1                                   0.5376937027  best 0.5347151225  claim 0.5337573703 
5x47_oai__0853da4.txt add 1                          0.5376974378  best 0.5347151225  claim 0.5337573703 
5x47_jrr__386dbdd.txt add 1                          0.5376941518  best 0.5347151225  claim 0.5337573703 
5x47_hlc__2aad80d.txt add 1                          0.5377121409  best 0.5347151225  claim 0.5337573703 
5x47_hlc__b242587.txt add 1                          0.5377111207  best 0.5347151225  claim 0.5337573703 
5x47_ejk__b3657f7.txt add 1                          0.5469236350  best 0.5347151225  claim 0.5337573703 
```
Link with the strongest 47-line file (5x47_sol, pull request #14):
```
claim minus one, polished: min 0.53372105 over 16 deletions (5x47_sol 0.52899064)
5x47_sol plus random vector: runs 262 min 0.53471796
```

## Invariants
```
5x85 overlap values {0.0: 990, 0.333333: 540, 0.5: 720, 0.57735: 1320}
claim mu 0.5337573703 overlaps within 1e-6 of max 459 min overlap 0.000000 percentiles [0.      0.01615 0.01884 0.1449 ] frame potential 462.849980
krf mu 0.5347052350 overlaps within 1e-6 of max 313 min overlap 0.000151 percentiles [0.00265 0.01948 0.05054 0.09505] frame potential 461.113640
5x47_sol mu 0.5289906413 overlaps within 1e-6 of max 433 min overlap 0.000000 percentiles [0.      0.      0.      0.12227] frame potential 442.550132
claim-krf sorted overlaps: max abs diff 0.102424 mean abs diff 0.013685
delete any one from claim: lowest remaining mu 0.5337573703
5x48_jde.npy 0.5347127033 claim lower by 0.0009553330
5x48_jde.txt 0.5347127033 claim lower by 0.0009553330
5x48_ARC__5c50878.txt 0.5347052464 claim lower by 0.0009478761
5x48_ejk__61f445a.txt 0.5535374881 claim lower by 0.0197801178
5x48_grai__2a92cc4.txt 0.5353752534 claim lower by 0.0016178831
5x48_hlc__17be014.txt 0.5409822955 claim lower by 0.0072249252
5x48_hlc__2a0d0e3.txt 0.5409714007 claim lower by 0.0072140304
5x48_hlc__3ccc1af.txt 0.5409714007 claim lower by 0.0072140304
5x48_krf__f838e70.txt 0.5347052350 claim lower by 0.0009478647
5x48_sol__25eb678.txt 0.5347157362 claim lower by 0.0009583659
5x48_ARC.txt 0.5347052464 claim lower by 0.0009478761
5x48_krf.txt 0.5347052350 claim lower by 0.0009478647
```
The object's frame spectrum is [8.94732 9.13547 9.15912 10.37905 10.37905] with 459 near-maximal pairs; `5x48_krf` has [9.29681 9.33592 9.63484 9.79903 9.9334] with 313. It is not a relabelled or symmetric copy of a public (5,48) file.

## Origin check
Rerunning a copy of `find/orbit_search.py` with the arguments in REPRODUCE.md, which reads no packing from disk, printed:
`after restarts 0.5440151468, after 216 hops 0.5337576101, written to out.txt`
So the basin is reachable from random starts, with no published seed. The bar 0.5347052349736 is passed only as an early-stopping number. A copy of `find/polish.py` applied to that output then printed: `polished rerun 0.533757370297`, the claimed value.

## Algebraic constructions
- 85-line file 5x85_BGMPV: overlap values are 0, 1/3, 1/2 and 0.57735 only (counts above). A 48-subset therefore has coherence 0.57735 or at most 1/2, and the listed lower bound for 48 lines, 0.50578054, excludes the second case. So no 48-subset is at or below the claim.
- Harmonic frames, every choice of 5 characters, for the cyclic groups of order 48 to 90 and 26 non-cyclic abelian groups of order 48 to 81. Best values:
```
groups 69 secs 3
0.6000000000 (4, 12) (8, 31, 43, 46)
0.6000000000 (2, 24) (4, 25, 30, 43)
0.6172865421 (48,) (12, 14, 17, 35)
0.6214045566 (51,) (5, 34, 41, 47)
0.6270064473 (8, 8) (5, 28, 35, 40)
0.6271857908 (52,) (17, 40, 48, 51)
0.6295521189 (54,) (17, 26, 41, 51)
0.6336012749 (50,) (7, 21, 47, 48)
```
All are at least 0.6, far above the claim. The maximal set of mutually unbiased bases (30 lines) and a SIC (25 lines) in C^5 have too few lines.

## Sources opened
- https://github.com/gnikylime/GameofSloanes: bare clone with all pull request refs, list of all 33 pull requests, comments mentioning 48. Files for this cell in pull requests: #14 sol, #17 grai, #19 ARC, #30 krf. #20 was updated today (2026-12-23T14:16Z) with 7x24 and 7x31 only.
- Branches of these forks: HowieHwong, JosiahPark, RyanFDing, TheBenMeadows, angusforbes, arhancanli, ayanava314, chuan97, cmx-zju, djma, dustinmixon, gskopp, henrycohn, inSeas0n, kelvinfkr, lefrager-lab, owhs, tretoef-estrella.
- https://github.com/inSeas0n/complex-projective-frontier: has 5x48_jde, 0.5347127033 (this public file is missing from CLAIM.md, but is worse than krf).
- https://github.com/RyanFDing/math-bounds-2026: its survey table lists 0.5347052349736219 (pull request #30) as the best (5,48); its own runs reached 0.537672552835.
- https://github.com/loopstudioapp/science, https://github.com/TheBenMeadows/packing-records, https://github.com/tretoef-estrella/sloane-coherence-records, https://github.com/BeaconLight-Research/real-etf-repository, https://github.com/henrycohn/line-packings (real lines), https://github.com/daniel-munro/leaps-in-bounds: file lists, no (5,48) file.
- GitHub code search for 5x48 file names and for 0.5337573: no other (5,48) packing found.
- arXiv API, 11 queries, entries since 2024-12-23 listed by title. Text of https://arxiv.org/abs/2504.21084 searched: its comparison covers n up to 43 and says it did not beat the table. Text of https://arxiv.org/abs/2510.15070 searched: Grassmannian constellations with T = 2M, no C^5 result. Three web searches gave no (5,48) result.
- V3R1T4S: TROPHY_CASE.md has no line-packing entry for this cell; the Game of Sloanes folder of known-knowns/ was searched for "5x48", "(5, 48)" and "n": 48, and the only hits are for d = 6; titles of 1486 open and closed pull requests of https://github.com/elder-plinius/V3R1T4S show C^5 claims for n = 32, 33, 34, 36, 38, 47 and 49, none for 48.

## Coverage gaps
- Release archives (including the inSeas0n v1.0.0 paper and archive) were not opened. Private or unindexed files cannot be seen. One old fork (bastmas6, last push 2025-06-18, merged as pull request #3) was not fetched.
- Paywalled literature on Grassmannian codebooks was not searched; other arXiv hits were judged by title only.
- Two-vector deletion was sampled, not exhaustive, and covers only the 50-line files shown.
- Edits were tested with my own optimiser and limited starts, so this is evidence and not proof that no edit reaches the claim.
- The weaker files 5x49 jrr, hlc and ejk and 5x50 bmea, grai (first version), hlc and JJ were recomputed but not used as edit seeds.
- Process note: one wildcard read of a shared temporary log folder also showed me a folder-size listing of other run folders (names and sizes, no contents). I did not open those folders or use that listing.

## Defects in the claim text (minor)
- The list of other public files omits 5x48_jde (0.5347127033). It does not change the best public value.

pass: true
