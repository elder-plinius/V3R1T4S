# Quartic (z = 4) Feigenbaum constants alpha_4 and delta_4: two resolutions sharing their first 1085 and 1082 decimals

## What

The coefficient file defines a quartic (z=4) Feigenbaum fixed point and its dominant eigenfunction satisfying the defining equations to about 1e-1092 and 1e-1100 at 31 points, with alpha_4 = -1.6903029714... and delta_4 = 7.2846862170... agreeing between 1070 and 1100 coefficients to 1085 and 1084 decimals by the gap count floor(-log10 |difference|) and on their first 1085 and 1082 decimals by the shared-prefix count (not proven correct to that many digits), exceeding the 49 digits shown in the A195102 data field on 2026-10-19 and the 331 and 325 proven digits of Thurlby.

## Check it yourself

From this package folder, run:

```sh
sh verify-it-yourself/run_checks.sh
```

- **Requirements**: `python3` 3.8 or later, standard library only.
- **Rough laptop time**: about one to two minutes (decimal arithmetic at 1300 digits).
- **Expected last line**: `ALL CHECKS PASS`

## Compared to

| Source | Cell | Value | URL | UTC fetch time |
|---|---|---|---|---|
| OEIS A195102 (decimal expansion of the reduction parameter for the biquadratic solution of the Feigenbaum-Cvitanovic equation), as observed on 2026-10-19 | data field | 49 digits of alpha_4 = 1.6903029714052448533437801503241613482282780597095619666824... (leading digits) | https://oeis.org/search?q=id:A195102&fmt=json | 2026-10-19T05:37:36Z (HTTP 200, novelty skeptic; an earlier fetch at 04:47:07Z gave the same sha256) |
| OEIS A195102, the table linked from the entry ("William Toner, Table of n, a(n) for n = 1..5000"): current comparison | terms 1 to 5000 of the magnitude of alpha_4 (a(1) is the integer part) | 5000 terms, more than this package carries for alpha_4 (1101 digits stored per resolution). The stored N1 and N2 values match its first 1086 and 1101 terms, counting the integer part; 1101 is every digit that N2 stores. The table has nothing for delta_4. | https://oeis.org/A195102/b195102.txt | 2026-12-21T15:49:25Z (HTTP 200, sha256 f6a1d6d630fd294555fd763a6dbc79128e770bb321d3b117de8c193b35fbb353) |
| Thurlby, PhD thesis, University of Portsmouth, 2021, Table 4.6 (page 86) | alpha_4 and delta_4 | 331 digits of alpha_4 and 325 digits of delta_4, proven correct (truncation degree N = 640) | https://pure.port.ac.uk/ws/portalfiles/portal/43264172/Thesis_Final_Judi_Thurlby_September_2021.pdf | 2026-10-19T04:50:22Z (HTTP 200, triage fetch; not refetched by the panel) |
| OEIS search for further biquadratic Feigenbaum sequences | delta_4 | no sequence for delta_4; the only hit is A195102 | https://oeis.org/search?q=Feigenbaum+biquadratic&fmt=json | 2026-10-19T05:39:34Z (HTTP 200) |
| arXiv 2409.20457 (validated Chebyshev enclosures of renormalization fixed points) | quartic eigenvalue | about 41 digits (7.28468621707334336430893056799555306947804 plus or minus 1e-41), in the novelty report's reading; it agrees with the first 41 digits here | https://arxiv.org/pdf/2409.20457v2 | 2026-10-19T05:39:13Z (HTTP 200) |
| V3R1T4S `TROPHY_CASE.md`, known-knowns, pull requests | z = 4 Feigenbaum | no entry; no folder; no pull request mentions Feigenbaum | https://github.com/elder-plinius/V3R1T4S | 2026-10-19T05:37:22Z (HTTP 200) |

This package: alpha_4 = -1.6903029714052448533437801503241613482282780597095619666824... and delta_4 = 7.2846862170733433643089305679955530694780466197997906590721..., at two resolutions (1070 and 1100 coefficients). The agreement of the two stored values is counted under two named metrics, and the checker tests both. Shared-prefix count (the number of leading decimal places, after the decimal point, that are digit for digit the same): 1085 for alpha_4 and 1082 for delta_4; the first differing decimals are the 1086th and the 1083rd. Gap count (floor(-log10 |difference|)): 1085 for alpha_4 and 1084 for delta_4. The two delta_4 values are equal when rounded to 1084 decimals and differ when rounded to 1085; the two alpha_4 values are equal when rounded to 1085 decimals and differ when rounded to 1086. The values that the checker recomputes from the coefficients give the same counts. The panel's 1085 and 1084 equal the gap counts; the 1085 and 1082 stated in the object equal the shared-prefix counts. Every count is above the 1000 decimals of the p2 cell.

