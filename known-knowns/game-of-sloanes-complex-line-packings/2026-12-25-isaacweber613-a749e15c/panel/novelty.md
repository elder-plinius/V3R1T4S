# Novelty review: 21 lines in C^7, coherence 0.3170170897
context: claude-code Agent subagent

Role: novelty skeptic. File names are relative to `claim/`. Checked 2026-12-23, 16:37 to 16:46 UTC.

## Verdict
The object is strictly below every (7, 21) value I found. It beats the live table by 2.7778e-4 and the best public file (open pull request #32) by 1.1699e-4. None of the trivial edits I tried on published files reached it. I found no duplicate. "New" means new against the sources listed here; see the gaps.

## Primary table (one plain curl, User-Agent naming V3R1T4S, no retries)
- https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md, HTTP 200, request started 2026-12-23T16:38:26Z
- sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d (the hash stated in CLAIM.md)
- row: `<tr><td>7</td><td>21</td><td>0.31729487</td><td>0.31622777</td><td>hlc</td>...<td></td></tr>`; notes column empty

`check_submission.py` on `object/7x21_zthr.txt`:

    sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa
    coherence 0.3170170896900088021970259754662211298653 at vectors 7 17 ; pairs within 1e-8: 201
    below the table value 0.31729487 by 0.0002777803
    below the best other public file 0.3171340768549 by 0.0001169872
    above the lower bound 0.31622777 by 0.00078932
    PASS

## Every public (7, 21) file found, recomputed by me
| coherence | file and place |
|---|---|
| 0.3170170896900 | the claimed object |
| 0.3171340768549 | 7x21_jde.txt, GameofSloanes PR #32 (open); same value in inSeas0n/complex-projective-frontier (.txt and .npy) |
| 0.3171348845132 | 7x21_0.317134884513.txt, RyanFDing/math-bounds-2026 |
| 0.3172004862420 | 7x21_kfr.txt, PR #24 (open); also in RyanFDing/math-bounds-2026 |
| 0.3172948732550 | 7x21_hlc.txt, table file |
| 0.3173374223467 | 7x21_gKmR.txt, history of PR #2 and several forks (not listed in CLAIM.md) |
| 0.3174373054450 | 7x21.txt, a search input inside the project's merged (7, 20) record, V3R1T4S PR #1148 (not listed in CLAIM.md) |

The two files missing from CLAIM.md are both worse than the table value, so they do not change the result.

## Same object as a published one? No
Frame spectrum, smallest overlap, and number of pairs within 1e-6 of the maximum:

    0.3170170897 object  [3.22096  3.157008 2.973717 2.943498 2.926988 2.923896 2.853932] min 0.295164  201
    0.3171340769 jde     [3.270829 3.236226 3.033239 3.002517 2.893746 2.827803 2.73564 ] min 0.317134  210
    0.3171348845 RyanFD  [3.266954 3.238211 3.032173 2.993821 2.903805 2.820811 2.744224] min 0.316523  203
    0.3172004862 kfr     [3.178232 3.13394  3.080001 3.026504 2.980785 2.859668 2.740869] min 0.299363  203
    0.3172948733 hlc     [3.215507 3.169908 3.060988 3.019205 2.97373  2.850348 2.710315] min 0.298752  202
    0.3173374223 gKmR    [3.214786 3.170654 3.060521 3.020391 2.973064 2.851425 2.70916 ] min 0.297920    2
    0.3174373054 #1148   [3.264028 3.141416 3.07698  3.017318 2.937484 2.854668 2.708106] min 0.290144  202

These are invariant under relabelling, phases, unitary maps and conjugation, so the object is not equivalent to any of them.

## Trivial edits of published files (my own code: log-sum-exp L-BFGS and a trust-region sequential LP)
Local polish, best of the two methods:

    jde 0.317134076855 -> 0.317134076854     RyanFD 0.317134884513 -> 0.317134077312
    kfr 0.317200486242 -> 0.317200486184     hlc    0.317294873255 -> 0.317294873255
    gKmR 0.317337422347 -> 0.317294873277    #1148  0.317437305445 -> 0.317437305442

24 random perturbations (sizes 0.003 to 0.15) plus L-BFGS polish of each: jde 0.3171629860, RyanFD 0.3171632960, kfr 0.3172367622, hlc 0.3173309900, #1148 0.3174821485. The L-BFGS stage alone stops about 3e-6 to 4.5e-5 above the sequential LP value; the gap to the claim is larger (1.17e-4).

Deletion to 21 lines, then polish, from the distinct public files with 22 to 28 lines (all single deletions; random samples of 60 subsets for 23 and 24 lines, 25 for 25 to 28 lines):

    from 22 lines: best 0.3178630612     from 23: 0.3178923705     from 24: 0.3177934894
    from 25 lines: best 0.3175228640     from 26: 0.3176875123     from 27: 0.3178513554
    from the 28-line equiangular tight frame: 0.3333333343
    ALL deletions best 0.3175228640 over 1025 polishes

Adding one random line to the public 20-line files and polishing (40 starts each): 0.3180403767 (PR #20 file), 0.3178194534 (table file).

## Seeding
A copy of `find/orbit_search.py`, run with the arguments in REPRODUCE.md, reads no packing file and printed:

    after restarts 0.3170172265, after 225 hops 0.3170172102, written to out.txt

Its output has the object's spectrum to about 2.5e-4 and the same 201 near-maximal pairs. So the object is reachable from random starts, and the "no published seed" account is credible. The best public value enters only as a stopping cutoff, as CLAIM.md says.

## Algebraic constructions
- 28-line equiangular tight frame in C^7 and its subsets: coherence 1/3, worse.
- A 21-line equiangular tight frame would have coherence 0.316227766017 (Welch bound). I found none published, and the table does not mark the row optimal.
- All cyclic harmonic frames, by exhaustion: n=21 best 0.377964473009 (38760 row sets), n=22 0.383422174307, n=23 0.417515600647.
- Orbits of the nonabelian group of order 21 (numerical, 60 starts each): 0.3535742441 and 0.3203811907.

## Sources opened
- https://github.com/gnikylime/GameofSloanes : bare clone with all 33 pull request heads, 66 distinct files for 7x21 to 7x39; pull request list (23 open, 1 closed, 9 merged); bodies and comments of #20, #24, #32, #33; no issues, no releases listed.
- 19 forks: every branch searched for 7x21 files; only the hlc, gKmR, jde and kfr blobs appear. No fork releases listed.
- https://github.com/TheBenMeadows/packing-records (no 7x21 file), https://github.com/loopstudioapp/science (7x26 only for d=7 near this cell), https://github.com/RyanFDing/math-bounds-2026, https://github.com/inSeas0n/complex-projective-frontier, https://github.com/tretoef-estrella/sloane-coherence-records (no 7x21 file)
- https://github.com/henrycohn/line-packings and https://hexagonmath.org/2611.01288 : real lines in R^3 and R^4 only
- elder-plinius/V3R1T4S: TROPHY_CASE.md (no entry for this target found), known-knowns/ for this target, 1487 pull request titles, and file lists (first 100 files each) of the 41 pull requests on this target. No claim for (7, 21); only the #1148 input file above.
- arXiv API, newest 25 hits for each of five queries. Abstracts read: 2504.21084 (genetic algorithm, up to d=6, n=36), 2609.29422 and https://arxiv.org/abs/2608.16116 (2d lines in C^d). None concerns this cell. Titles of the Grassmannian constellation hits (2510.15070, 2510.25751, 2601.21009, 2605.04545, 2606.26464) only.
- https://hexagonmath.org/api/v1/works : 14 keyword queries, no relevant hit beyond 2611.01288
- https://www.math.colostate.edu/~king/GameofSloanes.html : retired, points to GitHub; its table values were not readable
- Web and GitHub code searches for the values and for T=7, M=1 codebooks: nothing for 21 codewords

## Coverage gaps
- Full texts of the Grassmannian constellation papers and any author-hosted codebooks were not opened.
- arXiv queries were capped at 25 hits; the first query was noisy. Hexagon and GitHub searches are keyword searches and can miss files.
- Release assets were not unpacked; an asset listing for three collections printed nothing.
- Deletions from 23 or more lines were sampled, not exhausted, and the local polish is heuristic.
- Private or unposted results cannot be excluded.

## Defects (minor)
- CLAIM.md omits the two worse public files named above.

pass: true
