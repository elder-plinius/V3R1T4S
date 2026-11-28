# Honesty gate (cage-upper-bounds)

status: CONFIRMED_PARTIAL
confirmed_scope: Under the forward-arc cycle convention that the source paper's table uses, the object is a connected [2,9;6]-mixed graph on 294 vertices (every vertex 9 edges, 2 in-arcs, 2 out-arcs, girth exactly 6), which is a partial win p2 against the listed upper bound 320 for [2,9;6] in arXiv 2506.20003 Table 1, and not a cage record.

## Gate notes
- Object: object/mixed_z2_r9_g6_N294.json, sha256 db59df4a75389bb9ce7677d53d07768d30c91f41d31d855a232defead7aae912.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Refile of the contributor's PR #104, closed unmerged on 2026-10-14 in the bulk close of about thirty early PRs during a handoff, not for a defect.
- Girth 6 holds under the forward-arc cycle convention (direction-blind girth is 4). The panel found the source table itself uses that convention: several of its listed values are impossible under the direction-blind reading (for example 196 is below the Moore bound 222 for an 11-regular girth-6 graph).
- Edited 2026-11-28 at the maintainer's request on the pull request: README.md and panel/novelty.md now state that arXiv:2610.14110 gives the upper bound 320 for this cell by formula (Table 2 row am2, q = 9) and the lower bound 188 (Theorem 3.1), and that its girth-6 Table 6 stops at 7 edges (they first said the paper had no girth-6 entry for it); the saved excerpt of arXiv:2506.20003 was removed and the reports that named it were reworded. Verdicts, the object and the confirmed_scope sentence are unchanged; 294 is below 320 and above 188.
