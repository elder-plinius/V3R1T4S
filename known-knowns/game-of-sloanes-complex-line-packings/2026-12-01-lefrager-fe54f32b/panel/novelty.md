# NOVELTY skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 45)

context: claude-code Agent subagent

Object: `object/4x45_lfrg.txt`, sha256 `fe54f32bb63254691c4f53266e923d3b88607cdddba38d8aff45ac9b1268535a`.
I read only the neutral copy of `claim/`. All coherences below are my own recomputations: mpmath at 40 digits,
from each file's decimal strings, after normalising each vector, printed to 20 digits.

## 1. Live table (one plain request, honest User-Agent naming V3R1T4S)

- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md
- Time: 2026-12-01T20:36:13Z. HTTP 200. sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`.
  This is byte-identical to the claim's snapshot (`the-record-we-beat/live_table_snapshot.txt`, fetched 20:08:52Z).
- Row, line 228, verbatim:
  `<tr><td>4</td><td>45</td><td>0.63206547</td><td>0.58434871</td><td>bmem</td><td><a href="CurrentBestPackings/4x45_bmem.txt">File</a></td><td></td></tr>`
- So: Best Coherence 0.63206547, lower bound 0.58434871, creator bmem, notes column empty (no optimality mark).
- Neighbouring rows: (4, 44) 0.63028266 (hlc) and (4, 46) 0.63583204 (hlc).

## 2. Every published (4, 45) file I found

| file | source | coherence (mpmath, 40 digits) | pairs within 1e-8 of max |
|---|---|---|---|
| object `4x45_lfrg.txt` | this claim | 0.63205994538620409959 | 256 |
| `4x45_owhs.txt` | gnikylime/GameofSloanes PR #18 (owhs, open), head b0f64bcc, sha256 ce5e7036... | 0.63206472940980538031 | 256 |
| `4x45_bmea.txt` | PR #20 (TheBenMeadows, open), head cd4bf5ea, sha256 7b4d5ca6...; also `game-of-sloanes/4x45.txt` in TheBenMeadows/packing-records main, same sha256 | 0.63206482550050783539 | 256 |
| `4x45_bmem.txt` | table file, CurrentBestPackings/ (sha256 36be4bc7...); came in through closed PR #6 | 0.63206547280822420539 | 4 |

- The object is lower than the best published file (owhs) by 4.78e-06, and lower than the table value by 5.52e-06.
  Both gaps are far above the 1e-8 threshold.
- The object is above the lower bound 0.58434871.
- **GoS PR #22.** It was opened 2026-12-01T20:12:20Z by lefrager-lab, the contributor named in this claim. It adds
  `SubmittedPackings/4x45_lfrg.txt`, which I fetched from the head 8d7c0e7d at 20:36:37Z. Its sha256 is
  fe54f32b..., byte-identical to `object/4x45_lfrg.txt`. This is the claim's own object published by its own
  contributor, so it is not prior art by anyone else. No other published file ties or beats the object.

## 3. Pull requests and repository searches

- **gnikylime/GameofSloanes PR list.** API `pulls?state=all`, 20:36:17Z, HTTP 200, sha256 a6705cae.... It lists
  22 PRs (#11-#22 open, #1-#10 closed).
- **File lists.** I fetched the file lists of PRs #9 and #11-#22 through the API (20:36:23-26Z, all HTTP 200).
  - (4, 45) files appear only in #18 (owhs), #20 (bmea) and #22 (this claim's object).
  - #21 (kelvinfkr, 2026-12-01) has 6x49, 7x24 and 7x25 only.
  - #19 has 4x49_ARC as its only d=4 file near this cell.
- **Rate limit.** The PR #6 file-list API call returned HTTP 403 at 20:36:26Z with the API rate limit exhausted. I did
  not retry it. Instead I made one plain request to the html page https://github.com/gnikylime/GameofSloanes/pull/6/files
  (20:44:26Z, HTTP 200, sha256 efc62a62...). Its only (4, 45) file is `4x45_bmem.txt`, the current table file.
- **Not file-checked.** Closed PRs #1-#5, #7, #8 and #10 were not file-checked. All of them closed before the table's
  head commit of 2026-04-28, so whatever they contributed is reflected in the table. Later independent submissions
  (October and November 2026) reached only 0.6320647. That point is circumstantial.
- **Fork mains.** I requested `SubmittedPackings/4x45_owhs.txt` from owhs/GameofSloanes main and
  `SubmittedPackings/4x45_bmea.txt` from TheBenMeadows/GameofSloanes main (20:44:26Z). Both returned 404, so neither
  fork's main carries a newer (4, 45) file. The PR heads above are the published versions.
- **Releases.**
  - gnikylime/GameofSloanes and owhs/GameofSloanes have no releases (release pages fetched 20:37:47Z and 20:37:50Z,
    HTTP 200).
  - TheBenMeadows/packing-records has release v1.7.0. Its expanded asset list (20:38:04Z, HTTP 200) has only the
    source archives. Its main-branch 4x45 file is the bmea file above.
- **elder-plinius/V3R1T4S pull requests.**
  - The API call returned HTTP 403 at 20:36:57Z (`x-ratelimit-remaining: 0`). I did not retry it.
  - Instead I used the github.com html search `is:pr sloanes`, two pages (20:37:04Z and 20:37:12Z, both HTTP 200,
    sha256 1f1a9468... and 911d58ed...). It reports totalCount 35, open and closed.
  - No title names (4, 45) or 45 vectors in C^4. The d=4 claims are (4, 42), (4, 44), (4, 29), (4, 28) and (4, 11).
- **elder-plinius/V3R1T4S TROPHY_CASE.md** (raw main, 20:36:57Z, HTTP 200, sha256 83af764f...). It has no Game of
  Sloanes entry. The only matches for "sloane" are "Graham-Sloane" in the constant-weight-codes rows.
- **known-knowns/game-of-sloanes-complex-line-packings/** (github.com tree page, 20:37:17Z, HTTP 200, sha256
  f98cebc9...). It holds two packages: `2026-10-30-zerbytheboss-421cee37` for (5, 49) and
  `2026-11-17-lefrager-7b074535` for (3, 34). Their READMEs (raw, 20:37:22Z, HTTP 200) have no mention of (4, 45).

## 4. Literature, last 24 months

- Searches for complex line packings, C^4, 45 lines, Game of Sloanes, and new Grassmannian-frame or
  complex-projective packing records in 2025-2026 turned up no paper reporting a (4, 45) coherence.
- arXiv 2504.21084 (genetic algorithm for maximally orthogonal frames, v1 2025-04-29, v2 2025-08-11): per its
  abstract page, its largest reported cases go "up to d=6 and n=36". It gives no (4, 45) value.
- The other hits are older (arXiv 1907.07848, 2207.06374) or concern equiangular tight frames, which are not
  relevant at n = 45 > d^2 = 16.

## 5. Trivial edits of published objects

- **Deletion from a larger n.** Deleting vectors cannot lower coherence, so a (4, 45) packing cut down from an
  (4, n >= 46) packing is at least that packing's coherence.
  - The table's (4, 46) is 0.63583204.
  - The only published d=4, n>=46 files I found are 4x48 (PRs #13, #20) and 4x49 (PRs #18, #19). Their cells' values
    are above the (4, 46) value, so they cannot give anything below 0.6358.
- **Adding vectors to a (4, 44) packing.** This cannot lower that packing's coherence, which is at least 0.6302.
  Whether an extension could land under 0.63206 is not settled by this argument. No such published (4, 45) file
  exists, and none of the files above is one.
- **Relabelling and symmetry.** A unitary, per-vector phases and a permutation leave the multiset of pairwise overlaps
  unchanged. I compared the sorted lists of all 990 overlaps (L_inf distance):
  - The three published files are close to one another: owhs-bmea 0.0036, owhs-bmem 0.0031, bmea-bmem 0.0014.
  - The object is about 0.021 from each of them.
  - The frame-operator spectra also differ: object [10.994, 11.131, 11.310, 11.565] against owhs
    [11.049, 11.199, 11.325, 11.428].
  - So the object is not a relabelled or rotated copy of a published file. It is a configuration that has moved away
    from the published one.
- **Local numerical polish (the seeded clause).** The claim states plainly that the object was seeded from
  `4x45_owhs.txt` (owhs, PR #18) and credits it. I ran my own active-set SLSQP minimax polish, with the constraint
  gradient checked against finite differences, at bands 0.001, 0.003 and 0.01 with up to 15 rounds each:
  - from owhs: no improvement, stays at 0.6320647294098;
  - from bmem: reaches 0.6320648002430;
  - from the object (control): no change, stays at 0.6320599453862.

  Local polishing of the published files does not reach the object's value. The gain, 4.78e-06 below owhs, beats
  what deletion, relabelling, symmetry or local polish of any published file gives.
- **Inconsistency in the claim's own control.** `HOW_WE_FOUND_IT.md` says that polishing owhs alone "reaches at best
  0.6320648234989". That is above owhs's own 0.6320647294, so as written the polish made the start worse. My control
  above replaces it, and it does not change the verdict. The wording should still be fixed, for example "polishing
  does not improve owhs; the best other polished value was ...".

## Verdict

- The object's coherence, 0.63205994538620409959, is strictly below the live table value 0.63206547 and below every
  published (4, 45) file I found from anyone else. The best of those is owhs at 0.63206472940980538031, a margin of
  4.78e-06, far above 1e-8. It is not a tie.
- It names its seed, and it beats what trivial edits of that seed and of the other published files give.
- Coverage gaps: closed GoS PRs #1-#5, #7, #8 and #10 were not file-listed, and the V3R1T4S PRs were read from the
  html search rather than the API. Both come from API rate limits, with no retries. They do not change the verdict,
  for the reasons in section 3.

pass: true
