# Honesty gate (codetables-binary-linear)
[Edited 2026-12-11 at the maintainer's request on the pull request: the parenthesis about the target id and merged precedent being binary was removed from the confirmed_scope sentence, and the Scope note now says that claims over GF(4) and GF(9) are already merged on this target. The checks, numbers and verdict are unchanged; the confirmed_scope sentence lost only that parenthesis, identically in README.md, here and in panel/criterion.md.]

status: CONFIRMED_PARTIAL
confirmed_scope: Exact-rational Delsarte LP dual certificate (degree 7) that no (unrestricted or linear) code of length 55, size 7^10 and minimum distance at least 40 exists over an alphabet of size 7, so U(7,55,10) is at most 39 against the live table value 40; not implied by one-step propagation from the live neighbours I fetched; the target-scope reading for q = 7 follows the literal GF(q) text of the criterion.

## Gate notes
- Object: object/lp_cert_q7_n55_k10_dub40.json, sha256 01a7b3f11d0b35810510fb80338c6a7f25f4d7e44606ec85fdd7c670f5e89662.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the claim folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Scope (note of 2026-12-11, at the maintainer's request): the bank target codetables-binary-linear is named for binary codes, but claims over GF(4) and GF(9) are already merged on this target (checked on the main branch on 2026-12-11), so this cell counts under it.
- Edited 2026-12-11 at the maintainer's request on the pull request: the parenthesis in the confirmed_scope sentence and the Scope note were changed as the note above says, and panel/criterion.md carries a dated note correcting its statement about a Griesmer chain on the live cell page. Verdicts and numbers are unchanged; the confirmed_scope sentence lost only that parenthesis, identically in README.md, panel/gate.md and panel/criterion.md.
