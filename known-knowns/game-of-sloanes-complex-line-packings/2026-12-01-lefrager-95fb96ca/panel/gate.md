status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 45 normalised vectors in C^6 of `object/6x45_lfrg.txt` (sha256 95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca), computed with mpmath at 40-digit working precision from the file's decimal strings (float64 coordinates), have coherence 0.45034981837206, which is 9.74e-4 below the live Game of Sloanes (6, 45) value 0.45132430 (not marked optimal, lower bound 0.41931393) and 8.16e-7 below the coherence 0.45035063410290 of the published file 6x45_bmea.txt (sha256 b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990), which the package names as its seed; no optimality is claimed.
gated_at_utc: 2026-12-01T20:45:12Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`
(`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`): each recomputed the coherence with its own checker,
re-read the live table (unchanged), and the NOVELTY reviewer compared the object with every published (6, 45)
file it found and with a local polish of the named starting file.

## Edits after the panel
- `README.md`: the confirmed_scope sentence above was added under `## What`, and one line under `## Compared to` now
  says that the same packing is also in gnikylime/GameofSloanes pull request #22 (draft), opened by the same
  contributor on 2026-12-01, as reviewers noted.
- `HOW_WE_FOUND_IT.md` step 4: the control sentence now also gives the starting file's own value, since the
  polish chain can end above it, as reviewers noted. Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
