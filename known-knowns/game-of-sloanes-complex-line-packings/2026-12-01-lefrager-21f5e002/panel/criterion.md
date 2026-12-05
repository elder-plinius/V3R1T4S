# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 25)

context: claude-code Agent subagent

## What was judged

Claim (`CLAIM.md`): the 25 unit vectors in C^4 of `object/4x25_lfrg.txt` have coherence 0.5664639832..., at least
1e-8 below the live Game of Sloanes table value for (4, 25) and below every published packing for that cell.
Judged against the full success criterion quoted verbatim in `CLAIM.md` (not a partial win).

## Own check, written from the definition

Own program (mpmath, `mp.dps = 40`, as the criterion names): read the 200 numbers of the file, first 100 real parts
then 100 imaginary parts, 4 consecutive numbers per vector; normalise each vector; mu = max_{j<k} |<phi_j, phi_k>|.

- mu = 0.566463983204005118017303220142 (worst pair 0-based (6, 12)); 136 pairs within 1e-8 of mu. Agrees with
  `verify-it-yourself/RECEIPTS.md` on every printed digit.
- Coordinates as written: 18 to 20 significant digits each (criterion: >= 16). The values are float64 numbers
  printed in decimal; the extra digits carry no extra precision, but the criterion's digit rule is met as worded.
- File layout: 200 numbers, one per line, real parts vector by vector then imaginary parts, the table's format.
- `sha256sum -c SHA256SUMS`: all files match.

## Clause-by-clause, read literally

| clause | evidence | met |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7, a (d, n) row of the live table | d = 4, n = 25, row present (README line 208) | yes |
| table re-fetched live immediately before claiming | package fetch 2026-12-01T20:08:52Z; my own single honest request at 2026-12-01T20:36:50Z, HTTP 200, same sha256 `699dbe71...0502d`, same row | yes |
| mu computed in mpmath at 40 digits after normalising | own mpmath run above | yes |
| strictly lower than Best Coherence 0.56649311 by >= 1e-8 | 0.56649311 - mu = 2.9127e-05 | yes |
| row not marked provably optimal | notes cell empty (no circle, no triangle mark); n = 25 > d^2, not a SIC row | yes |
| mu >= listed lower bound 0.53452248 | mu - LB = 0.03194 | yes |
| vectors given to >= 16 significant digits, repository format | 18-20 digits, real-then-imaginary layout | yes |

No hidden quantifier fails: the criterion is about one row, one explicit object and a deterministic statistic.
Null model: not applicable as a statistical test (explicit object, deterministic checker against a table value);
the relevant control is the subsumption check below.

## Subsumption (is this a genuine, non-subsumed win?)

- The object is a refinement of a published but unmerged packing, `4x25_owhs.txt` (owhs, open pull request #18 of
  gnikylime/GameofSloanes). I fetched that file once at about 2026-12-01T20:36:50Z (URL as given in `README.md`,
  HTTP 200, sha256 `2ffe8273...2ad7ab`, matching the package) and
  computed its mu with the same program: 0.566465169093569783105018094889. That file alone already beats the table
  row by 2.794e-05, so most of the margin over the table (2.794e-05 of 2.913e-05) belongs to owhs, not to this claim.
- This object is lower than `4x25_owhs.txt` by 1.1859e-06, which is above the table's stated resolution and
  acceptance threshold of 1e-8 ("better coherence (to at least the eighth decimal point)"). So it is not tied with,
  and not subsumed by, the best published object I could check.
- The package names its seed, credits owhs, and does not claim optimality. Its control (plain re-polish of the owhs
  file reaching 0.5664663115) is contributor text that I did not rerun; whether the gain beats what simple edits of
  the seed give is NOVELTY's question. I found nothing here that turns the 1.19e-06 gain into a tie.
- The claim's clause "below every published packing for that cell" is not confirmed here: only the table file and
  `4x25_owhs.txt` were checked. A sweep of other prior art (other open pull requests, papers) is NOVELTY's job, and
  `confirmed_scope` leaves this clause out.
- Wording to keep: the win against the criterion is real, but the honest headline is "1.19e-06 below the best
  published (4, 25) packing, an open pull request by owhs, which it refines", not "2.9e-05 below the record" alone.

## confirmed_scope

confirmed_scope: The 25 vectors of `object/4x25_lfrg.txt` (float64 coordinates, normalised) have coherence 0.5664639832040051, computed with mpmath (40-digit working precision) from the file's decimal strings, which is 2.91e-05 below the live Game of Sloanes Best Coherence 0.56649311 for (4, 25) (table re-read 2026-12-01T20:36:50Z, row not marked optimal, above the lower bound 0.53452248) and 1.19e-06 below the open-pull-request packing `4x25_owhs.txt` by owhs from which it was refined; no optimality is shown.

pass: true
