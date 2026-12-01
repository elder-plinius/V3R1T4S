status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 31 unit vectors in C^7 of `claim/object/7x31_lfrg.txt` (sha256 b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f), written to at least 17 significant digits in the Game of Sloanes file format, have coherence 0.3485089688514222..., computed exactly from the file's decimal strings after normalisation; this is 9.07e-4 below the live table's Best Coherence 0.34941560 for the (7, 31) row (not marked optimal; fetched 2026-12-01T20:36:44Z), above that row's lower bound 0.33806170, and 3.45e-7 below the starting packing `7x31_bmea.txt` (sha256 accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c).
gated_at_utc: 2026-12-01T20:45:11Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`
(`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`): each recomputed the coherence with its own checker,
re-read the live table (unchanged), and the NOVELTY reviewer compared the object with every published (7, 31)
file it found and with a local polish of the named starting file.

## Edits after the panel
- `README.md`: the confirmed_scope sentence above was added under `## What`, and one line under `## Compared to` now
  says that the same packing is also in gnikylime/GameofSloanes pull request #22 (draft), opened by the same
  contributor on 2026-12-01, as reviewers noted.
- `HOW_WE_FOUND_IT.md` step 4: the control sentence now also gives the starting file's own value, since the
  polish chain can end above it, as reviewers noted. Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
