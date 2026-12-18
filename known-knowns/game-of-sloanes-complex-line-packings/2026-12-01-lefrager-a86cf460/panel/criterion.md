# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (5, 34)

context: claude-code Agent subagent

## Verdict

The object `object/5x34_lfrg.txt` meets the **full** success criterion, read literally, clause by clause. No partial
win is invoked.

## Clause by clause

| clause of the criterion (verbatim in the target's success criterion in the V3R1T4S bank (`game-of-sloanes-complex-line-packings`)) | finding |
|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 5, n = 34; the file holds exactly 340 = 2*5*34 numbers; each vector is normalised before computing (max deviation of the raw norms from 1 is 2.6e-16). |
| a (d,n) row of the live leaderboard | Row (5, 34) exists: README line 261 of gnikylime/GameofSloanes, Best Coherence `0.49721217`, lower bound `0.46732302`, creator jrr. |
| re-fetched live immediately before claiming | Package snapshot fetched 2026-12-01T20:08:52Z (HTTP 200, sha256 `699dbe71...0502d`). I re-fetched the same raw README once with an honest client at 2026-12-01T20:36:56Z: HTTP 200, **identical** sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, row unchanged. The coordinator should still re-fetch once more right before any outward claim. |
| mu computed in mpmath at 40 digits after normalising | My own program (mpmath, `mp.dps = 40`, written independently of the package checker) gives mu = `0.496952538630254973637829401383`, equal on all 30 printed digits to the package's `decimal` 80-digit checker. An exact rational check of mu^2 (no rounding at all) confirms every inequality below. |
| STRICTLY LOWER than the listed Best Coherence by at least 1e-8 | 0.49721217 - mu = 2.596e-4, far above 1e-8 (exact-rational confirmed). |
| row not marked provably optimal | The table's legend uses ○ for provably optimal and △ for conjectured optimal; the notes cell of row (5, 34) is empty. |
| mu at least the listed lower bound | mu - 0.46732302 = 0.0296 > 0 (exact-rational confirmed). |
| vectors given to >= 16 significant digits, file format | Minimum 18 significant digits per coordinate as written; layout is real parts vector by vector, then imaginary parts (the table's layout; the package checker reads it the way the table's own converter does). |

The packaged check (`sh verify-it-yourself/run_checks.sh`) also ran here: last line `PASS`, tamper copy rejected;
`SHA256SUMS` verifies for every file.

## Hidden quantifiers, stretched definitions, null models

- **Null model: is "beats the table" alone a distinctive event?** No. The open pull request #18 file
  `5x34_owhs.txt` (owhs) already beats the table row. I fetched it once at the pinned commit (HTTP 200, sha256
  `2442069e5850fc571844744530d6f459d2a69bf8a26fddbf87e50fbd234ccd91`, matching the package) and recomputed it with
  the same mpmath-40 program: mu = `0.496973049157273620977...`. The claimed object is lower than that file by
  2.051e-5 (exact-rational confirmed at the 1e-8 margin), so the win is **not subsumed** by that published packing.
  (That file is written with only 14 significant digits, so on its own it would not satisfy the >= 16 digits clause;
  this does not affect the claimed object.)
- **Null model: is the gain just a re-polish of the starting file?** The package's control (contributor text,
  `HOW_WE_FOUND_IT.md`) says re-polishing `5x34_owhs.txt` without random steps reaches 0.4969730090, i.e. about
  4e-11 lower; the claimed 2.05e-5 gain is about five orders of magnitude larger. I did not rerun that control.
- **Provenance / genuineness.** The object is a close refinement of the owhs packing (in the same vector order,
  every vector j of the object has |<a_j, b_j>| >= 0.9954 with vector j of `5x34_owhs.txt`), i.e. the same basin,
  locally improved. The package states this openly and credits owhs. The criterion does not exclude derived
  packings; the win is genuine on the criterion's own terms but is an incremental improvement of an open
  submission, not a new configuration.
- **Stretched wording in the claim sentence.** "below every published packing for that cell" is wider than the
  criterion and wider than what I checked: I verified only the table row and the owhs file (the package's receipts
  list two more files, both above the table value). That phrase is a NOVELTY question and is left out of the scope
  below.
- Ties: 249 pairs lie within 1e-8 of mu in my computation, matching the package; mu is a genuine max, not an
  artefact of one stray pair.

## confirmed_scope

confirmed_scope: The 34 unit vectors in C^5 of `object/5x34_lfrg.txt` (sha256 a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1), normalised, have coherence 0.4969525386302549... at 40-digit mpmath precision, which is 2.60e-4 below the Game of Sloanes table's unmarked (5, 34) Best Coherence 0.49721217 (row unchanged on a re-fetch at 2026-12-01T20:36:56Z), above its lower bound 0.46732302, given with at least 18 significant digits in the table's file format, and 2.05e-5 below the open pull request #18 packing `5x34_owhs.txt` from which it was refined.

pass: true
