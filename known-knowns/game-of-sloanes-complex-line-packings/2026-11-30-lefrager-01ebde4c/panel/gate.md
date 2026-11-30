status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: 44 unit vectors in C^4 (d=4, n=44) with coherence mu = 0.630282611276761939288610794590016924270898302621630076603504 (60 digits from the decimal strings of object/4x44_new.txt after normalising each vector), lower by 4.872324e-8 than the live GameofSloanes table Best Coherence 0.63028266 for (4, 44) (row not marked optimal, fetched 2026-11-30T22:18:38Z) and by 4.4679e-8 than the upstream file CurrentBestPackings/4x44_hlc.txt, above the lower bound 0.58309519, coordinates given to >= 18 significant digits in the table's layout, on a row claimed by no open pull request.
gated_at_utc: 2026-11-30T22:26:07Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only the package folder and their role, returned `pass: true`:
1. `panel/reproduce.md`: ran `verify-it-yourself/run_checks.sh` (PASS); wrote an independent mpmath evaluator with
   positive and negative controls (same mu to every printed digit); tamper tests rejected; rebuilt the object with
   `how-we-built-it/reproduce.sh`, byte-identical to `object/4x44_new.txt`. Cosmetic notes: two unused functions in
   `gos_polish.cpp`, and `reproduce.sh` leaves its temporary folder behind.
2. `panel/novelty.md`: re-fetched the live table (same sha256, row not marked optimal); read the file lists of all
   10 open GameofSloanes PRs (no 4x44; best delete-one from the proposed 4x45 files is 0.63206); read all
   game-of-sloanes PRs of this repository and its merged results (no (4, 44)); showed with rotation- and
   permutation-invariant contact-degree counts that the object is a different packing from 4x44_hlc.txt, a close
   neighbour of it, as the package states. Noted the thin margin (4.9e-8 against the 1e-8 rule).
3. `panel/criterion.md`: checked every clause of the success criterion with its own mpmath computation (layout
   confirmed, d-major reading gives 0.94), 18 to 21 significant digits per coordinate, checker audited, every number
   in the package text matches, no overclaiming, no private data. Minor notes on the checker (trailing zeros counted
   as significant digits, a zero vector would raise instead of printing FAIL, table value hard-coded) that do not
   affect this object.

## Edit after the panel
One line of `panel/criterion.md` (line 75) was reworded after the panel: it listed literal path prefixes as the
patterns it searched for, which the leak scanner flagged; the list is now in words. Nothing else in the panel files
was changed. The confirmed_scope sentence above was added to `README.md` under `## What`.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality. The table row
must be re-fetched once more when the pull request is opened.
