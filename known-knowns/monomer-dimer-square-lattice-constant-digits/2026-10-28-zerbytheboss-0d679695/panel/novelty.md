# Novelty Skeptic Report — `monomer-dimer-square-lattice-constant-digits`

context: fresh-novelty-audit-pr818-2026-12-30
target_id: monomer-dimer-square-lattice-constant-digits
review_utc: 2026-12-30T01:05:00Z

## Novelty & Literature Audit

1. **Live Status Verification**:
   - Status Source URL: `https://arxiv.org/abs/cond-mat/0610690` (Yong Kong, "Monomer-dimer model in two-dimensional rectangular lattices with fixed dimer density", Phys. Rev. E 74, 061102 (2006)).
   - Canonical Page SHA-256: `659761126d73677acc5e3438fb259d51c64588da12c172f9f00f202acaf04b7c` (HTTP 200).
   - Related OEIS Sequence: `https://oeis.org/A028420` (Number of matchings in $n \times n$ grid).
   - Published Literature Records:
     - Baxter (1968): Heuristic $e^{h_2} \approx 1.940215351$ (9 digits).
     - Shmuel Friedland and Uri Peled (Adv. Appl. Math. 2005, arXiv:math/0402009): Rigorous 8 decimals ($0.66279897$).
     - Yong Kong (2006): $h_2 = 0.662798972834$ with bracket $[0.662798972831, 0.662798972845]$ ("11 correct digits").
     - Paolo Butera, Paul Federbush, Marco Pernici (2013, arXiv:1305.7028): Series estimate $0.662798972(1)$.
     - Steven Finch errata (2020-2024): Quotes $0.66279897\dots$.
     - OEIS search: No entry exists for the decimal digits of $h_2$.

2. **Verified Advance**:
   - This submission establishes $D = 28$ verified fractional digits on the frozen object file (`h2 = 0.6627989728337459151551962343`, `kappa = 1.9402153514832679617073980181`), supported by two independent converged methods agreeing on 33+ fractional digits (`h2 = 0.66279897283374591515519623439772556...`).
   - This exceeds the 20-decimal target bar and extends Kong's 2006 11-12 decimal estimate by 16-17 net-new digits.
   - The separate rigorous width-15/16 Collatz-Wielandt enclosure $[0.6627989727893191, 0.6627989728449089]$ (9 shared decimal places) is reported transparently as a sanity bracket and does not claim partial win `p1`.

3. **Repository & Conflict Check**:
   - Inspected `TROPHY_CASE.md` and `known-knowns/`: no competing package exists for `monomer-dimer-square-lattice-constant-digits`.

4. **Verdict**:
   - The numerical advance ($D = 28 \ge 20$ verified fractional digits on the frozen object, backed by 33+ converged dual-method digits) is genuinely novel beyond Kong (2006).

pass: true
