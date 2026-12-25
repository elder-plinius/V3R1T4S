# CRITERION verdict: latin-max-intercalates, main criterion, cell n = 22 (OEIS A092237)
context: subagent (fresh executor context started for the CRITERION role only; read the claim package, kit/RULES.md, kit/check_run.py, kit/RUN.md, kit/SUBMIT.md, the bank record table, and public OEIS pages; did not read other panel files)
verdict_utc: 2026-12-25T12:41:51Z
role: CRITERION
verdict: PASS

confirmed_scope: object/square_n22_1551.txt is a Latin square of order 22 with 1,551 intercalates (2 x 2 Latin subsquares), which is strictly greater than 1,497, the largest lower bound listed for n = 22 in OEIS A092237 (comments and the proving lists a092237_2.txt and a092237_3.txt) and OEIS A307164 (comments and the proving list a307164_5.txt), as re-fetched on 2026-12-25 at 12:40:51Z-12:41:02Z.

## 1. Allowed range and definition

- Bank entry latin-max-intercalates: success needs an explicit Latin square of order n, 10 <= n <= 28, n not 15 or 16, with strictly more intercalates than the largest bound listed for that n in A092237 (comments and proving-list headers) and A307164 (comments and proving-list headers). n = 22 is in range and is not excluded.
- object/square_n22_1551.txt: 22 rows of 22 entries, symbols 0..21. My own checker (scratch folder, written from the bank definition, not from the package verifiers) confirms every row and every column is a permutation of 0..21, so the square is Latin. sha256 15693978a2ede572a9c6adcc7767facf5268fbab76c08d7a61753862020e9d4b, matching INDEX.csv and README.md.
- Intercalate definition: OEIS A092237 says "An intercalate is a 2 X 2 subsquare of a Latin square." My checker counted two ways: the bank's method (for each row pair r < r' and column c, c' the column of row r' holding L[r][c]; count when L[r'][c] = L[r][c'] and c < c') and exhaustive enumeration of 2 x 2 subarrays on row pairs and column pairs with equal swapped diagonals and distinct symbols. Both give 1551 for the object, 1497 for how-we-built-it/controls/baseline_a092237_n22_1497.txt and 1515 for how-we-built-it/controls/start_n22_1515_from_a3_n23.txt. The definitions agree.
- The object is not diagonal (neither diagonal is a transversal), which is irrelevant for the main criterion.

## 2. Rule 4: one object / table cell per claim

- INDEX.csv has one data row: cell "A092237 n=22 (maximum intercalates in a Latin square of order 22)", value 1551, table_value 1497, file object/square_n22_1551.txt.
- README.md "## Not claimed" says the p1 diagonal result (1,069 against 887) is a separate claim in its own package, and claims no other order. The package holds one object. No bundling found.

## 3. Strict improvement over the bank bar and the live record

- Bank (2026-10-30) value for n = 22: a(22) >= 1497; A307164 n = 22: 887.
- My live re-fetch, one plain curl GET each with User-Agent "V3R1T4S-criterion-skeptic", no retries, all HTTP 200:
  - https://oeis.org/A092237 at 2026-12-25T12:40:51Z: comment "a(22) >= 1497". Page bytes differ from the package snapshot only in the per-request Cloudflare script token; the text content is identical. last-modified Fri, 25 Dec 2026 04:26:43 GMT.
  - https://oeis.org/history?seq=A092237 at 2026-12-25T12:41:02Z: newest revision "#75 by Sean A. Irvine at Thu Dec 24 23:26:43 EST 2026", same as the snapshot. (The snapshot's URL form /A092237/history returns 404 today; the history content is the same.)
  - https://oeis.org/A092237/a092237_3.txt at 2026-12-25T12:40:51Z: sha256 012160866db1a08a0f4f404e12b37638accf897e57137b5c3fa51e29d70122c5, identical to the snapshot; "n=22, a(22)>=1497". The posted square is byte-identical (ignoring trailing spaces) to the package baseline, which I recount as 1497.
  - https://oeis.org/A092237/a092237_2.txt at 2026-12-25T12:40:52Z: sha256 8ba511ee48a02234ce897aa943d57a69cf89be5f97e7d7d498ea9ccedec1818b, identical; "n=22, a(22)>=1497".
  - https://oeis.org/A307164 at 2026-12-25T12:40:52Z: comment "a(22) >= 887"; content identical to the snapshot apart from the Cloudflare token.
  - https://oeis.org/A307164/a307164_5.txt at 2026-12-25T12:40:52Z: sha256 b21fbe9c534737beef61a8cc558699253f1f883221c9ea8c82f70807b51716ff, identical; "n=22, a(22)>=887".
  - https://oeis.org/history?seq=A307164 at 2026-12-25T12:41:02Z: newest revision #74, Oct 10 2025.
- Largest listed bound for n = 22: 1497. 1551 > 1497, strictly, by 54. 1551 is below the proven even-order bound 22^2*21/4 = 2541.

## 4. Package checks, scope, leaks, disclosure

- sha256sum -c SHA256SUMS: all 16 listed files OK.
- On a scratch copy, sh verify-it-yourself/run_checks.sh exited 0, last line PASS, and its output matches verify-it-yourself/RECEIPTS.md line for line, including the negative controls (row swap, single-cell corruption, baseline 1497, object against 1551), each rejected with exit 1.
- how-we-built-it/code/reduce_prolongation.py run on the live a092237_3.txt rebuilds how-we-built-it/controls/start_n22_1515_from_a3_n23.txt byte-identically (1515 intercalates).
- Language: no "solved", "cracked", "first ever", "breakthrough" or "world record". README.md says "single-context, unpanelled" and claims no confirmed status.
- Leak scan: no absolute user or home paths, workspace paths, emails, tokens or personal names found.
- AI disclosure: README.md credits "jawfish5-gif, with AI assistance from Grok Bot (Newton)" in Credits and in the AI disclosure section. No underlying model or model provider is named.
- Referenced package paths resolve. The log line "runs/n22_push_best.txt" is quoted search output, not a package path.

## 5. Issue found (documentation, not a criterion failure)

- how-we-built-it/BUILD.md says "object/square_n22_1551.txt is byte-identical to that run's best square", referring to the logged file runs/n22_push_best.txt. The workspace file runs/n22_push_best.txt (outside this package, modified 05:11 local time, before the object at 05:28) is not byte-identical to the object: it is the same Latin square with rows 16 and 22 (1-based) exchanged, and it also has 1551 intercalates. Swapping rows keeps the square Latin and keeps the intercalate count, so the claim's value is unaffected, but the "byte-identical" wording is inaccurate unless some other copy of the run output is meant. Recommend correcting that sentence before submission. It does not widen or weaken the confirmed scope.

## Reasoning

The object is an explicit order-22 Latin square, n = 22 is allowed, the intercalate count 1551 agrees between the bank's counting method and an independent 2 x 2 enumeration and with both package verifiers, and 1551 strictly exceeds 1497, the largest bound listed for n = 22 in the bank and in the live OEIS sources I re-fetched. The claim covers one cell only. The documentation issue above does not affect the criterion.

pass: true
