# Novelty report: 17 lines in C^7 at coherence 0.29882170965

context: claude-code Agent subagent

Verdict: I found no public packing, construction or trivial derivation that reaches the claimed value. The claimed object strictly beats everything I found. The closest public file is 6.6e-6 higher.

## 1. Primary table, fetched once by me
- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md
- plain curl, User-Agent "V3R1T4S novelty check", started 2026-12-23T17:24:30Z, HTTP 200, no retry
- sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d, identical to live_table_README.md
- line 329: `<tr><td>7</td><td>17</td><td>0.29883989</td><td>0.29880715</td><td>jrr</td><td><a href="CurrentBestPackings/7x17_jrr.txt">File</a></td><td></td></tr>`
- Notes column empty, so the row is not marked optimal. The table asks for a better value in at least the eighth decimal place.

## 2. The object
Output of check_submission.py on object/7x17_zthr.txt:
```
coherence 0.2988217096505084102453304639359492461702 at vectors 15 17 ; pairs within 1e-8: 136
below the table value 0.29883989 by 0.0000181803
below the best other public file 0.2988283371371 by 0.0000066275
above the lower bound 0.29880715 by 0.00001456
PASS
```
My own numpy code gives 0.2988217096505085.

## 3. Every public file for this cell, recomputed by me
Bare clone of gnikylime/GameofSloanes plus all 33 pull request heads (#1 to #33, open and closed; #33 opened 2026-12-23, #20 last pushed 2026-12-23), plus all branches of the forks kelvinfkr, JosiahPark, ayanava314, bastmas6 and gskopp (the last one checked by file name only). Branch heads of the other forks are the pull request heads or commits of main. I read all 548 distinct blobs of 2.5 to 8 kB in the full history whatever their name (Matlab and Mathematica folders left out; 546 numeric, the other two are .DS_Store files). Those holding 238 numbers:
```
CurrentBestPackings/7x17_jrr.txt    0.2988398876722054
SubmittedPackings/7x17_jrr.txt      0.2988398876722049
SubmittedPackings/7x17_kfr.txt      0.2988283371374966   (pull request #24)
CurrentBestPackings/7x17_bmem.txt   0.2988576642507728
SubmittedPackings/7x17_bmem.txt     0.2988576642507727
CurrentBestPackings/7x17_hlc.txt    0.2988598731179620
```
Third-party collections (full history cloned or listed):
- inSeas0n/complex-projective-frontier: 7x17_jde.txt and its 7x17.npy, both 0.2988347557035332
- loopstudioapp/science: no (7,17) file (has 7x18, 7x26, 7x31)
- TheBenMeadows/packing-records: no (7,17) file (has 7x18, 7x19, 7x20 and more); its table copy shows 0.29883989
- RyanFDing/math-bounds-2026: no own (7,17) file; its state-of-the-art list names pull request #24, 0.2988283371374966

These match the list in CLAIM.md; it omits nothing I found.

## 4. V3R1T4S
- TROPHY_CASE.md (100 lines): no Game of Sloanes or coherence entry for this cell.
- known-knowns/game-of-sloanes-complex-line-packings/: no mention of (7,17) or 7x17. C^7 objects there have n = 19, 20, 23, 25, 26, 30, 32. Local copy at commit f74d96a, 2026-12-18.
- elder-plinius/V3R1T4S pull requests, live with gh: 41 titled for this target, none for (7,17). Open ones hold 4x25, 5x34, 5x38, 5x47 (and others listed in #856), 7x31, 7x24, 7x29, 6x44, 6x45, 5x36. Searching the repository for "7x17" gives 0 results.

## 5. Literature and constructions
Opened: https://arxiv.org/pdf/1504.00253 , https://arxiv.org/pdf/2504.21084 , https://arxiv.org/pdf/1907.07848 , https://arxiv.org/pdf/2610.05302 , https://arxiv.org/pdf/2608.16116 (text searched, not read in full), and eight arXiv API listings since December 2024 (complex projective packing, Game of Sloanes, Grassmannian frames, equiangular tight frames, Grassmannian constellations and codebooks, mutual coherence of frames, complex lines packing, line packings and projective codes).
- Equiangular tight frame: Welch bound for (7,17) is sqrt(10/112) = 0.2988071523, equal to the listed lower bound. The table of known frames in 1504.00253 (2016) has, for dimension 7 with N > 14, only N = 15, 28, 49, and for dimension 10 only N = 25 below 50, so neither (7,17) nor its complement (10,17) is known there. A 7-element difference set in a group of order 17 cannot exist because 7*6/16 is not an integer. The live table would also mark the row optimal.
- Deletion: any 18 lines in C^7 have coherence at least 0.3040344961 (Welch), any 19 at least 0.3086066999. That does not stop a deleted subset from being lower, so I tested it (section 6).
- 2504.21084 (genetic algorithm, 2025) compares with the table graphically and says it did not beat the best known packings.
- 2608.16116 treats 2d lines, that is 14 in C^7. 2605.28738 (seen only as a search abstract) concerns d^2-d+1 < n < d^2, not 17.
- Noncoherent communication papers of 2025 and 2026 found by title and search give no T=7, M=1, 17-word codebook that I saw.

## 6. Is it a trivial edit of a published object?
My own optimiser (smoothed maximum, L-BFGS, no code from the claim). It stops about 1e-7 above the exact local minimum; the gap to beat is 6.6e-6.

Invariants after polishing, against the claim (max difference of the sorted lists):
```
file    raw              polished        sorted |triple phases|  frame spectrum  sorted overlaps
claim   0.2988217096505  0.298821856878
kfr     0.2988283371375  0.298828450714  0.099                   1.10e-02        6.74e-06
jde     0.2988347557035  0.298834958220  0.077                   9.70e-03        1.32e-05
jrr     0.2988398876722  0.298840057302  0.089                   1.94e-02        1.83e-05
bmem    0.2988576642508  0.298857596482  0.079                   2.54e-02        3.59e-05
hlc     0.2988598731180  0.298860056499  0.102                   2.89e-02        3.83e-05
claim spectrum 2.40037  2.410541 2.422837 2.42811  2.433997 2.445795 2.45835
kfr spectrum   2.38936  2.41203  2.41981  2.428    2.44276  2.4486   2.45944
```
The claim is a different configuration from all five.

Perturb and polish, delete and polish, add and polish. "source" lines name the file and its origin (git blob prefix; pr = packing-records, sci = loopstudioapp/science, cpf = complex-projective-frontier). The first column of each line is my run label.
```
claim 0.2988217096505085
perturbation: z + eps*g/sqrt(14), g complex normal, so eps is the relative size per vector
kfr eps 0.001: runs 81 lowest 0.298828348495 minus claim +6.639e-06 | <= claim+1e-6: 0 | lowest three [0.298828451, 0.298828451, 0.298828451] | d(spec) to claim 1.1e-02 d(triples) 0.099 | 11s
kfr eps 0.01: runs 66 lowest 0.298828348509 minus claim +6.639e-06 | <= claim+1e-6: 0 | lowest three [0.298828451, 0.298828451, 0.298828451] | d(spec) to claim 1.1e-02 d(triples) 0.099 | 25s
kfr eps 0.03: runs 73 lowest 0.298828348522 minus claim +6.639e-06 | <= claim+1e-6: 0 | lowest three [0.298828451, 0.298828451, 0.298828451] | d(spec) to claim 1.1e-02 d(triples) 0.099 | 36s
kfr eps 0.1: runs 72 lowest 0.298828348520 minus claim +6.639e-06 | <= claim+1e-6: 0 | lowest three [0.298828451, 0.298828451, 0.298828451] | d(spec) to claim 1.1e-02 d(triples) 0.099 | 47s
kfr eps 0.3: runs 63 lowest 0.298828348510 minus claim +6.639e-06 | <= claim+1e-6: 0 | lowest three [0.298828451, 0.298828451, 0.298828451] | d(spec) to claim 1.1e-02 d(triples) 0.099 | 59s
jde eps 0.001: runs 19 lowest 0.298834773450 minus claim +1.306e-05 | <= claim+1e-6: 0 | lowest three [0.298834958, 0.298834958, 0.29883496] | d(spec) to claim 9.8e-03 d(triples) 0.079 | 65s
jde eps 0.01: runs 15 lowest 0.298834774772 minus claim +1.307e-05 | <= claim+1e-6: 0 | lowest three [0.298834949, 0.298834951, 0.298834958] | d(spec) to claim 9.9e-03 d(triples) 0.079 | 70s
jde eps 0.03: runs 18 lowest 0.298834773469 minus claim +1.306e-05 | <= claim+1e-6: 0 | lowest three [0.298834952, 0.298834959, 0.298834959] | d(spec) to claim 9.8e-03 d(triples) 0.079 | 76s
jde eps 0.1: runs 18 lowest 0.298834773020 minus claim +1.306e-05 | <= claim+1e-6: 0 | lowest three [0.298834952, 0.298834959, 0.29883496] | d(spec) to claim 9.8e-03 d(triples) 0.078 | 82s
jde eps 0.3: runs 25 lowest 0.298834772654 minus claim +1.306e-05 | <= claim+1e-6: 0 | lowest three [0.298834957, 0.298834958, 0.29883496] | d(spec) to claim 9.8e-03 d(triples) 0.077 | 88s
jrr eps 0.001: runs 18 lowest 0.298839904624 minus claim +1.819e-05 | <= claim+1e-6: 0 | lowest three [0.298840055, 0.298840057, 0.298840057] | d(spec) to claim 1.9e-02 d(triples) 0.089 | 94s
jrr eps 0.01: runs 23 lowest 0.298839904613 minus claim +1.819e-05 | <= claim+1e-6: 0 | lowest three [0.298840057, 0.298840057, 0.298840057] | d(spec) to claim 1.9e-02 d(triples) 0.089 | 100s
jrr eps 0.03: runs 27 lowest 0.298839904642 minus claim +1.819e-05 | <= claim+1e-6: 0 | lowest three [0.298840057, 0.298840057, 0.298840057] | d(spec) to claim 1.9e-02 d(triples) 0.089 | 105s
jrr eps 0.1: runs 22 lowest 0.298839904618 minus claim +1.819e-05 | <= claim+1e-6: 0 | lowest three [0.298840056, 0.298840057, 0.298840057] | d(spec) to claim 1.9e-02 d(triples) 0.089 | 111s
jrr eps 0.3: runs 22 lowest 0.298839904620 minus claim +1.819e-05 | <= claim+1e-6: 0 | lowest three [0.298840057, 0.298840057, 0.298840057] | d(spec) to claim 1.9e-02 d(triples) 0.089 | 117s
bmem eps 0.001: runs 24 lowest 0.298857353621 minus claim +3.564e-05 | <= claim+1e-6: 0 | lowest three [0.298857592, 0.298857592, 0.298857592] | d(spec) to claim 2.5e-02 d(triples) 0.079 | 123s
bmem eps 0.01: runs 18 lowest 0.298857353666 minus claim +3.564e-05 | <= claim+1e-6: 0 | lowest three [0.298857591, 0.298857591, 0.298857592] | d(spec) to claim 2.5e-02 d(triples) 0.079 | 129s
bmem eps 0.03: runs 20 lowest 0.298857353633 minus claim +3.564e-05 | <= claim+1e-6: 0 | lowest three [0.298857585, 0.298857592, 0.298857593] | d(spec) to claim 2.5e-02 d(triples) 0.079 | 135s
bmem eps 0.1: runs 18 lowest 0.298857353618 minus claim +3.564e-05 | <= claim+1e-6: 0 | lowest three [0.298857593, 0.298857593, 0.298857593] | d(spec) to claim 2.5e-02 d(triples) 0.079 | 141s
bmem eps 0.3: runs 21 lowest 0.298857353634 minus claim +3.564e-05 | <= claim+1e-6: 0 | lowest three [0.298857592, 0.298857592, 0.298857593] | d(spec) to claim 2.5e-02 d(triples) 0.079 | 146s
hlc eps 0.001: runs 36 lowest 0.298859891459 minus claim +3.818e-05 | <= claim+1e-6: 0 | lowest three [0.298860056, 0.298860056, 0.298860056] | d(spec) to claim 2.9e-02 d(triples) 0.102 | 152s
hlc eps 0.01: runs 31 lowest 0.298859891463 minus claim +3.818e-05 | <= claim+1e-6: 0 | lowest three [0.298860056, 0.298860056, 0.298860056] | d(spec) to claim 2.9e-02 d(triples) 0.102 | 158s
hlc eps 0.03: runs 32 lowest 0.298859891463 minus claim +3.818e-05 | <= claim+1e-6: 0 | lowest three [0.298860056, 0.298860056, 0.298860056] | d(spec) to claim 2.9e-02 d(triples) 0.102 | 163s
hlc eps 0.1: runs 35 lowest 0.298859891468 minus claim +3.818e-05 | <= claim+1e-6: 0 | lowest three [0.298860056, 0.298860056, 0.298860056] | d(spec) to claim 2.9e-02 d(triples) 0.102 | 169s
hlc eps 0.3: runs 27 lowest 0.298859891460 minus claim +3.818e-05 | <= claim+1e-6: 0 | lowest three [0.298860056, 0.298860056, 0.298860056] | d(spec) to claim 2.9e-02 d(triples) 0.102 | 175s
  source 4ccdc564_7x18_yhua.txt raw 7x18 0.3041191702 best raw deletion 0.3041190210 best polished deletion 0.2988418626
  source 62a6c0b3_7x18_kfr.txt raw 7x18 0.3040927084 best raw deletion 0.3040927084 best polished deletion 0.2988870640
  source 8a27b00e_7x18_kfr.txt raw 7x18 0.3041088348 best raw deletion 0.3041088348 best polished deletion 0.2988922755
  source b8fdb257_7x18_hlc.txt raw 7x18 0.3041703586 best raw deletion 0.3041703586 best polished deletion 0.2989151491
  source c04c04d5_7x18_kfkr.txt raw 7x18 0.3041261367 best raw deletion 0.3041261002 best polished deletion 0.2988780507
  source cpf_7x18_jde.txt raw 7x18 0.3041351242 best raw deletion 0.3041351242 best polished deletion 0.2988783490
  source e18c6503_7x18_bmea.txt raw 7x18 0.3041427398 best raw deletion 0.3041427398 best polished deletion 0.2988533381
  source e2d5c82c_7x18_kfr.txt raw 7x18 0.3040997040 best raw deletion 0.3040997040 best polished deletion 0.2988664047
  source pr_7x18.txt raw 7x18 0.3041427398 best raw deletion 0.3041427398 best polished deletion 0.2988533381
  source sci_7x18_lpcl.txt raw 7x18 0.3041178743 best raw deletion 0.3041178743 best polished deletion 0.2988418625
delete one from public 7x18, polished: runs 180 lowest 0.298841755433 minus claim +2.005e-05 | <= claim+1e-6: 0 | lowest three [0.298841863, 0.298841863, 0.298853338] | d(spec) to claim 2.3e-02 d(triples) 0.104 | 224s
delete two from public 7x19, polished: runs 47 lowest 0.298861879833 minus claim +4.017e-05 | <= claim+1e-6: 0 | lowest three [0.298862128, 0.298877551, 0.298885701] | d(spec) to claim 3.5e-02 d(triples) 0.076 | 239s
public 7x16 raw [0.2927820573, 0.2927820573, 0.2927809151, 0.2927726127, 0.2927931252, 0.2927809151]
add one random vector to public 7x16, polished: runs 110 lowest 0.298848160472 minus claim +2.645e-05 | <= claim+1e-6: 0 | lowest three [0.29884898, 0.298874113, 0.29887439] | d(spec) to claim 2.3e-02 d(triples) 0.081 | 268s
random starts (control): runs 141 lowest 0.298837056624 minus claim +1.535e-05 | <= claim+1e-6: 0 | lowest three [0.29883752, 0.298877141, 0.298881267] | d(spec) to claim 1.5e-02 d(triples) 0.080 | 303s
done
```
Larger perturbations (in effect a new search) of the two best files, and of the claim as a control:
```
rebuilt vs object: overlaps, triples, spectrum max diff [5.551115123125783e-17, 5.329070518200751e-15, 1.7763568394002505e-15]
kfr eps 0.5: runs 42 lowest 0.2988284507 median 0.2989849621 distinct values at 1e-6 39 below claim+1e-6: 0
kfr eps 0.8: runs 35 lowest 0.2989054240 median 0.2990705065 distinct values at 1e-6 33 below claim+1e-6: 0
jde eps 0.5: runs 41 lowest 0.2988349549 median 0.2989870557 distinct values at 1e-6 35 below claim+1e-6: 0
jde eps 0.8: runs 46 lowest 0.2988749253 median 0.2989919658 distinct values at 1e-6 40 below claim+1e-6: 0
claim eps 0.5: runs 43 lowest 0.2988218568 median 0.2990071997 distinct values at 1e-6 39 below claim+1e-6: 3
claim eps 0.8: runs 47 lowest 0.2988468835 median 0.2990288675 distinct values at 1e-6 45 below claim+1e-6: 0
claim small-perturbation lowest 0.298821856746
```
No run started from a public file came within 1e-6 of the claim. The lowest was 0.298828348, the pull request #24 packing itself. My 141 random starts reached 0.298837 at best, so the value is not routine.

## 7. Origin statement
CLAIM.md says no published seed was used. Running the rebuild command (random start 5850 of seed 3) gave me:
```
start 5850: coherence 0.2988217096505, exact local minimum: True, 136 pairs at the maximum, smallest curvature 9.3e-04
```
The code reads no packing. This supports a random-start origin. Seed disclosure is not needed, and the object beats what edits of published files gave me.

## 8. Defects (minor, not about novelty)
- REPRODUCE.md says the rebuilt file has the same sha256 on every run. With default thread settings I got cddc39421c644b53ca2c5ba7f15bb8fee17d0e4bbf519393473a39cd34184663. With OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1 I got the claimed 34fbf1cb... hash. The two agree to 6e-15 in overlaps, triple phases and spectrum. The instructions should name the single-thread setting.

## 9. Coverage gaps
- arXiv, web and GitHub code search cover titles, abstracts and indexed text only. A value given only inside a paper, a supplement, a private repository or an unindexed site would be missed.
- The equiangular frame table opened is from 2016. For later work I relied on arXiv listings and on the live table.
- Matlab files in the main repository were not decoded; their names are all 2xN. Release archives of third-party collections were listed, not unpacked. The Zenodo deposits and the IEEE papers were not opened.
- The perturbation tests are finite samples from one optimiser. They are evidence, not a proof.
- Pull request #24 and others are active this month, so the public files should be checked again just before submission.

pass: true
