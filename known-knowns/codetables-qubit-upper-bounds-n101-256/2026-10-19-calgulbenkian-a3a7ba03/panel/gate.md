# Honesty gate (codetables-qubit-upper-bounds-n101-256)

status: CONFIRMED_SOLUTION
confirmed_scope: Exact integer Farkas certificate (quantum weight-enumerator LP with shadow constraints, no purity assumption) that no qubit stabilizer code [[117,3,d]] with d at least 39 exists, so the upper bound for [[117,3]] is at most 38 against the live value 39 fetched 2026-10-19; the value is below the propagation closure of the live table plus the 56 listed pull-request values plus the other claimed cells.

## Gate notes
- Object: object/cert_117_3_39_sh.json, sha256 a3a7ba03a048421c32a1630e2ba1ec4784653e99b640c0cd4731abaa113f6ac4.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Edited 2026-12-11 at the maintainer's request on the pull request: the three reports were edited (dated notes in each): plain statements replace the open-question labels, material about other claims was removed from the novelty report, the reproduce report lists the package's files, and the criterion report's fetch note names its page. The README credits line and Compared-to table were also edited. Verdicts, numbers and the confirmed_scope sentence are unchanged.
