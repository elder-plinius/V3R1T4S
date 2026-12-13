# Honesty gate (codetables-binary-linear)

status: CONFIRMED_PARTIAL
confirmed_scope: The object file's entry n=45, k=34 is a qubit stabilizer code [[45,34,4]] (11 independent commuting generators, no logical of weight 3 or less, a weight-4 logical), exactly checked here, and 4 is strictly above the live codetables.de QECC lower bound 3 for [[45,34]] (fetched 2026-10-19) and equals its upper bound; this covers only this cell under p1 and says nothing about novelty against the literature or about the other five cells.

## Gate notes
- Object: object/new_optimal_stabilizer_codes_r11_d4.json, sha256 3e9858a143b751d715399b3dc8248129a522c4d2628dfb3bc074f09c0930b9c0.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the claim folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Partial win p1 (a quantum code beating the live codetables.de QECC lower bound): distance exactly 4 against the live cell's lower bound 3; 4 equals the cell's upper bound, so the code is optimal for its parameters.
- This code comes from a construction (an extension of a [[64,53,4]] code with 11 parity checks) that also gave codes at other cells; this cell is judged separately and does not follow from a neighbouring live cell.
- The object file credits the [[64,53,4]] base code to 'Dastbasteh et al.'; the codetables.de page of that cell, https://codetables.de/QECC.php?q=4&n=64&k=53 (read on 2026-12-11), gives 'Construction type: Dastbasteh' for its [[64,53,4]] quantum twisted code, so the base code is credited to Dastbasteh et al. The novelty report's earlier doubt about this credit is corrected by the dated note in that report.
- On 2026-12-11, at the maintainer's request on the pull request, the three reports were edited (dated notes in each): plain statements replace the numbered answers to open questions; the review-ruling note, the mention of closed pull requests and the q=2 fetch note were removed from the novelty report; and its first fetch time and last-modified date were corrected to the package record. Verdicts, other numbers and the confirmed_scope sentence are unchanged. A correction on the attribution of the base code was added to the dated note of the novelty report: the codetables.de page of the [[64,53]] cell, read on 2026-12-11, gives Dastbasteh as the construction type.
- On 2026-12-13, at the maintainer's request on the pull request, the wording on the base code's attribution was corrected in README.md (Not claimed and Credits), in how-we-built-it/README.md and in the bullet above on the base code: the base [[64,53,4]] code is credited to Dastbasteh et al., as codetables.de lists it. Verdicts, numbers and the confirmed_scope sentence are unchanged.
