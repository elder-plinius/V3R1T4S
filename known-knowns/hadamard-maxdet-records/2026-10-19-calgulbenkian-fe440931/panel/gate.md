# Honesty gate (hadamard-maxdet-records)

status: CONFIRMED_SOLUTION
confirmed_scope: The object is a 109 x 109 matrix with all entries +1 or -1 whose exact |det| / 2^108 is 2162897555231082049798834993796033279114137960386362436200469570917630303164899, strictly above the Orrick archive value 1.877483842E78, the Rokicki page value, and the sources listed above (all that I could read), and below the Barba bound, for an order where the earlier record was far below the bound. It also exceeds the merged V3R1T4S value 291 * 27^53 for this order.

## Gate notes
- Object: object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt, sha256 fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Edited 2026-12-23 at the maintainer's request on the pull request: `run_checks.sh` now checks the reference file `the-record-we-beat/records.json` against `SHA256SUMS` and requires both baselines of order 109 (the Orrick value 1.877483842E78 and the value of merged pull request 155) to be listed there with their values and exceeded, so a missing row, an empty list or a changed value ends in `FAIL`; `check_det.py` reports this in its JSON line, README.md and RUN_IT_YOURSELF.md say so, and the receipts are rebuilt from new runs. The object file, the reference file, the verdicts, the numbers and the confirmed_scope sentence are unchanged.
