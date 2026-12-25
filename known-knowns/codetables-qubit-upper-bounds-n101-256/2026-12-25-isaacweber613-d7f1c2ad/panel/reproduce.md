# VERDICT (REPRODUCE skeptic)

context: subagent (fresh context, claim copy only)

Independent check written first from the stabilizer-LP definition, before opening `check/*.py`: quaternary MacWilliams `B_j = 2^-(n-k) sum_i K_j(i) A_i`, distance constraints `A_j = B_j` for `1 <= j < d`, `A_j <= B_j` for `j >= d`, normalization `A_0 = 1`, `sum A_i = 2^(n-k)`, and Rains shadow nonnegativity. Exact integer/rational arithmetic only.

- `object/cert_194_1_65_sh.json`: PASS. Dual value positive, 2478 digits; multipliers 64+2+65; all required columns <= 0 and all-column check max 0 (scaled 2^n, at column 62). Hashes and metadata valid.
- `object/cert_194_1_64_sh.json`: PASS. Dual value positive, 2612 digits; multipliers 63+2+64; all required columns <= 0 and all-column check max 0 (scaled 2^n, at column 70). Hashes and metadata valid.
- Author `check/check_cert.py` and `check/check2_recurrence.py` both exited 0 on both certificates with the exact expected VERIFIED/check2 lines. Recurrence and explicit-binKrawtchouk formulations agree with the independent checker.
- All four claimed sha256 values match: `data/qubit_table_full_n1-256.html`, `data/QECC_q4_n194_k1_claimtime.html` (`200 OK`, fetch date header present), and both certificate objects.
- Saved cell is `(38,65)` in the cell page and full table. Independent parse gives 33152 cells, n-range 1..256, matching `data/parsed_table.json` and author `parse_table.py` exactly.
- Closure at `(194,1)` is 65 from live table, 65 with the 68 `data/accepted_overrides.json` entries, and 65 with 68 accepted plus all 1355 Hexagon rows merged. Target is absent from both overrides and Hexagon direct rows. Author `propagate.py` agrees; target is not in its violation list.
- Negative controls rejected: `u_E1 + 1` made column 70 positive in `check_cert.py` and max column 1 in `check2_recurrence.py` (both exit 1); negating a `v_H` was rejected as a negative multiplier / assertion failure (exit 1).
- Determinism: repeated checker outputs, independent checker output, parsed tables, and closure files are byte-identical by sha256 across runs.

Bound logic holds. Infeasibility at literal live upper bound `d = 65` lowers the upper bound by at least 1; infeasibility at `d = 64` proves no code exists for any `d >= 64`, hence upper bound at most 63. Live closure 65 shows 63 is not implied by standard propagation. The reported LP feasibility at `d = 63` is summary-only with no saved witness, but it is not needed for the proved upper bound <= 63. Prior PR/claim counts are not independently checkable from this bundle and do not affect the mathematical verdict.

pass: true
