# Novelty panel: 18 lines in C^7, coherence 0.30408607549750

context: claude-code Agent subagent

Verdict: new as far as I could establish. The object is strictly below every public file and value I found for (7, 18). The nearest is `public-files/7x18_kfr.txt` at 0.3040927083726, a margin of 6.63e-6, which is more than the required 1e-8. None of the trivial edits I tried on public files reaches it.

## 1. Primary table
One plain curl, User-Agent "V3R1T4S novelty check", no retry, 2026-12-23T16:52:33Z:

    200 https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
    sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d
    330:<tr><td>7</td><td>18</td><td>0.30417036</td><td>0.30403450</td><td>hlc</td><td><a href="CurrentBestPackings/7x18_hlc.txt">File</a></td><td></td></tr>

Best Coherence 0.30417036, lower bound 0.30403450, not marked optimal. The hash equals that of `live_table_README.md`.

`check_submission.py` on the object (run here):

    sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5
    coherence 0.3040860754975030998396283220715120889913 at vectors 2 17 ; pairs within 1e-8: 153
    below the table value 0.30417036 by 0.0000842845
    below the best other public file 0.3040927083726 by 0.0000066329
    PASS

## 2. Every public file found, coherence recomputed with my own 50-digit code
Sources: a bare clone of gnikylime/GameofSloanes with all pull request heads (#1 to #33, open, merged and closed), all branches of 19 forks, the full history of those refs, and the third-party collections. `gos-` is a git blob, `jde` is inSeas0n/complex-projective-frontier, `rfd` is RyanFDing/math-bounds-2026, `BMrec` is TheBenMeadows/packing-records, `lpcl` is loopstudioapp/science. `7x18_zthr.txt` is the claim.

    18 0.3040860754975030 7x18_zthr.txt
    18 0.3040927083726169 7x18_kfr.txt
    18 0.3040927083726169 gos-62a6c0b_7x18_kfr.txt
    18 0.3040997040154403 gos-e2d5c82_7x18_kfr.txt
    18 0.3041088347572944 gos-8a27b00_7x18_kfr.txt
    18 0.3041178742868551 7x18_lpcl.txt
    18 0.3041178742868551 lpcl_7x18.txt
    18 0.3041191702383987 gos-4ccdc56_7x18_yhua.txt
    18 0.3041261366843208 gos-c04c04d_7x18_kfkr.txt
    18 0.3041351242322191 jde_7x18.txt
    18 0.3041427398292021 BMrec_7x18.txt
    18 0.3041427398292021 gos-e18c650_7x18_bmea.txt
    18 0.3041703585956565 gos-b8fdb25_7x18_hlc.txt
    19 0.3086389760037829 rfd_7x19.txt
    19 0.3087513301391312 gos-92c9d66_7x19_kfr.txt
    19 0.3087816383781863 gos-fc39fa5_7x19_kfr.txt
    19 0.3088128318649507 jde_7x19.txt
    19 0.3088197754814121 gos-d3ce1b7_7x19_kfr.txt
    19 0.3088364002013679 BMrec_7x19.txt
    19 0.3088364002013679 gos-b58f3c5_7x19_bmea.txt
    19 0.3088471825402979 gos-9eefe7b_7x19_hlc.txt
    20 0.3130761407816107 BMrec_7x20.txt
    20 0.3130761407816107 gos-30d480c_7x20_bmea.txt
    20 0.3131665573342010 gos-9d1b6a5_7x20_kfkr.txt
    20 0.3133459565119942 gos-eaa3a8a_7x20_hlc.txt
    21 0.3171340768548855 gos-c9f42e0_7x21_jde.txt
    21 0.3171340768548855 jde_7x21.txt
    21 0.3171348845132039 rfd_7x21.txt
    21 0.3172004862419988 gos-34890b3_7x21_kfr.txt
    21 0.3172948732549732 gos-b66e9a0_7x21_hlc.txt
    21 0.3172948732549736 gos-09de72f_7x21_hlc.txt
    21 0.3173374223466920 gos-3b93b3b_7x21_gKmR.txt
    21 0.3177744725641360 gos-c79ec86_7x21_hlc.txt

Pull requests with a (7, 18) file: #16 (yhua), #20 (bmea), #24 (kfr, three successive versions); kfkr is in branch history. RyanFDing's own best-known list also gives 0.30409270837 (PR #24) for this cell. A second look at 17:00:13Z showed no pull request after #33.

## 3. Literature, code and project records
- arXiv API, all:"Game of Sloanes": one hit, 1907.07848 (HTTP 200). A second query (packings with Grassmannian, coherence or complex projective in the abstract, 2024-12-23 to 2026-12-23) returned titles only; none concerns 18 lines in C^7.
- Four web searches and several GitHub code and repository searches found no other (7, 18) value.
- V3R1T4S: 1487 pull requests listed (highest number 1547) and searched for this cell. None targets (7, 18); the nearest are #1142 (7, 19) and #1148 (7, 20). TROPHY_CASE.md has no matching entry. known-knowns/ has 26 folders for this target, none for (7, 18).

Sources opened:
- https://github.com/gnikylime/GameofSloanes (git, pull request list, forks, releases, issues)
- https://github.com/loopstudioapp/science
- https://github.com/TheBenMeadows/packing-records
- https://github.com/RyanFDing/math-bounds-2026
- https://github.com/inSeas0n/complex-projective-frontier
- https://github.com/tretoef-estrella/sloane-coherence-records (file list only)
- https://github.com/elder-plinius/V3R1T4S (pull request titles and bodies)
- https://arxiv.org/abs/2510.15070, https://arxiv.org/abs/2601.21009, https://arxiv.org/abs/2504.21084, https://arxiv.org/abs/2207.06374 (abstracts)
- https://ar5iv.labs.arxiv.org/html/1504.00253 (tables of equiangular tight frames)

## 4. Deletion and algebraic constructions

    Welch n=18 0.3040344961; n=19 0.3086066999; increasing for 19..49: True
    harmonic frames group (18,) best 7-subset coherence 0.37796447
    harmonic frames group (3, 6) best 7-subset coherence 0.37796447

The Welch bound for 19 to 49 lines in C^7 is at least 0.3086067, and any larger set contains 19 lines, so no packing of 19 or more lines can be at or below the claim. Deletion alone is therefore excluded, for known and unknown packings alike. Only an 18-line construction could compete. An equiangular tight frame would have 0.3040345; the tables of known frames in 1504.00253 (2015) list only 14, 15, 28 and 49 vectors for d = 7 (n = 8, the simplex, is trivial), and contain neither (7, 18) nor (11, 18). Harmonic frames on both abelian groups of order 18 (exhaustive) are far worse.

## 5. Is it a published object after trivial edits?
Invariants against the claim (sorted overlaps, sorted real parts of triple products, frame spectrum):

    name mu min_overlap pairs_within_1e-7_of_max max|d overlaps| max|d Re triple| max|d spec| spectrum
    CLAIM    0.3040860754975 0.304086 153 0.00e+00 0.00e+00 0.00e+00 [2.49441 2.56512 2.56756 2.57051 2.57794 2.60129 2.62316]
    kfr      0.3040927083726 0.304093 153 6.63e-06 3.72e-03 3.08e-02 [2.52096 2.53434 2.5436  2.5676  2.59056 2.60216 2.64078]
    kfr_e2d  0.3040997040154 0.304100 153 1.36e-05 3.04e-03 2.74e-02 [2.50588 2.53776 2.55697 2.56546 2.57935 2.61844 2.63613]
    kfr_8a2  0.3041088347573 0.304109 153 2.28e-05 3.16e-03 3.52e-02 [2.50615 2.52993 2.55833 2.56582 2.57865 2.61323 2.6479 ]
    lpcl     0.3041178742869 0.304118 153 3.18e-05 4.19e-03 4.30e-02 [2.50556 2.52209 2.54347 2.57187 2.5928  2.62374 2.64048]
    yhua     0.3041191702384 0.304115   1 3.31e-05 4.19e-03 4.30e-02 [2.50559 2.52211 2.54347 2.57187 2.5928  2.62371 2.64046]
    kfkr     0.3041261366843 0.304125   8 4.01e-05 3.44e-03 4.29e-02 [2.49476 2.52225 2.54544 2.57774 2.59911 2.61856 2.64213]
    jde      0.3041351242322 0.304135 153 4.90e-05 3.64e-03 3.86e-02 [2.48137 2.52656 2.55162 2.57762 2.60048 2.62147 2.64089]
    bmea     0.3041427398292 0.304143 153 5.67e-05 3.56e-03 4.56e-02 [2.49493 2.51956 2.53302 2.57271 2.60298 2.62939 2.6474 ]
    hlc      0.3041703585957 0.304170 153 8.43e-05 2.95e-03 5.02e-02 [2.4765  2.51497 2.54428 2.57278 2.59756 2.63566 2.65826]

All these packings are numerically equiangular or nearly so, so the overlaps alone say little. The triple products and spectra differ far beyond rounding. The claim has 3 line automorphisms (triple products matched to 2e-4); every public (7, 18) file has only 1.

First and second order optimality (KKT residual, lowest Hessian eigenvalue on the critical space, unitary and phase freedom removed):

    CLAIM    mu 0.304086075498 active 153 KKT residual 7.9e-08 critical dim 15 lowest eigenvalue 0.002302
    kfr      mu 0.304092708373 active 153 KKT residual 3.6e-08 critical dim 15 lowest eigenvalue 0.00201

The same holds for the other files after polish (lowest eigenvalue between 0.000785 and 0.002127). Numerically each is a separate strict local minimum, so a local polish cannot join them.

Own polish (smoothed maximum with L-BFGS, then sequential linear programming), no perturbation:

    BMrec_7x18.txt               0.304142739829 slp only 0.304142739829  smooth+slp 0.304142739957
    gos-4ccdc56_7x18_yhua.txt    0.304119170238 slp only 0.304117874291  smooth+slp 0.304117874295
    gos-62a6c0b_7x18_kfr.txt     0.304092708373 slp only 0.304092708372  smooth+slp 0.304092708442
    gos-8a27b00_7x18_kfr.txt     0.304108834757 slp only 0.304108834756  smooth+slp 0.304108834882
    gos-b8fdb25_7x18_hlc.txt     0.304170358596 slp only 0.304170358595  smooth+slp 0.304170358630
    gos-c04c04d_7x18_kfkr.txt    0.304126136684 slp only 0.304125840157  smooth+slp 0.304125840051
    gos-e18c650_7x18_bmea.txt    0.304142739829 slp only 0.304142739829  smooth+slp 0.304142739957
    gos-e2d5c82_7x18_kfr.txt     0.304099704015 slp only 0.304099704015  smooth+slp 0.304099704048
    jde_7x18.txt                 0.304135124232 slp only 0.304135124214  smooth+slp 0.304135124200
    lpcl_7x18.txt                0.304117874287 slp only 0.304117874283  smooth+slp 0.304117874455
    7x18_zthr.txt                0.304086075498 slp only 0.304086075497  smooth+slp 0.304086075501
    zero seconds 20

The same with random perturbations of relative size 0.001, 0.003, 0.01, 0.03, 0.05, 0.1, 0.2 and 0.3 (all sizes pooled per file):

    BMrec_7x18               runs  43 best 0.304143014127
    gos-4ccdc56_7x18_yhua    runs  31 best 0.304117874282
    gos-62a6c0b_7x18_kfr     runs 173 best 0.304092708385
    gos-8a27b00_7x18_kfr     runs  43 best 0.304108834765
    gos-b8fdb25_7x18_hlc     runs  47 best 0.304170769149
    gos-c04c04d_7x18_kfkr    runs  41 best 0.304126129880
    gos-e2d5c82_7x18_kfr     runs  32 best 0.304099704024
    jde_7x18                 runs  34 best 0.304135395609
    lpcl_7x18                runs  41 best 0.304117874281
    TOTAL 485 best 0.304092708385 hits of claim 0 below kfr 0

Larger perturbations of the best public file:

    kfr rel.pert 0.4 runs 25 best 0.304092708401 median 0.30409271 back to kfr 21 below kfr 0
    kfr rel.pert 0.5 runs 25 best 0.304092709201 median 0.30438359 back to kfr 1 below kfr 0
    kfr rel.pert 0.6 runs 24 best 0.304194942402 median 0.30443043 back to kfr 0 below kfr 0
    kfr rel.pert 0.8 runs 24 best 0.304265938882 median 0.30437344 back to kfr 0 below kfr 0

Deletion from public packings of 19 to 22 lines, then the coarse-to-fine polish without added noise (all 19 deletions for n = 19, 40 random ones otherwise):

    BMrec_7x19               deletions  19 best raw 0.3088364002 best polished 0.304133520699  <0.3040927083: 0
    BMrec_7x20               deletions  40 best raw 0.3130761408 best polished 0.304232104545  <0.3040927083: 0
    gos-34890b3_7x21_kfr     deletions  40 best raw 0.3172004862 best polished 0.304153974200  <0.3040927083: 0
    gos-519dea9_7x22_kfr     deletions  40 best raw 0.3212470867 best polished 0.304177036625  <0.3040927083: 0
    gos-92c9d66_7x19_kfr     deletions  19 best raw 0.3087513301 best polished 0.304193119358  <0.3040927083: 0
    gos-9d1b6a5_7x20_kfkr    deletions  40 best raw 0.3131663535 best polished 0.304154463566  <0.3040927083: 0
    gos-9eefe7b_7x19_hlc     deletions  19 best raw 0.3088471825 best polished 0.304138355696  <0.3040927083: 0
    gos-d3ce1b7_7x19_kfr     deletions  19 best raw 0.3088197755 best polished 0.304149201534  <0.3040927083: 0
    gos-eaa3a8a_7x20_hlc     deletions  40 best raw 0.3133459565 best polished 0.304179121960  <0.3040927083: 0
    gos-fc39fa5_7x19_kfr     deletions  19 best raw 0.3087816384 best polished 0.304222538242  <0.3040927083: 0
    jde_7x19                 deletions  19 best raw 0.3088128319 best polished 0.304221009527  <0.3040927083: 0
    jde_7x21                 deletions  40 best raw 0.3171340769 best polished 0.304178416438  <0.3040927083: 0
    rfd_7x19                 deletions  19 best raw 0.3086389760 best polished 0.304202478741  <0.3040927083: 0
    rfd_7x21                 deletions  40 best raw 0.3171348839 best polished 0.304190095123  <0.3040927083: 0
    del seconds 61

Public 17-line packings plus one line, then polish; and plain random starts:

    add-703e9cd_7x17_jrr.txt plus one line, runs 30 best polished 0.304225758546
    add-76a9658_7x17_hlc.txt plus one line, runs 30 best polished 0.304200386786
    add-7d4c957_7x17_kfr.txt plus one line, runs 30 best polished 0.304187981526
    add-921f07c_7x17_bmem.txt plus one line, runs 30 best polished 0.304122497168
    add-ae2dc9b_7x17_jrr.txt plus one line, runs 30 best polished 0.304228893772
    add-e8ed770_7x17_bmem.txt plus one line, runs 29 best polished 0.304177942749
    random starts 358 best 0.304105378687 <0.3040927083: 0 <=claim+1e-9: 0 quantiles [0.30416935 0.30423855 0.30439795]
    rand seconds 50

No run reached the claim, or even went below the best public file.

Origin: I ran `find/orbit_search.py` and `find/polish.py` with the command in `REPRODUCE.md`. The code reads no packing, and it gave:

    after restarts 0.3040861046, after 150 hops 0.3040861046, written to out.txt
    0.304086075501

This supports the statement that the object comes from random starts with a prescribed order-3 symmetry, not from a published seed.

## 6. Defects and coverage gaps
- Minor: `CLAIM.md` does not list the public file 7x18_jde.txt (inSeas0n/complex-projective-frontier, 0.3041351242322) or the earlier kfr and kfkr versions. All are worse than the claim.
- Perturbation, deletion, added-line and random-start runs whose smoothed result stayed at or above 0.30412 skipped the final linear programming stage, so the bests printed for the weaker files can be up to about 1e-5 high. That stage was applied whenever a run came close to the claim. Hence some values in the pooled list exceed the plain polish by up to about 4e-7.
- The perturbation, deletion and random-start tests are samples, not proofs. The Hessian test is in floating point.
- One file outside the permitted list (V3R1T4S known-unknowns/physics/game-of-sloanes-complex-line-packings.md) was opened by a command whose output was discarded; nothing from it was seen or used.
- Private or unindexed packings cannot be excluded. GitHub code search is incomplete, papers behind paywalls were not searched, and the recent arXiv papers were checked by title or abstract, not read in full. The release archive of inSeas0n was not unpacked; its repository tree was read instead.
- Naimark complements were not tested: 18 lines in C^11 are outside the main grid and the claim's frame is not tight.

pass: true
