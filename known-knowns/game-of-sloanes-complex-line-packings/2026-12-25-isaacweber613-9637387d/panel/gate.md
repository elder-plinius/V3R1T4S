status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 48 vectors in C^5 in `object/5x48_zthr.txt` (sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc), read in the repository's file format and normalised, have coherence 0.53375737029660710053... at 40-digit mpmath precision, which is lower by 0.00721402970339... than the Best Coherence 0.54097140 listed for the row (5, 48), not marked provably optimal and with lower bound 0.50578054, in the live Game of Sloanes README table as fetched on 2026-12-23 at 16:17:56 UTC (sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d).
gated_at_utc: 2026-12-23T16:50:42Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (5, 48) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T16:35:47Z, HTTP 200, unchanged since the search began.
- Best other public file: 0.5347052349736. The NOVELTY reviewer's edits, polishes, deletions and additions of public files got no lower than 0.534706, so the margin over a trivial edit is about 9.5e-4, against a required 1e-8.
- Reviewers' notes carried into the package: the order-3 symmetry holds in the saved coordinates only to about 5e-4; the public file 5x48_jde was missing from CLAIM.md; the origin is the contributor's account; the search uses a published value as a cutoff.
- The NOVELTY reviewer disclosed that one listing showed it names and sizes of other run folders, not their contents.
- One object, one cell. No optimality claim.
