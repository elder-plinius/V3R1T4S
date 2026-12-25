# CRITERION verdict: latin-max-intercalates, partial win p1, cell n = 22 (OEIS A307164, diagonal Latin squares)
context: subagent (fresh executor context started for the CRITERION role only; read the claim package, kit/RULES.md, kit/check_run.py, kit/RUN.md, kit/SUBMIT.md, the bank record table, and public OEIS pages; did not read other panel files)
verdict_utc: 2026-12-25T12:41:51Z
role: CRITERION
verdict: PASS

confirmed_scope: object/square_n22_diag_1069.txt is a diagonal Latin square of order 22 (both the main diagonal and the antidiagonal are transversals) with 1,069 intercalates (2 x 2 Latin subsquares), which is strictly greater than 887, the lower bound listed for n = 22 in OEIS A307164 (comments and the proving list a307164_5.txt), as re-fetched on 2026-12-25 at 12:40:52Z-12:41:02Z; this meets partial win p1 for n = 22 only.

## 1. Allowed range and definition

- Bank partial win p1: a diagonal Latin square (both diagonals are transversals) of order n, 10 <= n <= 28, n not 15 or 16, with more intercalates than the live A307164 bound for that n. n = 22 is in range and is not excluded.
- object/square_n22_diag_1069.txt: 22 rows of 22 entries, symbols 0..21. My own checker (scratch folder, written from the bank definition) confirms it is Latin, and that the main diagonal and the antidiagonal each contain 22 distinct symbols. sha256 40f5d883243d27ecee46943f1ebb793969a07c0b2cf8f23dd1899b77b44ca847, matching INDEX.csv and README.md.
- Intercalate definition: OEIS A307164 says "An intercalate is a 2 X 2 subsquare of a Latin square." The bank's counting method and exhaustive enumeration of 2 x 2 subarrays both give 1069 for the object and 887 for how-we-built-it/controls/baseline_a307164_n22_887.txt.

## 2. Rule 4: one object / table cell per claim

- INDEX.csv has one data row: cell "p1: A307164 n=22 (maximum intercalates in a diagonal Latin square of order 22)", value 1069, table_value 887.
- README.md "## Not claimed" says the main criterion for general Latin squares is not part of this claim, mentions the separate main package only for comparison, and claims no other order. One object. No bundling found.

## 3. Strict improvement over the bank bar and the live record

- Bank (2026-10-30) p1 value for n = 22: 887.
- My live re-fetch, one plain curl GET each with User-Agent "V3R1T4S-criterion-skeptic", no retries, all HTTP 200:
  - https://oeis.org/A307164 at 2026-12-25T12:40:52Z: "Maximum number of intercalates in a diagonal Latin square of order n."; comment "a(22) >= 887". Content identical to the package snapshot apart from the per-request Cloudflare script token.
  - https://oeis.org/history?seq=A307164 at 2026-12-25T12:41:02Z: newest revision "#74 by Sean A. Irvine at Fri Oct 10 00:05:02 EDT 2025", same as the snapshot.
  - https://oeis.org/A307164/a307164_5.txt at 2026-12-25T12:40:52Z: sha256 b21fbe9c534737beef61a8cc558699253f1f883221c9ea8c82f70807b51716ff, identical to the snapshot; "n=22, a(22)>=887". The posted square is byte-identical (ignoring trailing spaces) to the package baseline, which I confirm is a diagonal Latin square with 887 intercalates.
- 1069 > 887, strictly, by 182.

## 4. Package checks, scope, leaks, disclosure

- sha256sum -c SHA256SUMS: all 16 listed files OK.
- On a scratch copy, sh verify-it-yourself/run_checks.sh exited 0, last line PASS, and its output matches verify-it-yourself/RECEIPTS.md line for line, including the negative controls (row swap, single-cell corruption, main-diagonal-only break, antidiagonal-only break, baseline 887, object against 1069), each rejected with exit 1.
- The workspace file runs/n22_diag_from_d5_best.txt (outside the package) is byte-identical to the object, consistent with how-we-built-it/BUILD.md.
- Language: no "solved", "cracked", "first ever", "breakthrough" or "world record". README.md says "single-context, unpanelled".
- Leak scan: no absolute user or home paths, workspace paths, emails, tokens or personal names found.
- AI disclosure: README.md credits "jawfish5-gif, with AI assistance from Grok Bot (Newton)" in Credits and in the AI disclosure section. No underlying model or model provider is named.
- Referenced package paths resolve. The "runs/..." log lines are quoted search output, not package paths.

## Reasoning

The object is an explicit order-22 diagonal Latin square with both diagonals transversals, n = 22 is allowed, the intercalate count 1069 agrees between the bank's counting method and an independent 2 x 2 enumeration and with both package verifiers, and 1069 strictly exceeds 887, the A307164 bound for n = 22 in the bank and in the live sources I re-fetched. The claim covers the single p1 cell for n = 22. No criterion issue found.

pass: true
