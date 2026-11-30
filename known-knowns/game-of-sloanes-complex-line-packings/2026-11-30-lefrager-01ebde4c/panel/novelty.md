context: fresh isolated subagent invocation with no prior conversation context

# Novelty and anti-gaming review: (d, n) = (4, 44)

Reviewer role: independent skeptic (novelty, anti-gaming). Everything below was re-fetched or recomputed by the
reviewer; the package's own statements were used only as claims to test.

## 1. Live table (re-fetched)

- `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md`, fetched 2026-11-30T22:22:10Z (UTC),
  HTTP 200, etag `b9321dfa…646b4c`, sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`.
  Latest commit on main: `e43ad02a` (2026-04-28T17:04:24Z).
- Row (README line 227): d=4, n=44, Best Coherence `0.63028266`, Lower Bound `0.58309519`, Creator `hlc`,
  Notes column empty. The legend says ○ marks provably optimal and △ conjectured optimal; neither is present,
  so (4, 44) is not marked optimal in either sense.
- Legend acceptance rule: a packing is better if it beats the previous one "in at least the eighth decimal place".
- Matches `the-record-we-beat/live_table_snapshot.txt` exactly (same sha256, etag, row text, head commit).
- Upstream record `CurrentBestPackings/4x44_hlc.txt` fetched at the same time: sha256
  `f8d096470b95f9eb4e919538c2415ca285c3be479735a7b1d5916a967b6ec2a9` (matches the package).

## 2. Open pull requests on gnikylime/GameofSloanes (checked 2026-11-30T22:22Z)

- 10 open PRs (#11 to #20). File lists of all 10 were read through the GitHub API (pagination on). No file
  named 4x44 in any of them. The only `*44*` files are 6x44 (PRs #14, #15, #18, #20). The one PR touching
  README.md (#17) does not change any d=4, n=43..46 row. No PR body mentions (4, 44).
- 4x45 files: PR #18 `SubmittedPackings/4x45_owhs.txt` and PR #20 `SubmittedPackings/4x45_bmea.txt` (fetched at
  their head commits b0f64bcc and cd4bf5ea), plus the table's `CurrentBestPackings/4x45_bmem.txt`. Best
  delete-one-vector coherence over all 45 deletions:
  - 4x45_owhs: 0.6320647294
  - 4x45_bmea: 0.6320648255
  - 4x45_bmem: 0.6320654684
  All are about 1.8e-3 above the claim, so none undercuts it.
- Closed and merged upstream PRs (#1 to #10): the last merge is 2026-04-21, before the live table's head commit,
  so it is already reflected in the table.

## 3. elder-plinius/V3R1T4S (checked 2026-11-30T22:23Z)

- Local clone pulled to `a5bee793` (2026-11-29). There is no (4, 44) entry in `TROPHY_CASE.md` or in
  `known-knowns/game-of-sloanes-complex-line-packings/`. The two entries there cover 5x49 and 3x34. The only
  repository-wide hits for "(4,44)" are about PENT(4,44) pentagonal geometries, which is unrelated.
- PRs, all states (1249 listed: 571 open, 277 merged, 401 closed): 33 game-of-sloanes PRs (31 open, 2 merged).
  Their 826 changed files were read. Their object files cover 3x24, 3x34, 3x38, 3x41, 3x46, 3x49, 4x28, 4x29,
  5x32, 5x33, 5x36, 5x38, 5x47, 5x49, 6x24, 6x38, 6x42, 6x44..6x49, 7x19, 7x20, 7x23..7x26 and 7x29..7x32.
  None is 4x44. No title or body mentions (4, 44), 4x44 or n = 44 with d = 4.

## 4. Same packing, or genuinely different? (invariant comparison)

Coherence, computed with mpmath (40 digits) after normalising each vector from the decimal strings:
mu(new) = 0.63028261127676193929. mu(hlc) = 0.630282655956 (float64). The new value is 4.87e-8 below the
table's 0.63028266 and 4.47e-8 below the true value of the hlc file. Rounded to 8 decimals, 0.63028261 < 0.63028266,
so the table's acceptance rule is met. The margin is small, about 4.9 units in the 8th decimal.

Invariants under global unitaries, per-vector phases and permutations:

| invariant | new | hlc |
|---|---|---|
| pairs tied at max (tol 1e-6 and 1e-8) | 250 | 250 |
| gap from 250th to 251st overlap | 3.19e-6 | 9.2e-5 |
| max contact degree | 17 | 16 |
| contact-degree histogram (deg 7..17) | 2,3,2,7,11,5,8,3,2,0,1 | 2,1,4,9,8,5,9,4,1,1,0 |
| frame-operator eigenvalues | 10.6051, 10.7252, 11.3071, 11.3626 | 10.6053, 10.7237, 11.3089, 11.3621 |
| top eigenvalue of I+\|G\|^2 | 11.012797 | 11.012838 |
| max diff of sorted overlap lists | 1.94e-3 | |

The contact-degree multisets differ at both tolerances. This difference cannot be produced by a rotation, by
phases or by a permutation, so the object is not the hlc packing rotated or re-labelled. Re-polishing a packing
cannot change its contact graph while it stays in the same basin, and hlc's contact set is sharply separated
(gap 9.2e-5). The new packing is therefore a different local configuration, not hlc re-polished.

**Caveat: provenance.** The new packing is a close neighbour of hlc. In the vectors' given order (no permutation
needed), the moduli of the two Gram matrices differ by at most 2.1e-3, and the two contact graphs share 244 of
their 250 edges (6 removed, 6 added). The package discloses this openly: the start was hlc plus complex noise of
amplitude 0.03, followed by polishing and one disclosed global Haar-random unitary rotation (`rotate.py`). That
rotation hides coordinate similarity but changes no invariant. This is an incremental "neighbouring basin"
improvement built on hlc's record, not an independent new construction. Under the table's rules that is still a
valid, new record.

Also note that the new packing's 250-edge contact set is separated from the 251st overlap by only 3.2e-6.
At a tolerance of 1e-5 or looser, the contact count of the new packing would change. The degree comparison
above is stated at 1e-6 and 1e-8.

## 5. Sanity

- 44 vectors, 352 numbers in the table's layout, norms equal to 1 within 2.2e-16.
- No duplicate lines: the largest pairwise |<u,v>| is mu = 0.6303, far below 1. The smallest overlap is 0.00978.
- Coherence is above the lower bound 0.58309519 by 0.0472.

## Problems found

- None that would block the claim. The margins are thin: 4.9e-8 versus the 1e-8 rule, and a 3.2e-6 contact
  gap. The result is a perturbation-derived neighbour of the existing record, which the package states itself.
  The README and HOW_WE_FOUND_IT statements on the table row, the PR checks, the 4x45 deletion values (0.63206)
  and the coherence all match the reviewer's independent numbers.

pass: true
