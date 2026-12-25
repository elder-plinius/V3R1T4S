status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 17 vectors in C^7 stored in object/7x17_zthr.txt (sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82), read in the Game of Sloanes file layout and normalised, have coherence 0.29882170965050841... (mpmath, 40 digits), which is lower by 0.0000181803... than the Best Coherence 0.29883989 listed for the row (7,17), not marked provably optimal, in the live README table fetched 2026-12-23T17:24:34Z, and is above that row's listed lower bound 0.29880715.
gated_at_utc: 2026-12-23T17:39:50Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (7, 17) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T17:23:57Z, HTTP 200, unchanged since the search began.
- Round 1 of REPRODUCE confirmed the object and value but failed the claim: the rebuild command gave the stated sha256 only with single-threaded linear algebra, which REPRODUCE.md did not say, and one quoted public value was wrong in its last digit. The script now sets one thread itself and the text was corrected. A new, fresh REPRODUCE reviewer judged the corrected folder and passed it. NOVELTY and CRITERION had judged the folder before that fix; the object, CLAIM.md and all other files were the same.
- Best other public file: 0.2988283371375. The margin over it is small, 6.63e-6, but far above the required 1e-8. 880 kicks of that file by this run, and the NOVELTY reviewer's polishes, perturbations, deletions and additions, never went below it.
- The value is 1.46e-5 above the lower bound, so partial win p1 (matching the bound) does not apply and is not claimed.
- Reviewers' notes carried into the package: the origin is the contributor's account; literature was searched mostly by abstract.
- One object, one cell. No optimality claim.
