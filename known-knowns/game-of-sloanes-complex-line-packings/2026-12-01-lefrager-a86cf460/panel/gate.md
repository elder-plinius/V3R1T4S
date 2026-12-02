status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 34 unit vectors in C^5 of `object/5x34_lfrg.txt` (sha256 a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1), normalised, have coherence 0.4969525386302549... at 40-digit mpmath precision, which is 2.60e-4 below the Game of Sloanes table's unmarked (5, 34) Best Coherence 0.49721217 (row unchanged on a re-fetch at 2026-12-01T20:36:56Z), above its lower bound 0.46732302, given with at least 18 significant digits in the table's file format, and 2.05e-5 below the open pull request #18 packing `5x34_owhs.txt` from which it was refined.
gated_at_utc: 2026-12-02T21:09:31Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`
(`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`): each recomputed the coherence with its own checker,
re-read the live table (unchanged), and the NOVELTY reviewer compared the object with every published (5, 34)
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
  the bank's success criterion, which `CLAIM.md` quoted verbatim; in `panel/novelty.md`, the phrase calling `5x34_owhs.txt` the best published file now
  calls it the best public file the reviewer compared, from an open pull request (the `lpcl` file, lower, was not
  yet known to that reviewer). Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
