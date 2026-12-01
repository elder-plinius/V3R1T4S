status: CONFIRMED_SOLUTION
target_id: game-of-sloanes-complex-line-packings
confirmed_scope: The 42 unit vectors in C^4 of `object/4x42_lfrg.txt`, normalised from their decimal strings, have coherence 0.62409563966086835... (exact rational evaluation), which is 6.48e-5 below the Best Coherence 0.62416041 of the live Game of Sloanes table row (4, 42) (re-read 2026-12-01, not marked optimal, lower bound 0.58038100) and 4.16e-5 below the open pull request #18 file `4x42_owhs.txt` it was refined from, with no claim of optimality.
gated_at_utc: 2026-12-01T20:21:31Z

# Honesty gate

## Panel summary
Three reviewers, each started fresh with only a neutral copy of the claim and their role, returned `pass: true`:
1. `panel/reproduce.md`: wrote its own checker (exact rationals, then mpmath at 40 digits) before reading the
   package code; same mu to every printed digit, 231 pairs within 1e-8, layout confirmed (the other reading gives
   0.958), comparison files re-fetched with matching sha256, `run_checks.sh` PASS and tamper test rejected.
2. `panel/novelty.md`: re-fetched the live table (same sha256, row not marked optimal); read the file lists of all
   pull requests of gnikylime/GameofSloanes, its forks and releases, and this repository's pull requests,
   TROPHY_CASE.md and known-knowns/; deletion from every published (4, 43) file gives at least 0.626890; a local
   SLSQP polish of the seed `4x42_owhs.txt` stays at 0.6241372717. It notes that pull request #22 of
   gnikylime/GameofSloanes, opened by the same contributor during the panel, carries a byte-identical copy of this
   object: the contributor's own submission, not prior art.
3. `panel/criterion.md`: checked every clause of the success criterion with its own computation; margins 6.48e-5
   to the table and 4.16e-5 to the best published file; not subsumed by any public object.

## Control added by the coordinator
A polish-only control from the seed, with no random step: `gos_polish` (mode fine) then SLSQP (band 0.02), then six
rounds of [`gos_polish` fine, SLSQP 0.01, SLSQP 0.003], using the programs in `how-we-built-it/`. Every round stays
at 0.62413727 (best 0.6241372717195668), so the 4.2e-5 gain is not reachable by polishing the seed alone.

## Edit after the panel
One sentence of `README.md` (section "Compared to") now names the repository whose pull requests were counted
(elder-plinius/V3R1T4S), as the CRITERION reviewer of a sibling package asked, and the confirmed_scope sentence above was added under
`## What`. Nothing else changed.

## Gate decision
The claim passes the reproduction, novelty and criterion checks. The package claims no optimality.
