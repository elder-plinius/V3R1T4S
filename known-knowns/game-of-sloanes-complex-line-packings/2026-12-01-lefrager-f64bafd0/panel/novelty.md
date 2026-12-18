# NOVELTY skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (5, 38)

context: claude-code Agent subagent

Object: `object/5x38_lfrg.txt`, sha256 `f64bafd03942c26eb8c685268c6bcc5150bd27bedc7d47301f88b0759040e27e`.
Coherence, computed with the package's own standard-library checker (`verify-it-yourself/check_submission.py`,
Python `decimal` at 80 digits, from the decimal strings): `0.499978076748297900091758004945`, 281 pairs within
1e-8 of the maximum.

## 1. Primary table: one plain request

- URL: `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md`
- Time: 2026-12-01T20:36:13Z. HTTP 200, one request, User-Agent `V3R1T4S-research-bot (honest client)`.
- sha256 of the body: `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`. This is identical to the
  claim's snapshot (`the-record-we-beat/live_table_snapshot.txt`, fetched at 20:08:52Z), so the table has not changed.
- Row (5, 38), verbatim: Best Coherence `0.49998890`, lower bound `0.48199920`, creator `jrr`, notes column empty. It
  is not marked optimal.
- Table head commit seen through git: `e43ad02ab7830cb7d0352d9e415c99f7f2014077`.
- Object versus table: the object is lower by 1.082e-05, which is at least 1e-8. The object is above the lower bound.

## 2. Access incident (disclosed)

I listed the files of Game of Sloanes pull requests #11 to #17 through `api.github.com`, and each returned HTTP 200.
The same listing for #18 to #22 returned **HTTP 403** ("API rate limit exceeded"). I stopped there:

- I made no retry and no further `api.github.com` call.
- I read the contents of the pull requests through one plain `git fetch` of the public `refs/pull/N/head` refs, with
  the same honest User-Agent. That is a different resource and was not a retry of the blocked page.
- All other reads (raw files, release pages, arXiv) returned 200, apart from one arXiv `http` request that returned
  301 and was followed once over `https`.

## 3. Published objects for (5, 38): everything found, lowest first

Each value below was computed by the package's stdlib checker from the file's decimal strings, unless it is marked
float64.

| file | where | sha256 (prefix) | coherence | object lower by |
|---|---|---|---|---|
| `5x38_lpcl.txt` | **loopstudioapp/science**, `results/004-complex-line-packings/packings/`, tags v1.0 and v1.2 (2026-11-28) and main `dac76e219006ecb07acae003ea79e0b369cacebe` | `6d25a3d7` | `0.499980815827440481736139321770` | 2.739e-06 |
| `5x38_bmea.txt` | Game of Sloanes PR #20 (open); V3R1T4S PR #1138; TheBenMeadows/packing-records (one blob across all 19 branches and tags, identical to bmea) | `386918bc` | `0.499980998839978899992989845882` | 2.92e-06 |
| `5x38_grai.txt` | Game of Sloanes PR #17 | `d57d22dd` | 0.4999857906 (package receipt) | 8.5e-06 |
| `5x38_djma.txt` | Game of Sloanes PR #15 | `79dda700` | 0.4999864757 (package receipt) | 8.6e-06 |
| `5x38_jrr.txt` | table, main | `f65b0a2a` | 0.4999889034 (float64) | 1.08e-05 |
| `5x38.txt` (working file) | V3R1T4S PR #1138 | `604acce5` | 0.4999946671 (float64) | 1.6e-05 |
| `5x38_AUTO.txt` (older table file) | Game of Sloanes PRs #1 to #9 heads | `6fae9fe3` (git blob) | 0.5000000000000003 | 2.2e-05 |
| `5x38_lfrg.txt` | Game of Sloanes PR #22 (lefrager-lab, opened 2026-12-01) | `f64bafd0` | identical to the object | (the contributor's own submission, not prior art) |

**Correction the package needs:** `5x38_lpcl.txt` (loopstudioapp/science) is lower than `5x38_bmea.txt` by 1.83e-07.
The package does not list it. Its README, `the-record-we-beat/README.md` and the checker's `--best` value
(`0.4999809988399788`) therefore name the wrong "best published" packing.

The object still beats lpcl by 2.739e-06. The run below uses lpcl's exact value and prints `PASS`:
`check_submission.py --best 0.499980815827440481736139321770`.

