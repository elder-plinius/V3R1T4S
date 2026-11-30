context: fresh isolated subagent invocation with no prior conversation context
# Criterion review: Game of Sloanes (4, 44), object/4x44_new.txt

Reviewer role: CRITERION and verifier. All numbers below were recomputed independently (mpmath at 50 digits,
numpy for the structure checks) and do not rely on the package's own checker.

## Live table (re-fetched 2026-11-30T22:22:13Z)

- `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md`: HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (identical to the package snapshot).
- Row, line 227, verbatim: `<tr><td>4</td><td>44</td><td>0.63028266</td><td>0.58309519</td><td>hlc</td>...<td></td></tr>`.
  Best Coherence 0.63028266, lower bound 0.58309519, creator hlc, notes cell empty (no provably-optimal circle,
  no conjectured-optimal triangle).
- Upstream `4x44_hlc.txt` re-downloaded: sha256 `f8d096470b95f9eb4e919538c2415ca285c3be479735a7b1d5916a967b6ec2a9` (matches package).

## Clause-by-clause

| Clause | Result |
|---|---|
| n unit vectors in C^d, 3 <= d <= 7, a live (d,n) row | d = 4, n = 44; 352 numbers = 2*4*44; row exists live. OK |
| mu in mpmath >= 40 digits after normalising | mu = 0.630282611276761939288610794590016924270898303 (mpmath, 50 dps, each vector normalised; max pre-normalisation deviation 2.0e-16). Worst pair (30, 43), 0-based. OK |
| Strictly lower than 0.63028266 by >= 1e-8 | 0.63028266 - mu = 4.87232380607e-8 >= 1e-8. OK |
| Row not marked provably optimal | Notes cell empty. OK |
| mu >= listed lower bound 0.58309519 | Yes. OK |
| >= 16 significant digits | Every coordinate has 18-21 significant digits (histogram: 18:1, 19:2, 20:31, 21:318). OK |
| Repository format, real parts vector-by-vector then imaginary parts | Yes, one number per line, plain decimal. OK |

Layout check (pitfall "d-major"): reading the same file d-major gives mu = 0.941966820197041..., (14, 40), so the
layout matters; only the vector-by-vector reading gives the claimed value. The upstream hlc file read vector-by-vector
gives 0.630282655955502610389768419050351557203 (the expected record value); read d-major it gives 0.95898647...,
which confirms vector-by-vector is the repository's layout and that the package uses it.

Comparison with the upstream record file: hlc mu - new mu = 4.4679e-8. The new packing is not a unitary copy of
the record (different coherence). Both have 250 active pairs (gap to the 251st overlap: 3.2e-6 for the new file,
9.2e-5 for hlc) and their sorted contact-degree sequences differ, as HOW_WE_FOUND_IT.md states.

## Package checker (verify-it-yourself/check_submission.py, run_checks.sh)

- Written from the definition: reads all tokens, real half then imaginary half, d consecutive numbers per vector;
  normalises every vector; computes |<phi_j, phi_k>| with Re/Im formulas that are correct; decimal.Decimal at 80
  digits; checks count, finiteness, digits, margin >= 1e-8 and lower bound; optional sha256.
- `sh verify-it-yourself/run_checks.sh`: exit 0, output identical to RECEIPTS.md (mu, worst pair, 250 tied,
  4.872324e-8, tampered copy rejected, PASS), 0.12 s.
- Its 60-digit mu agrees with my mpmath value: recomputed at 90 dps, mu = 0.63028261127676193928861079459001692427089830262163007660350358...,
  which rounds at 60 digits to exactly the string in README.md and RECEIPTS.md (...603504); the hlc value
  (...9347975946...) likewise rounds to the stated ...934797595. 60 digits confirmed for both.
- Negative tests I ran on temporary copies (not in the package): a d-major transposed copy of the object gives
  mu = 0.97203... and the checker exits 1 (FAIL); a copy with vector 0 scaled by 2 (unnormalised, max norm
  deviation 1.0) gives the same mu and the checker exits 0 (PASS), showing normalisation really happens.
- A float64 (numpy) reading of the file gives mu = 0.630282611276762, the same to 15 digits, so a float64 reader
  such as the maintainers' Matlab tool sees the same 4.87e-8 margin; it is not a precision artifact.

Minor weaknesses (none affects this object):
1. `sigdigits` counts trailing zeros, so a low-precision value padded with zeros (e.g. `0.500000000000000000`)
   would pass the >= 16 digits check. The object has no such padding problem (values are float64 printed with %.21g).
2. The tamper test is a single +0.05 change to one coordinate; it shows the checker is not constant-PASS but is a
   weak negative test.
3. Table value and lower bound are hard-coded defaults from the snapshot; the checker cannot detect a later table
   change (inherent; the live row was re-fetched above and is unchanged).
4. A zero vector would crash with a Python exception rather than print FAIL (still a non-zero exit). Cosmetic.

## Package text audit

- README.md, INDEX.csv, RECEIPTS.md, the-record-we-beat/: every number (mu, 4.87e-8, 4.47e-8, hlc mu, 250 pairs,
  worst pair, sha256 of object 01ebde4c..., snapshot sha256, upstream sha256, lower bound) matches my computation.
  INDEX.csv value 0.6302826112767619 is mu rounded to 16 digits: consistent.
- "60 correct digits" is explicitly qualified as the coherence of the decimal strings, and README says the
  coordinates are float64 values; not an overclaim. "at least 18 significant digits" is correct.
- Not claimed optimal or global; margin described honestly as small. No overclaiming found.
- HOW_WE_FOUND_IT.md (search statistics: 24,000 starts, 240 perturbations, 960 re-finds) is labelled
  "Contributor text, unverified"; I did not verify it.
- reproduce.sh (about a minute, OpenMP build) was not run in this review to keep CPU use modest; its rebuild claim
  is unverified here. It does not affect the claim, which rests on the object file.
- The open-PR checks in live_table_snapshot.txt (10 upstream PRs, 31 in this repository) were not re-done here.
- Privacy: grep over every package file for absolute paths (home folders, temporary folders, macOS and Windows user folders, root, tilde paths), local usernames,
  e-mail addresses, tokens and API keys found nothing. Only the contributor handle `lefrager` appears, which is the intended public credit.

## Verdict

All clauses of the success criterion hold on my independent 50-digit computation against the live row
(margin 4.87e-8 vs 1e-8 required, mu above lower bound 0.58309519, row not marked optimal, 18+ significant digits,
correct layout). Problems found are minor checker weaknesses and unverified narrative/reproduction claims, none
of which affects the result. The criterion's "re-fetched live immediately before claiming" holds as of
2026-11-30T22:22Z; the submitter should re-fetch the row once more at PR time.

pass: true
