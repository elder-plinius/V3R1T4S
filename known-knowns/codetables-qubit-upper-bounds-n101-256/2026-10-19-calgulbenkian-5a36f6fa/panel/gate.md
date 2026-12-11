# Honesty gate (codetables-qubit-upper-bounds-n101-256)

status: CONFIRMED_SOLUTION
confirmed_scope: Exact integer Farkas certificate (quantum weight-enumerator LP with shadow constraints, no purity assumption) that no qubit stabilizer code [[118,4,d]] with d at least 39 exists, so the upper bound for [[118,4]] is at most 38 against the live value 39 fetched 2026-10-19; the value is below the propagation closure of the live table plus the 56 listed pull-request values plus the other claimed cells.

## Gate notes
- Object: object/cert_118_4_39_sh.json, sha256 5a36f6fa03586c9f56671089d09085a5234041eb155f5f9748a858087831b165.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Edited 2026-12-11 at the maintainer's request on the pull request: panel/criterion.md, panel/novelty.md and panel/reproduce.md were edited (plain statements replace the open-question labels; dated notes in each). The checks, numbers, verdicts and the confirmed_scope sentence are unchanged.
