# Independent domination of Q12 · upper bound

status: CONFIRMED_PARTIAL
partial_win: p2
confirmed_scope: The independent domatic number of the ordinary 12 by 12 queens graph is at most 19.
reviewed_utc: 2026-12-27T16:59:40.835246+00:00

All three independent reviewers passed. See [reproduction](reproduce.md), [novelty](novelty.md) and [criterion](criterion.md). I checked the findings against the frozen inputs and Table 1 of [Lauri's correction](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) read at 2026-12-27T16:50:49.249694+00:00 (HTTP 200). The independent interval is 18–20. No superseding result or routine implication was identified. The separate single-team count A002568 is outside the status comparison and is not used.

The independent enumeration and translation audits establish completeness outside the proof traces. The two reduced CNFs were refuted with checked DRAT proofs and both encodings admit 19 in full and restricted controls. At seven squares per class, 21 or more are impossible. This lowers the upper endpoint from 20. It gives no separate construction credit.

This gate concerns one bound and is subject to the pinned workspace check. It does not constitute external acceptance.
