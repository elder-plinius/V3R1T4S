# CRITERION skeptic

context: claude-code Agent subagent

target_id: game-of-sloanes-complex-line-packings
object: `object/7x31_lfrg.txt` (sha256 `b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f`; every hash in `SHA256SUMS` re-checked, all OK)

## Criterion, clause by clause

The criterion is quoted verbatim in `CLAIM.md`. Each clause, read literally:

1. **"n unit vectors in C^d, 3 <= d <= 7, for a (d,n) row of the live leaderboard"**: d = 7, n = 31. The file holds
   434 = 2·7·31 numbers. Row (7, 31) is present in the table. Met.
2. **"re-fetched live immediately before claiming"**: the package snapshot is from 2026-12-01T20:08:52Z. I fetched
   `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md` once more at 2026-12-01T20:36:44Z
   (one plain request, honest User-Agent, HTTP 200). The sha256 was
   `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, the same as the snapshot. The row reads
   `<td>7</td><td>31</td><td>0.34941560</td><td>0.33806170</td><td>jrr</td>...<td></td>`. Met.
3. **"coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector"**:
   mpmath is not installed on this machine, so I did not run the clause literally. I wrote my own checker instead. It
   parses every decimal string as an exact rational, computes each |<u_j,u_k>|^2 / (|u_j|^2 |u_k|^2) exactly
   (normalisation is exact), and takes one 60-digit square root of the exact maximum. This is strictly more precise
   than a 40-digit evaluation, so I count it as meeting the definition and do not count it as a stretch. Result:
   mu = 0.348508968851422212342135746680321533996..., attained at pair (21, 29) (0-based), with 325 pairs within
   1e-8 of mu. All 30 digits printed by the author's checker (`verify-it-yourself/run_checks.sh`, which I re-ran:
   PASS, tampered copy rejected) agree with mine.
4. **"STRICTLY LOWER ... than the listed 'Best Coherence' by at least 1e-8"**: 0.34941560 − mu = 9.0663e-4, which
   is 1e-8 about 90,000 times over. Even if mu were computed at 40 digits instead, no rounding at that level could
   change this. Met.
5. **"the row is not marked provably optimal"**: the Notes cell of row (7, 31) is empty. It has neither the ○
   (provably optimal) mark nor the △ (conjectured optimal) mark. Met.
6. **"mu is at least the listed lower bound"**: mu = 0.34851 >= 0.33806170. Met. Because mu is above the bound,
   the "a value below it means a bug" null check does not fire.
7. **"vectors given to >= 16 significant digits in the repository's file format"**: the smallest number of
   significant digits written for any coordinate is 17. The file is newline-separated, with the real parts vector by
   vector and then the imaginary parts. This matches the format in the table README ("a newline-separated list of
   the $2 d n$ entries ..."). The norms of the vectors as written differ from 1 by at most about 1.6e-16. Met.

All clauses of the **full** success criterion are met. This is not a partial win.

## Hidden quantifiers, stretches, null models

- The criterion has exactly one comparison: against the live table row. The claim sentence in `CLAIM.md` adds
  "below every published packing for that cell". That is a novelty statement. It goes beyond what this criterion
  check establishes, so I leave it out of `confirmed_scope`.
- **Subsumption.** The packing is seeded from `7x31_bmea.txt` (bmea, an open pull request outside the table, not on
  the table). On its own, that file already beats the table row. So the table win counts only if the object also
  beats bmea's file by the resolution. I fetched it once from the pinned URL in the package (HTTP 200, sha256
  `accf82a6...1d5c`, matching). bmea's coherence (package value 0.34850931385215991893, which my float check
  confirms) minus mu = 3.450007e-7. That is about 34 times the 1e-8 resolution. The win is not subsumed by that file.
- **Null model "it is just the start file, renamed or barely moved".** Under the same labelling, the vectors move by
  up to 0.123 per coordinate, and the matrix of |<phi_j,phi_k>| changes by up to 6.3e-3 per entry. This is a genuine
  displacement, not a re-save of the start file. It stays in the same basin: 325 near-active pairs, as in the start
  file.
- **Weak point, flagged and not fatal for this criterion.** The package's own control (`HOW_WE_FOUND_IT.md` step 4)
  says polishing the start file without a random step "reaches at best 0.3485268652217". That is *worse* than the
  start file's own 0.3485093. So this control does not show what a competent local polish of the start file would
  reach. Whether the object is more than a numerical polish of a published packing is a NOVELTY question. It does not
  change the literal criterion, which compares against the table.
- The object is a single packing for a single cell. Nothing is bundled.
- No optimality is claimed, and none is implied by the criterion.

## confirmed_scope

confirmed_scope: The 31 unit vectors in C^7 of `claim/object/7x31_lfrg.txt` (sha256 b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f), written to at least 17 significant digits in the Game of Sloanes file format, have coherence 0.3485089688514222..., computed exactly from the file's decimal strings after normalisation; this is 9.07e-4 below the live table's Best Coherence 0.34941560 for the (7, 31) row (not marked optimal; fetched 2026-12-01T20:36:44Z), above that row's lower bound 0.33806170, and 3.45e-7 below the starting packing `7x31_bmea.txt` (sha256 accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c).

pass: true
