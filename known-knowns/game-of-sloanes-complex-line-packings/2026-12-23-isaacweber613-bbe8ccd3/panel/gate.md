status: CONFIRMED_PARTIAL
target_id: game-of-sloanes-complex-line-packings
partial_win: p1
confirmed_scope: The 80 vectors in C^16 given by object/16x80_zsix.txt (sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf) have, after normalisation, coherence 0.23423467743336696774 (mpmath, 40 digits), which is lower by 0.00039428 than the Best Coherence 0.23462896 listed for the sporadic, not-marked-optimal row (16, 80) in the Game of Sloanes README as fetched on 2026-12-23T15:46:18Z, and this is partial win p1 (first branch) only: not the full criterion, not an optimality claim, and not a claim about packings published elsewhere.
gated_at_utc: 2026-12-23T15:57:37Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: partial win p1 only. The full criterion needs d <= 7.
- The table was fetched again at 2026-12-23T15:57:37Z, HTTP 200, unchanged. The newest upstream pull request is still #33.
- Best other public file: 0.2346256774859. The NOVELTY reviewer polished it to 0.2346000673, so the margin over a trivial
  edit is 3.65e-4, against a required 1e-8.
- Reviewers' notes carried into the package: scipy is needed for polish.py, the rebuild command stops at 0.2342348771, and
  one public file has an identical copy in TheBenMeadows/packing-records.
- One object, one cell. No optimality claim.
