status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 16 vectors in C^7 stored in `object/7x16_zthr.txt` (sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc), read in the table's layout and normalised, have coherence 0.292772491790952..., which is lower by about 9.568e-6 than the Best Coherence 0.29278206 listed for row (7, 16), not marked provably optimal, in the live Game of Sloanes README fetched 2026-12-23T17:49:17Z, and is above that row's listed lower bound 0.29277002.
gated_at_utc: 2026-12-23T17:59:12Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (7, 16) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T17:48:38Z, HTTP 200, unchanged since the search began.
- Best other public file: 0.2927726127172. The margin over it is small, 1.21e-7, but 12 times the required 1e-8. 736 kicks of that file by this run never went below it, and none of the NOVELTY reviewer's 1,165 perturb, delete, extend or random-start polishes reached the object. The two packings are not equivalent.
- The value is 2.47e-6 above the lower bound, so partial win p1 (matching the bound) does not apply and is not claimed.
- Reviewers' notes carried into the package: in the CRITERION reviewer's Python setup the rebuild gave the same packing in another basis, so a different sha256, which REPRODUCE.md allows for other library versions; CLAIM.md called two public values the same that differ by about 3e-11; the origin is the contributor's account.
- One object, one cell. No optimality claim.
