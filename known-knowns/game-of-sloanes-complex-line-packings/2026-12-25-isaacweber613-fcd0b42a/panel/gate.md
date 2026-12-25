status: CONFIRMED_PARTIAL
target_id: game-of-sloanes-complex-line-packings
partial_win: p1
confirmed_scope: The 64 vectors in C^4 in object/4x64_v3z4.txt (sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9), normalised, have coherence 0.68473245234741..., which is 0.00242774... below the Best Coherence 0.68716020 listed for the sporadic, not-marked-optimal row (4, 64) of the Game of Sloanes README table as fetched 2026-12-23T15:13:22Z, and this is partial win p1 (first alternative), not an optimality result.
gated_at_utc: 2026-12-23T15:24:54Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Downgrade applied: the claim is the partial win p1, not the full criterion, because (4, 64) is a sporadic row outside
  the n <= 49 grid. This is the CRITERION reviewer's reading.
- Correction applied: CLAIM.md called the object a union of 16 free orbits of diag(1, i, -1, -i). Its last polishing
  step ran without the symmetry, so in the saved coordinates this holds only to about 5e-4. The package says so.
- The best other public file was re-scored by the run and by the NOVELTY reviewer: 0.6858451926653. The margin is
  0.0011127, against a required 1e-8. The table was read four times on 2026-12-23 with the same sha256.
- One object, one cell. No optimality claim. The statement that no published packing was used as a seed is the
  contributor's account and was not verifiable by the panel.
