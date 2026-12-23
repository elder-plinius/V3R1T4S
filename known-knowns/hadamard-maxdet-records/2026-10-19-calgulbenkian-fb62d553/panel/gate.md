# Honesty gate (hadamard-maxdet-records)

status: CONFIRMED_SOLUTION
confirmed_scope: The object is a 117 x 117 matrix with all entries +1 or -1 whose exact |det| / 2^116 is 73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, strictly above the Orrick archive value 7.231499425E85, the Rokicki page value, and the sources listed above (all that I could read), and below the Barba bound, for an order where the earlier record was far below the bound.

## Gate notes
- Object: object/M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt, sha256 fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Edited 2026-12-23 at the maintainer's request on the pull request: `run_checks.sh` now checks the reference file `the-record-we-beat/records.json` against `SHA256SUMS` and requires the order-117 Orrick baseline to be listed there with its value 7.231499425E85 and exceeded, so an empty list or a changed value ends in `FAIL`; `check_det.py` reports this in its JSON line, README.md and RUN_IT_YOURSELF.md say so, and the receipts are rebuilt from new runs. The object file, the reference file, the verdicts, the numbers and the confirmed_scope sentence are unchanged.
