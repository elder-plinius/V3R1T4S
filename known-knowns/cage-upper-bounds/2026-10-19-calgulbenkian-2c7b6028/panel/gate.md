# Honesty gate (cage-upper-bounds)

status: CONFIRMED_PARTIAL
confirmed_scope: Under the forward-arc cycle convention that the source paper's table uses, the object is a connected [2,11;6]-mixed graph on 450 vertices (every vertex 11 edges, 2 in-arcs, 2 out-arcs, girth exactly 6), which is a partial win p2 against the listed upper bound 480 for [2,11;6] in arXiv 2506.20003 Table 1, and not a cage record.

## Gate notes
- Object: object/mixed_z2_r11_g6_N450.json, sha256 2c7b60282a1cf2cb4de947f8aa0554577cc57874f1d7c547ce6f1a90e05d8fb6.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Refile of the contributor's PR #105, closed unmerged on 2026-10-14 in the bulk close of about thirty early PRs during a handoff, not for a defect.
- Girth 6 holds under the forward-arc cycle convention (direction-blind girth is 4). The panel found the source table itself uses that convention: several of its listed values are impossible under the direction-blind reading (for example 196 is below the Moore bound 222 for an 11-regular girth-6 graph).
- Edited 2026-11-28 at the maintainer's request on the pull request: README.md now states what arXiv:2610.14110 gives for this cell (girth-6 tables only up to 7 edges, the bound am2 of 480, no bound from jj4, the lower bound EB(11,2,6) = 272) and corrects, by a dated note, the two statements in panel/novelty.md that said the paper had no girth-6 entry for it; the saved excerpt of arXiv:2506.20003 was removed and the report lines that named it were reworded. Verdicts, the object and the confirmed_scope sentence are unchanged; 450 is below 480 and above 272.