OEIS A195102 at two dates. On 2026-10-19 (fetches at 04:47:07Z and 05:37:36Z) the data field of the entry showed 49 digits; the comparison in the panel reports is with those 49 digits. On 2026-12-21 (fetches at 15:49:25Z and 15:49:38Z, HTTP 200) the data field shows 87 digits and the entry links a table of 5000 terms, "William Toner, Table of n, a(n) for n = 1..5000"; the entry record gives revision 24, the extension line `More terms from _William Toner_, Oct 19 2026` and the time 2026-10-19T11:59:38-04:00, which is about ten hours after the two fetches of 2026-10-19. The table lists more digits of |alpha_4| than this package carries. The stored N1 and N2 values match its first 1086 and 1101 terms, counting the integer part; N2 stores 1101 digits, so every stored digit matches. The values that the checker recomputes from the coefficients match its first 1086 (N1) and 1100 (N2) terms. So for |alpha_4| this package now agrees with a longer public table and does not exceed it. The table does not cover delta_4. The first 1200 terms of the table are saved in `the-record-we-beat/`, and the checker counts the matched terms and tests the counts.

Snapshot metadata with HTTP status and page sha256: `the-record-we-beat/README.md`. The panel's novelty report is `panel/novelty.md`.

## Not claimed

- The digits are not proven. The count is the agreement between two resolutions of the same method, together with residuals of the defining equations at 31 points in decimal arithmetic at 1300 digits (about 1e-1092 and 1e-1100). It is a numerical result, not a rigorous error bound; the step from small residuals to a number of correct decimals is an argument, not a theorem. Thurlby's 331 and 325 digits are proven; ours are not, so the comparison is of agreeing digits against proven digits.
- More digits of alpha_4 than OEIS lists are not claimed. On 2026-10-19 the A195102 data field showed 49 digits. The table linked from the entry, fetched on 2026-12-21, lists 5000 terms; the stored alpha_4 values agree with its first 1086 (N1) and 1101 (N2) terms, and neither stores more than 1101 digits. That table does not cover delta_4.
- Partial win p2 only (the quartic constants to at least 1000 decimals with two resolutions agreeing). The target's main criterion, more than 10,022 decimals of the quadratic Feigenbaum constants (Molteni 2016), is not claimed, and nothing is claimed for the accumulation points of the logistic or quadratic maps (the p1 cell).
- The checker verifies that the second function is an eigenfunction of the linearized renormalization operator with eigenvalue delta_4. That delta_4 is the dominant (unstable) eigenvalue rests on the panel's double-precision spectrum of the operator built from the file (leading eigenvalue 7.2847, the next ones 1, 0.29 and 0.26 in magnitude) and on agreement with Thurlby's digits; it is not proven here.
- The defining equations were written by the builder from the standard setting. They reproduce the 49 digits that the OEIS A195102 data field showed on 2026-10-19 and all printed digits of Thurlby's table; the panel recovered the file's convention independently and checked the fixed-point equation at 60 digits.
- The sign convention: with g(x) = alpha g(g(x / alpha)), alpha_4 is negative (-1.6903...); the object prints the magnitude, as OEIS does.
- Literature: only OEIS, Thurlby's thesis and an arXiv search were looked at, on 2026-10-19. The older work on the quartic case that OEIS cites was not read; nothing found on that date carried more than about 330 digits. The OEIS table fetched on 2026-12-21 carries 5000 digits of alpha_4 (see Compared to). Other newer sources could exist.
- Not peer reviewed. It was checked by a three-skeptic panel (`panel/`) and by the standalone checker shipped here.

## Credits

- **Judi Thurlby**, PhD thesis, University of Portsmouth, 2021, Table 4.6 (page 86), https://pure.port.ac.uk/ws/portalfiles/portal/43264172/Thesis_Final_Judi_Thurlby_September_2021.pdf: the proven digits of alpha_4 and delta_4 compared against; the checker compares every printed digit of the table with its own computation.
- **OEIS A195102**, https://oeis.org/A195102: the 49-digit expansion compared against on 2026-10-19, and the table linked from the entry, "William Toner, Table of n, a(n) for n = 1..5000" (https://oeis.org/A195102/b195102.txt), compared against on 2026-12-21; its first 1200 terms are saved in `the-record-we-beat/` (the entry's other contributors are not named here).
- **Andrea Molteni**, arXiv:1602.02357 (2016), https://arxiv.org/abs/1602.02357: according to the target's text, the Chebyshev collocation method with a Krylov eigensolver for the quadratic Feigenbaum fixed point; the same family of method (Chebyshev collocation of the fixed point and its eigenfunction) is used here for z = 4. The quadratic records are not claimed.
- arXiv 2409.20457 (validated enclosures of renormalization fixed points), https://arxiv.org/abs/2409.20457: compared against (41 digits for the quartic eigenvalue, in the novelty report's reading).
- The Feigenbaum-Cvitanovic fixed-point equation, whose name OEIS uses.
- Software the search code uses: GNU MPFR and GMP (https://www.mpfr.org/), gmpy2, numpy and scipy.
- Contributor credit: `calgulbenkian`. The solver was written by an AI search agent (Gemini) working for the contributor.
