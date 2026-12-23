status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 22 vectors in C^7 stored in `object/7x22_zthr.txt` (sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b), read in the Game of Sloanes file layout and normalised, have coherence 0.3210487025303190... (mpmath, 40 digits), which is lower by 0.000679357... than the Best Coherence 0.32172806 listed for the row (7, 22), not marked provably optimal, in the README table fetched 2026-12-23T16:37:40Z; optimality is not shown.
gated_at_utc: 2026-12-23T17:03:40Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (7, 22) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T16:35:47Z, HTTP 200, unchanged since the search began.
- Round 1 of REPRODUCE confirmed the object and value but failed the claim: REPRODUCE.md quoted rebuild values that only a repeat run with cached compiled code gives. The caching was turned off and the text corrected. A new, fresh REPRODUCE reviewer judged the corrected folder and passed it. NOVELTY and CRITERION had judged the folder before that fix; the object, CLAIM.md and all other files were the same.
- Best other public file: 0.3212470867304. The NOVELTY reviewer's deletions, additions, replacements, kicks and polishes of public files got no lower, so the margin over a trivial edit is 1.98e-4, against a required 1e-8.
- Reviewers' notes carried into the package: the rebuild ends 1.5e-9 above the object; a few worse public versions were missing from CLAIM.md; the origin is the contributor's account.
- One object, one cell. No optimality claim.
