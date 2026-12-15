# Honesty gate (codetables-binary-linear)
[Edited 2026-12-11 at the maintainer's request on the pull request: the statement that no non-binary claim is merged on this target and that its precedent is binary was replaced by the dated statement that claims over GF(4) and GF(9) are already merged here, in the confirmed_scope sentence and in the Scope note. The checks, numbers and verdict are unchanged; the confirmed_scope sentence changed only in that clause, identically in README.md, here and in panel/criterion.md.]

status: CONFIRMED_PARTIAL
confirmed_scope: Exact-rational Delsarte LP dual certificate (degree 3) that no (unrestricted or linear) code of length 67, size 8^5 and minimum distance at least 56 exists over an alphabet of size 8, so U(8,67,5) is at most 55 against the live table value 56; not implied by one-step propagation from the live neighbours I fetched; the target-scope reading for q = 8 follows the literal GF(q) text of the criterion (as of 2026-12-11, claims over GF(4) and GF(9) are already merged under this target).

## Gate notes
- Object: object/lp_cert_q8_n67_k5_dub56.json, sha256 15d4c77a8595afddc79a2c9a96a7d24d7e9152fbb10258401b7def9dd6abfebb.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the claim folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Scope (note of 2026-12-11, at the maintainer's request): the bank target codetables-binary-linear is named for binary codes, but claims over GF(4) and GF(9) are already merged under this target (checked on the main branch on 2026-12-11), so this cell counts under it.
- Edited 2026-12-11 at the maintainer's request on the pull request: the confirmed_scope clause and the Scope note about the target id and merged precedent were replaced as the note above says. Verdicts and numbers are unchanged; the confirmed_scope sentence changed only in that clause, identically in README.md, panel/gate.md and panel/criterion.md.
- Edited 2026-12-13 at the maintainer's request on the pull request: in panel/criterion.md, under Target coverage, the undated sentence on maintainer precedent for q other than 2 was replaced by the dated statement that claims over GF(4) and GF(9) are already merged on this target. Verdicts, numbers and the confirmed_scope sentence are unchanged.
