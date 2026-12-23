status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 21 vectors in C^7 of `object/7x21_zthr.txt` (sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa), after normalisation, have coherence 0.31701708969000880..., which is more than 0.000277 below the Best Coherence 0.31729487 listed for (d,n) = (7,21) in the Game of Sloanes README table fetched 2026-12-23T16:37:59Z, a row with an empty Notes column, and is above its listed lower bound 0.31622777; no optimality is shown.
gated_at_utc: 2026-12-23T17:03:42Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (7, 21) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T16:35:47Z, HTTP 200, unchanged since the search began.
- Round 1 of REPRODUCE confirmed the object and value but failed the claim: REPRODUCE.md quoted rebuild values that only a repeat run with cached compiled code gives. The caching was turned off and the text corrected. A new, fresh REPRODUCE reviewer judged the corrected folder and passed it. NOVELTY and CRITERION had judged the folder before that fix; the object, CLAIM.md and all other files were the same.
- Best other public file: 0.3171340768549. The NOVELTY reviewer's polishes got no lower; deletions from larger public packings gave 0.31752 at best and additions to 20-line files 0.31782. The margin is 1.17e-4, against a required 1e-8.
- Reviewers' notes carried into the package: two worse public files were missing from CLAIM.md; the origin is the contributor's account; deletions of two or more lines were sampled, not exhausted.
- One object, one cell. No optimality claim.
