# Additional witness comparison

NUMERICAL. The [program linked from the entry](https://oeis.org/A389690/a389690_2.txt) has SHA-256 `9fe51a4caa7f2d3f381c44fcb39b43c270c7bab12204e9cbf7e6e2c59999b61f` in the [request record](../the-record-we-beat/observations.tsv). The preregistration asked for this extra comparison of the individual examples.

Before review we checked the archived source digest and invoked its `sg_eventual_period` function on each set S with m = 29. We compared its entire return tuple, including the prefix, to the literal recurrence. A second check used the independent Nim partner calculation. We used the individual-set function only. The following lines come from the recorded local run on 20 December 2026.

```text
checked maximum example 29 (2, 5, 7, 9, 11, 15, 17, 22, 23, 24, 25, 27, 29) 252 18090
checked maximum example 29 (2, 5, 7, 9, 11, 17, 21, 22, 23, 24, 25, 27, 29) 230 18090
maximum 98649426 (2, 5, 7, 9, 11, 15, 17, 22, 23, 24, 25, 27, 29) binary (7, 134) nimber (252, 18090)
maximum 99681618 (2, 5, 7, 9, 11, 17, 21, 22, 23, 24, 25, 27, 29) binary (7, 134) nimber (230, 18090)
PASS whole literal, direct play, labelled records, public witness and nearby checks
```

The offline reviewers saw the retrieval record without this execution log. After the criterion reviewer identified the omission, a local replay using the same archived bytes reproduced the full log byte for byte. This supplementary note records that limitation. It does not change any review. The main verification procedure works offline without executing third-party code.
