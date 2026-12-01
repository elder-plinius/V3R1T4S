# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (4, 45)

context: claude-code Agent subagent

## What I read

Only the copy of `claim/`. `sha256sum -c SHA256SUMS`: all 13 files OK. The object `object/4x45_lfrg.txt` has
sha256 `fe54f32bb63254691c4f53266e923d3b88607cdddba38d8aff45ac9b1268535a`.

## What I ran

1. `sh verify-it-yourself/run_checks.sh`: last lines `PASS`, `tampered copy rejected`, `PASS`.
2. My own checker, written from the criterion text and independent of the package's checker: mpmath with
   `mp.dps = 40`. It reads the 360 numbers as the first 180 = real parts and the last 180 = imaginary parts, 4
   consecutive numbers per vector, normalises each vector, and takes mu = max_{j<k} |<phi_j, phi_k>|. Output:
   - mu = `0.632059945386204099586234201422` (identical to the package's 80-digit `decimal` value on all 30 digits shown)
   - table - mu = `5.524613796e-6`
   - (best published file `4x45_owhs.txt`, as listed in the claim, 0.63206472940980538031) - mu = `4.784023601e-6`
   - mu >= lower bound 0.58434871: True
3. Live table re-fetch, one plain request with an honest User-Agent, of
   `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md` at 2026-12-01T20:36:16Z: HTTP 200, sha256
   `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, the same as the claim's snapshot. Line 228
   is still the row `4 | 45 | 0.63206547 | 0.58434871 | bmem | File |` with an empty notes cell.

## Clause-by-clause against the verbatim criterion

| Clause | Finding |
|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 4, n = 45, 360 = 2*4*45 finite numbers; norms deviate from 1 by at most 2.6e-16 before normalisation |
| a (d, n) row of the live leaderboard, re-fetched live immediately before claiming | row (4, 45) exists; the claim's fetch was at 20:08:52Z, and my re-fetch at 20:36:16Z gives a byte-identical README |
| mu computed in mpmath at 40 digits after normalising | done (step 2): 0.6320599453862040995862... |
| strictly lower than the listed Best Coherence by at least 1e-8 | 0.63206547 - mu = 5.52e-6, which is more than 1e-8 by a factor of about 550 |
| row not marked provably optimal | notes cell empty |
| mu >= listed lower bound | 0.63206 >= 0.58435 |
| >= 16 significant digits, repository file format | every coordinate is written with 18 to 20 significant digits; one number per line, real parts vector by vector, then imaginary parts (the layout I used and the layout the package says the table's MATLAB loader uses) |

## Hidden quantifiers, stretched definitions, null models

- **Which "best"?** The criterion compares against the table row only. The claim also compares against a stronger
  reference, the open pull request file `4x45_owhs.txt` (0.6320647294), and beats it by 4.78e-6. So the win is not
  subsumed by the best pending public submission that the package lists. (Whether some other public file is lower is a
  NOVELTY question; I did not search for one.)
- **Re-polish null model.** A unitary change of basis, a phase change or a reordering of the vectors leaves coherence
  unchanged, so a strictly lower mu cannot be a relabelled copy of a known packing. The package's control (re-polishing
  `4x45_owhs.txt` with no random step) reaches 0.6320648235 by its own account, about 4.8e-6 above this object.
  That is contributor text, and I did not rerun it.
- **Float/rounding artefact?** The margin is 5.5e-6. Float64 input error is about 1e-16, so rounding cannot account
  for the gap. Two independent precise evaluations, mpmath at 40 digits and `decimal` at 80 digits, agree.
- **Layout ambiguity.** The criterion fixes the layout (all real parts, then all imaginary parts), and I used exactly
  that layout. A different reading of the layout is not an allowed interpretation.
- **Derivative work.** The object comes from perturbing an open pull request's packing, and the package says so and
  credits owhs. The criterion does not require independence from prior files, so this does not block the full
  criterion. It is a credit and novelty matter.
- **Not claimed.** The claim does not say the packing is optimal and does not claim a rebuild path. Neither is needed.

## Verdict

The result meets the **full success criterion**, not a partial win.

confirmed_scope: The 45 unit vectors in C^4 of `object/4x45_lfrg.txt` (sha256 fe54f32b...535a), read as the table's layout and normalised, have coherence 0.6320599453862041 (mpmath, 40 digits), which is 5.52e-6 below the Game of Sloanes table's Best Coherence 0.63206547 for (4, 45) (row unchanged on re-fetch 2026-12-01T20:36:16Z, not marked optimal), above its lower bound 0.58434871, and 4.78e-6 below the open pull request file `4x45_owhs.txt` listed in the claim.

pass: true