The package should name lpcl, credit it, and pass its value to `--best`. This does not change the verdict.

## 4. Where I searched

- **Game of Sloanes pull requests, open and closed (#1 to #22).** I listed every head through git. The only (5, 38)
  submissions are djma (#15), grai (#17), bmea (#20) and lfrg (#22, the claimant). No pull request contains a 5x39 to
  5x45 submission.
- **elder-plinius/V3R1T4S.**
  - I fetched all 1,264 `refs/pull/*/head` trees plus main and searched them for (5, 38) to (5, 44) files.
  - Only PR #1138 has any: `5x38_bmea.txt`, a working `5x38.txt`, and a working `5x39.txt`.
  - Upstream `TROPHY_CASE.md` (fetched 2026-12-01T20:40:39Z, HTTP 200) has no Game of Sloanes entry.
  - On main, `known-knowns/game-of-sloanes-complex-line-packings/` holds no (5, 38) package. The local snapshot of
    this repository dates from 2026-11-18, so I checked upstream main and every PR head rather than relying on it.
  - PR #1322 (2026-12-01, lefrager) concerns (4, 42) only.
- **TheBenMeadows/packing-records.** I checked all branches and tags. The v1.7.0 release assets are source archives
  only, so the tree covers them. Its 5x38 file is identical to bmea.
- **loopstudioapp/science.** I checked all branches and tags. The v1.0 and v1.2 release assets are source archives
  only. Its result README lists the 5x38 row as an LP polish of bmea, 0.4999809988 to 0.4999808158.
- **Literature.**
  - Web searches for "Game of Sloanes" 2026 improvements, 38 lines in C^5, and "5x38" turned up no (5, 38) value
    below the ones above.
  - One arXiv API query for "line packings", "Grassmannian frames" or "Game of Sloanes", sorted by date, returned two
    items from 2024-12 onward.
  - The only relevant one is arXiv:2504.21084, a genetic algorithm for complex frames. Its abstract says it covers
    configurations up to d=6, n=36, so it gives nothing for (5, 38).

## 5. Neighbouring cells and trivial edits

- **Deletion from larger n.**
  - The table's 5x39, 5x40 and 5x41 AUTO files all have coherence 0.5000000000000003. They have 532, 560 and 592
    pairs within 1e-6 of that maximum.
  - I tried every deletion of 1 vector from 5x39 and of 2 vectors from 5x40. All stay at 0.5.
  - Rows (5, 42) to (5, 45) are at 0.50000000, and (5, 45) is marked optimal with lower bound 0.5. All of these sit
    above the object.
  - The best one-vector deletion from the PR #1138 working `5x39.txt` gives 0.500000001 (float64).
  - No published packing with n > 38 in C^5 has coherence below 0.5. Deletion cannot produce the object's value.
- **Restriction, relabelling, symmetry.** These do not change coherence, so none of them lowers any published file
  below its own value.
- **Seeded from a published object: named, and beats the polish alone.**
  - The package says the object was seeded from `5x38_bmea.txt` and credits it.
  - After alignment by per-vector phase and a global unitary, with the same vector order, the object is a genuine
    move away from bmea. The largest per-vector distance is 0.060 and the mean is 0.026 (float64).
  - A local numerical polish of bmea alone gives:
    - the package's own 7-round control: 0.4999807241;
    - my independent SLSQP minimax polish of bmea, run to stall ("positive directional derivative"):
      0.4999807267 (float64);
    - loopstudioapp's LP polish: 0.4999808158.
  - The object, at 0.4999780767, is about 2.65e-06 below the best of these. It beats what polishing the seed gives
    without the random hops.

## Verdict

The object strictly beats the live table row (by 1.08e-05) and every published (5, 38) packing I could find,
including `5x38_lpcl.txt`, which the package missed (by 2.74e-06). Each margin is well above the 1e-8 resolution.

- No deletion, restriction, relabelling or local polish of a published object reaches it.
- The seed is named, and the object beats polishing that seed alone.
- The 403 above affected only the GitHub REST file listing. The table itself was fetched cleanly with HTTP 200.

Required before publication: add `5x38_lpcl.txt` (loopstudioapp/science, sha256 `6d25a3d7…`, coherence
0.4999808158) as the best published comparator, in the README, in `the-record-we-beat/README.md` and in the checker's
`--best`.

pass: true
