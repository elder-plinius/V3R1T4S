# Honesty gate (codetables-binary-linear)

status: CONFIRMED_PARTIAL
confirmed_scope: The object is a pure qubit stabilizer code [[23,9,5]] (14 independent commuting generators on 23 qubits, exact distance 5 by exact MacWilliams and direct enumeration of all Paulis of weight at most 5) whose distance exceeds the live lower bound 4 (upper 6) of the codetables.de quantum cell [[23,9]] as fetched on 2026-10-19 and is not implied by the live one-step neighbours; whether a newer arXiv paper already has it is not decided here.

## Gate notes
- Object: object/qecc_p1_n23_k9_d5.json, sha256 686fb617c1dafe37759247e164ed246cd4ed1c572ea548b8dce8d8abbe450422.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the claim folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- On 2026-12-11, at the maintainer's request on the pull request, the criterion report was edited (dated note in it): a wrong statement about puncturing was corrected and the count of Pauli operators of weight 1 to 5 now reads 8,944,125; README.md now states plainly that the cell is in scope. Verdicts and the confirmed_scope sentence are unchanged.
