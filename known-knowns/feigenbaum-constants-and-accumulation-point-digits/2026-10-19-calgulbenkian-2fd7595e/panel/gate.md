# Honesty gate (feigenbaum-constants-and-accumulation-point-digits)

status: CONFIRMED_PARTIAL
confirmed_scope: The coefficient file defines a quartic (z=4) Feigenbaum fixed point and its dominant eigenfunction satisfying the defining equations to about 1e-1092 and 1e-1100 at 31 points, with alpha_4 = -1.6903029714... and delta_4 = 7.2846862170... agreeing between 1070 and 1100 coefficients to 1085 and 1084 decimals by the gap count floor(-log10 |difference|) and on their first 1085 and 1082 decimals by the shared-prefix count (not proven correct to that many digits), exceeding the 49 digits shown in the A195102 data field on 2026-10-19 and the 331 and 325 proven digits of Thurlby.

## Gate notes
- Objects: 7 files under object/ (sha256 of each in the package folder's INDEX.csv and SHA256SUMS).
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- The digit count is agreement between two resolutions of the same method plus residuals of the defining equations at high precision; it is not a rigorous error bound.
- Edited 2026-12-21 at the maintainer's request on the pull request: the confirmed_scope sentence was changed, identically here, in panel/criterion.md and in README.md, so it is no longer word for word the sentence the criterion skeptic wrote. It now names the metric of each agreement count (gap count floor(-log10 |difference|): 1085 and 1084; shared-prefix count: 1085 and 1082) and dates the 49-digit OEIS observation to 2026-10-19 (dated note in the criterion report). A current comparison with the table linked from A195102 (5000 terms of |alpha_4|, fetched 2026-12-21) is in README.md and the-record-we-beat/. In the sentence, the count 1082, the two metric names and the date are new; no measured value changed. The object files, the stored values, the checks and the verdicts are unchanged.
