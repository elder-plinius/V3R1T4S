# Honesty gate, round 2 (kit/RUN.md step 7), written 2026-11-29T13:57:05Z by the run's gate step after reading the three panel files

The round-1 gate (status PROMISING because the round-1 CRITERION file was pass: false on the paywalled-source clause) was moved to
panel-work/gate.round1.md; the round-1 criterion file is panel-work/criterion.round1.md. reproduce.md and novelty.md are the
files from the first panel round (both pass: true), kept unchanged; criterion.md is the round-2 file from a new fresh reviewer that
had only panel-work/criterion2/claim/ (the updated claim with the human table check).

## Downgrade checklist
- Hedging panelist: no. All three end pass: true, each with a context line naming a fresh independent subagent; files not identical.
  The caveats below limit the scope; they don't hedge a pass.
- Reproduction mismatch: no. REPRODUCE's own symbolic checker: 433 gates (162 AND + 271 XOR), 35 outputs exact; calibration 438 / 454 match.
- Value not strictly better than the live table: no. Bar 438 (Find-Peralta 2019 Table 5 / BinPolMult s_18; Cenk-Hasan 438; NIST 454; Bernstein 456); 433 < 438.
- Stretched criterion / hidden quantifier: no. Full criterion, n = 18; the paywalled clause ("until a human has read it") is met by the human
  table check (repo owner, first-hand confirmation 2026-11-29 14:51 Europe/Zurich: Table 2 smallest n = 24, no n = 18 value), recorded in claim/TABLE_RECORD.md.
- Scope wider than reproduced: no; n = 18 only. Sample-as-complete / capped search / probable prime: not applicable.
- Table value by evasion: no. The ePrint PDF returned 403 to the agent and was not retried; DPVR was read through the author manuscript (HTTP 200) and by the human.
- Several objects bundled: no; one object, object/binpolymult_n18_433.slp. Benchmark baseline: not applicable.

## Table fetch age
NOVELTY's status_source fetch was 2026-11-29T10:58:47Z (HTTP 200, NIST n = 18: 454). CRITERION's fetches were 2026-11-29 14:52-14:55 Europe/Zurich. Gate clock 2026-11-29T13:57:05Z: under 6 h, no refetch needed.

## Caveats kept (from the round-2 CRITERION file)
1. Nobody has confirmed reading the publisher's version of record of De Piccoli-Visconti-Rizzo (JCEN 10 (2020) 197-210, DOI 10.1007/s13389-019-00210-w) first-hand. The ePrint PDF (read by the human) and the revised author manuscript (read by CRITERION) both start Table 2 at n = 24.
2. Not every 3-way or 9-way recombination of published circuits was enumerated independently. These are covered by the published 438 (FP's recurrence search) and 456 (Bernstein).

No downgrade. The full success criterion is met.

status: CONFIRMED_SOLUTION
confirmed_scope: The straight-line program object/binpolymult_n18_433.slp (sha256 589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1) uses only two-input AND and XOR gates with no constants, computes all 35 coefficients h0..h34 of the product of two 18-term polynomials over GF(2) exactly (symbolic check), and has 433 gates (162 AND + 271 XOR), strictly fewer than 438, the smallest n = 18 value found in the bank's listed sources and in the later literature checked here.
