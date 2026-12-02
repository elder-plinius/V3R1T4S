status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 45 unit vectors in C^4 of `object/4x45_lfrg.txt` (sha256 fe54f32b...535a), read as the table's layout and normalised, have coherence 0.6320599453862041 (mpmath, 40 digits), which is 5.52e-6 below the Game of Sloanes table's Best Coherence 0.63206547 for (4, 45) (row unchanged on re-fetch 2026-12-01T20:36:16Z, not marked optimal), above its lower bound 0.58434871, and 4.78e-6 below the open pull request file `4x45_owhs.txt` listed in the claim.
gated_at_utc: 2026-12-02T21:09:31Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`
(`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`): each recomputed the coherence with its own checker,
re-read the live table (unchanged), and the NOVELTY reviewer compared the object with every published (4, 45)
file it found and with a local polish of the named starting file.

## Edits after the panel
- `README.md`: the confirmed_scope sentence above was added under `## What`, and one line under `## Compared to` now
  says that the same packing is also in gnikylime/GameofSloanes pull request #22 (draft), opened by the same
  contributor on 2026-12-01, as reviewers noted.
- `HOW_WE_FOUND_IT.md` step 4: the control sentence now also gives the starting file's own value, since the
  polish chain can end above it, as reviewers noted.
- After the maintainer's review: the `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28) were added to the
  comparison; files from open pull requests and other repositories are called public files and the table's value
  the published bar; `INDEX.csv` gives the value correctly rounded; `how-we-built-it/README.md` no longer cites a
  package folder that is not on main; in the panel files, references to `CLAIM.md` (not in the package) now name
  the bank's success criterion, which `CLAIM.md` quoted verbatim. Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
