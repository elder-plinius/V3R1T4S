status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 18 vectors in C^7 stored in object/7x18_zthr.txt (sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5), after normalisation, have coherence 0.304086075497503... (mpmath, 40 digits), which is at least the listed lower bound 0.30403450 and lower by 0.0000842845 than the Best Coherence 0.30417036 listed for the row (7, 18), not marked provably optimal, in the Game of Sloanes README table as fetched on 2026-12-23T16:52:38Z.
gated_at_utc: 2026-12-23T17:03:46Z

# Honesty gate
- Three fresh reviewers each saw only a copy of claim/ and wrote `pass: true` (reproduce.md, novelty.md, criterion.md).
- Level: the full success criterion. (7, 18) is a main-grid row, not marked optimal, and the value is above the lower bound.
- The table was last fetched by this run at 2026-12-23T16:35:47Z, HTTP 200, unchanged since the search began.
- Best other public file: 0.3040927083726. The margin over it is small, 6.63e-6, but far above the required 1e-8. 485 kick-and-polish runs by the NOVELTY reviewer and 6,193 kicks by this run never went below that file. Deleting lines from a larger packing cannot give this value, because the Welch bound for 19 or more lines is at least 0.3086.
- The value is 5.2e-5 above the lower bound, so partial win p1 (matching the bound) does not apply and is not claimed.
- Reviewers' notes carried into the package: one worse public file was missing from CLAIM.md; the origin is the contributor's account. The NOVELTY reviewer disclosed that one command opened a project folder outside its list and that it discarded the output.
- One object, one cell. No optimality claim.
