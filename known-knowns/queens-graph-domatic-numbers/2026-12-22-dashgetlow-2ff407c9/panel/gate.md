# Q12 total domination · upper endpoint

status: CONFIRMED_PARTIAL
confirmed_scope: The total domatic number of the 12 by 12 queens graph is at most 19.
partial_win: p2
decision_utc: 2026-12-22T18:03:38Z

Three fresh reviewers passed the new p2 evidence. I reviewed all three reports and their scope. The upper bound concerns unrestricted total domination only. Merging classes preserves total domination, so excluding 20 excludes every larger partition.

- [Reproduction](reproduce.md) regenerated both encodings at 19 and 20, rederived the complete clause sets, checked both control models, audited both binary traces and reproduced the upper bound independently by exhaustive enumeration.
- [Criterion](criterion.md) verified that both reductions cover arbitrary partitions. Each direct CaDiCaL run returned UNSAT and DRAT-trim verified the corresponding proof on the unchanged formula. The two 19-team control runs used known models as decision hints.
- [Novelty](novelty.md) found no preceding public upper bound of 19 for this cell or routine transfer from a known result. The corrected table was fetched at 2026-12-22T17:58:26Z. The count of minimum teams and the general weighted approach have prior sources.

The panel audited the completed verifier runs and independently checked the finite obstruction. It did not launch duplicate long proof checks. This decision covers the new proof chains alone. The separate 19-team construction is outside p2. Project certification requires the passing kit check. No submission or external acceptance is implied.
