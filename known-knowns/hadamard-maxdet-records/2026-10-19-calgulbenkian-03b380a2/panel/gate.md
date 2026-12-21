# Honesty gate (hadamard-maxdet-records)

status: CONFIRMED_PARTIAL
confirmed_scope: This is an enumerated partial win p2 only: a frozen Gram target for order 81 (symmetric positive-definite integer G with diagonal 81, odd off-diagonals obeying the triple congruence, sqrt(det G)/2^80 = 138538465099776000000000000000000000000000000000000000 above the Orrick record 196 * 20^39 = 107752139522048000000000000000000000000000000000000000, an exact rational Q with Q Q^T = G, and 80 realised +-1 rows matching the leading block), not a +-1 matrix of order 81 and not a determinant record.

## Gate notes
- Object: object/G81_p2.json, sha256 03b380a2074785deac39cb19b68c0853cd52ea469f7b848600cc756df42c8992.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Refile of the contributor's PR #69, closed unmerged on 2026-10-14 in the bulk close of about thirty early PRs during a handoff, not for a defect.
- Edited 2026-12-21 at the maintainer's request on the pull request: the checker now requires a defined factor before it compares Q Q^T with G (`Q_den` a nonzero integer, `Q_num` an n x n integer matrix), so a zero denominator with an all-zero numerator no longer passes; the checker and the run script have a direct negative control for that zero pair, README.md names both controls, and the receipts are rebuilt from new runs. The object file, the verdicts, the numbers and the confirmed_scope sentence are unchanged.
