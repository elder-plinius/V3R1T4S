# What one sperm whale's coda predicts about the other whale's next coda: a negative result for "the responder echoes the coda it just heard"

Target `sperm-whale-next-coda-beyond-first-order`. **Not a claim** on the bank's success criterion or on any
enumerated partial win, and not panelled as one. It is a pre-registered conditional measurement on the bank's own
streams, tokens and folds, shipped with its negative outcome because the human who ran it asked for the evidence
to be published either way. Maintainers may prefer it outside `known-knowns/`; nothing else in the repo is touched.

## What

At a change of speaker in `sperm-whale-dialogues.csv` (2,047 positions where whale B calls right after whale A and
B has called earlier in the same recording), B's next coda token is predicted mostly by **B's own last coda**:
0.677 bits per coda beyond the recording's repertoire so far. **A's coda adds G = 0.012957 bits per coda** beyond
that (95 % REC-bootstrap interval [0.000509, 0.024331]), and it beats all 400 within-recording null controls
(best control 0.008191). But the pre-registered lag control fails: A's side one coda earlier does almost as well
(difference 0.005905, interval [-0.005244, 0.015936]). Under the rule frozen before measuring, the verdict is
**LOCAL DRIFT ONLY**: the hypothesis that the responder echoes the specific coda it just heard is not supported. What
crosses speakers is a small shared drift, and it lives only in the duration bin: with click-count tokens G is
-0.000022 [-0.001872, 0.001848]. One recording carries 30.6 % of the gain; without it the interval for G
includes 0.

| model at the 2,047 speaker changes (pooled over 5 held-out REC folds) | bits per coda |
|---|---|
| repertoire so far (unigram + recording cache) | 2.623397 |
| + A's adjacent coda | 2.519120 |
| + B's own last coda | 1.946303 |
| + both | 1.933346 |
| + B's own last coda + A's side one coda earlier (lag control) | 1.939251 |

Plain reading: in these DTag exchanges a whale's answer is mostly a continuation of its own line. B repeats its own
previous token at 66.5 % of these positions, A's just-heard token at 28.9 %, and a random token of another whale
from the same recording at 24.0 % (an exploratory count that was not pre-registered).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. It takes a few seconds and needs only the Python 3 standard library, with no network. It recomputes every number above
from the shipped per-position probabilities and null controls, reruns the bootstrap with its own seeds and
reapplies the decision rule. `RUN_IT_YOURSELF.md` rebuilds everything from the source CSV (about 25 minutes).

## Compared to

Nothing is beaten; there is no published value for this conditional quantity. Context only:

| quantity | value | source | fetched (UTC) |
|---|---|---|---|
| R1 under the frozen recipe (order-statistic bin edges) | 2.780997 | this package, `how-we-built-it/baseline/` | 2026-12-20 |
| R1 with numpy's interpolated quantile edges | 2.780154 | this package (diagnostic), equal to draft PR #1189 | 2026-12-20 |
| status source (arXiv query in the bank entry) | open, newest entry 2612.02946 (tracking, unrelated) | `the-record-we-beat/record.md` | 2026-12-20T12:25:32Z |

The R1 check matches #1189 to six decimals once the quantile rule matches, so streams, folds, tokens and scoring
agree. The 0.000843-bit gap is a fifth free choice in the bank text ("5 equal-frequency Duration bins") that issue
#1188 does not list.

## Not claimed

- Not the bank's full criterion, p1, p2, p3 or p4. Test positions are chosen with the predicted coda's whale label
  (a conditional "given that B answers" analysis), which the bank's criterion forbids as a model input.
- This does not say that whales never match each other. The data paper reports rubato and ornamentation imitated
  across whales; five duration bins are far coarser than rubato, and this test cannot see it.
- This is not a three-skeptic V3R1T4S panel. One fresh-context subagent reproduced the numbers independently
  (`panel/reproduce.md`); there is no win to panel, so no NOVELTY or CRITERION skeptic was run. Status: `NOTHING`.
- Whale labels are per recording, as the bank warns; "B's own last coda" assumes one label is one animal within a
  recording.

## Credits

- Data: Pratyusha Sharma, Shane Gero, Roger Payne, David Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas,
  "Contextual and combinatorial structure in sperm whale vocalisations" (Nature Communications 15:3617, 2024),
  <https://github.com/pratyushasharma/sw-combinatoriality>.
- The matching idea: Schulz, Whitehead, Gero and Rendell, "Overlapping and matching of codas in vocal interactions
  between sperm whales: insights into communication function", Animal Behaviour (2008),
  doi:10.1016/j.anbehav.2008.07.032 (metadata checked, paper not opened).
- The R1 recipe and the interpolated-quantile reading: draft PR #1189 and issue #1188 (SapereAudeAI); other open
  work on this target: #1159 and #1175 (OrenSleepwalker), #1190 and #1191 (SapereAudeAI).
- The bank entry, the kit and the checker come from V3R1T4S, <https://github.com/elder-plinius/V3R1T4S>.
