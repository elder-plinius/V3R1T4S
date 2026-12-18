# minimum-broadcast-graphs-23-25: a 33-edge broadcast graph on 23 vertices

## What

A simple graph on 23 vertices with 33 edges, with an explicit five-round telephone-model broadcast schedule from each of its 23 vertices, giving B(23) <= 33, strictly below the best published upper bound 34; with the published lower bound B(23) >= 33 (Lü and Zhang 2000) this gives B(23) = 33.

The object is `object/bcast_n23_e33.json`: `n`, `rounds`, the 33 `edges` (vertices 0 to 22) and, for every source
0 to 22, a schedule of five rounds, each a list of calls `[caller, callee]`. Degree sequence 2^10 3^7 4^5 5^1.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. It takes under a second on a laptop (Python 3 standard library only).

## Compared to

| table | cell | value | URL | fetched (UTC) |
| --- | --- | --- | --- | --- |
| Fakharan, PhD thesis, Concordia University 2025, Section 1.3, printed p. 20 | B(23) | 33 or 34 (best upper bound 34) | https://spectrum.library.concordia.ca/id/eprint/996508/ | 2026-12-03T03:28:07Z |
| OEIS A007192 | n = 23 | no term (data ends at n = 22; comments credit n = 20-23 to Mahéo and Saclé) | https://oeis.org/A007192 | 2026-12-15T08:29:30Z |

Details, hashes and the extracted cells are in `the-record-we-beat/record.md`. Because B(23) >= 33 is published, a
published object or composition of published objects with 33 edges would already have settled B(23), which the
thesis lists as open; this object is not such a composition.

## Not claimed

- Only the upper bound B(23) <= 33 is established here. The lower bound B(23) >= 33 is the published result of
  Lü and Zhang (2000) and is not re-proved in this package.
- Nothing about uniqueness: other 33-edge broadcast graphs on 23 vertices may exist.
- Nothing about n = 24 or n = 25 in this package.
- The object is not a composition of published objects; it was found by a SAT solver.

## Credits

- Lü Changhong and Zhang Kemin, "The broadcast function value B(23) is 33 or 34", Acta Mathematicae Applicatae
  Sinica (English Series) 16 (2000) 329-331, https://doi.org/10.1007/BF02679898 (lower bound, previous upper bound).
- S. Mitchell and S. Hedetniemi, "A census of minimum broadcast graphs", Journal of Combinatorics, Information &
  System Sciences 5 (1980) 141-151 (cited by Fakharan, together with Lü and Zhang, for B(23) in {33, 34}).
- M. Mahéo and J.-F. Saclé, "Some minimum broadcast graphs", Discrete Applied Mathematics 53 (1994) 275-285
  (credited by OEIS A007192 for n = 20-23; its abstract says it improves the upper bound of B(23), so it is the
  likely source of B(23) <= 34).
- M. Fakharan, PhD thesis, Concordia University 2025, https://spectrum.library.concordia.ca/id/eprint/996508/ (the table).
- A. Farley, S. Hedetniemi, S. Mitchell and A. Proskurowski, "Minimum broadcast graphs", Discrete Mathematics 25
  (1979) 189-193, https://doi.org/10.1016/0012-365X(79)90022-0 (definition).
- CaDiCaL (https://github.com/arminbiere/cadical) and PySAT (https://pysathq.github.io) were used in the search.
- The work was done by AI systems, Codex (OpenAI) and Claude (Anthropic), at the request of the person behind the pseudonym tenxnet, who did
  not take part in the mathematics.
- The author thanks OpenAI for providing access to Codex through the ChatGPT for Academic Researchers program.
