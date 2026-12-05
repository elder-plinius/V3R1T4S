status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 38 normalised vectors in C^5 of `object/5x38_lfrg.txt` have coherence 0.49997807674829790 (mpmath at 40 digits, agreeing with an exact rational computation from the file's decimal strings), which is 1.08e-5 below the live Game of Sloanes (5, 38) entry 0.49998890 (re-fetched 2026-12-01T20:36:38Z, not marked optimal, lower bound 0.48199920 respected) and 2.92e-6 below the best published file the package lists for that cell (`5x38_bmea.txt`, 0.4999809988), with every coordinate given to at least 18 significant digits; optimality is not claimed.
gated_at_utc: 2026-12-01T20:59:40Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`
(`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`): each recomputed the coherence with its own checker,
re-read the live table (unchanged), and the NOVELTY reviewer compared the object with every published (5, 38)
file it found and with a local polish of the named starting file.

## Edits after the panel
- `README.md`: the confirmed_scope sentence above was added under `## What`, and one line under `## Compared to` now
  says that the same packing is also in gnikylime/GameofSloanes pull request #22 (draft), opened by the same
  contributor on 2026-12-01, as reviewers noted.
- `HOW_WE_FOUND_IT.md` step 4: the control sentence now also gives the starting file's own value, since the
  polish chain can end above it, as reviewers noted.
- `README.md` and `the-record-we-beat/`: the `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28), found by
  a NOVELTY reviewer, were added to the comparison (and, for (5, 38), `5x38_lpcl.txt` is now
  the best published file and the checker's `--best` value).
- `how-we-built-it/README.md` no longer cites the (4, 44) package folder, which is not on main (maintainer's remark on
  sibling pull requests). Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
