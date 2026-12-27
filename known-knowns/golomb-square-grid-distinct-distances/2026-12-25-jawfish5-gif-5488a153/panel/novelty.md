context: fresh independent NOVELTY skeptic, started in its own new subagent context for this role only
skeptic: novelty
pass: true
cell: A193838(20) <= 32
checked: Friday Dec 25, 2026, about 11:34-11:39 AM MT (America/Denver)

## Verdict

pass: true. No public source found that beats or ties k = 32 for n = 20. The live best known upper bound for A193838(20) is still 33, so the claimed A193838(20) <= 32 is a strict improvement and is novel as of Dec 25, 2026.

Witness checked for identity only (novelty scope): object/A193838_20_k32.txt, SHA-256 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5.

## Live sources re-fetched (curl, Dec 25, 2026 ~11:34 MT)

- https://oeis.org/A193838 (HTTP 200) and internal format https://oeis.org/search?q=id:A193838&fmt=text: %I revision #87, May 30 2026 16:40:35. Comment "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49. These have been obtained from the results of the Al Zimmermann competition. - Dmitry Kamenetsky, Apr 23 2021". Position for a(20) in that list: 33. The later comment "Upper bounds for a(15) to a(18): 20, 22, 24, 27. - Fausto A. C. Cariboni, Jul 16 2022" covers only n = 15..18. Data lists exact terms for n = 1..14 only.
- https://oeis.org/history?seq=A193838 plus older pages (start=10, start=20): latest revision #87 (Sean A. Irvine, Sat May 30 16:40:35 EDT 2026) is a link-protocol change. Revisions #84-#86 (Sep 12, 2025) are a link replacement and status changes. The Cariboni bound comment was added at #81 (Jul 16, 2022). The Kamenetsky list with a(20) = 33 and a(21) = 36 was added at #66 (Apr 23, 2021). No revision changes the bound for n = 20.
- https://oeis.org/A271490 and https://oeis.org/search?q=id:A271490&fmt=text: inverse sequence, %I revision #59, Jul 13 2026 15:53:19. Data n = 1..17 only; no bound for this cell.
- https://oeis.org/history?seq=A271490 plus older page: latest #59 (Michael De Vlieger, Mon Jul 13 15:53:19 EDT 2026) is a status change; #55-#58 (May 30 and Jul 13, 2026) are a link change, a name typo fix and status changes. Last data change #51 (Cariboni, Jul 16, 2022, a(17)).
- https://www.erdosproblems.com/1208 (plus /history/1208 and the forum thread): last edited 20 December 2026. Discusses asymptotic F_d(n) and the Erdős-Guy lattice-grid problem; links OEIS A193838 and A271490; lists no finite-n table and no bound for n = 20. Forum comments concern asymptotic bounds only.
- https://azspcs.com/Contest/PointPacking/FinalReport (HTTP 200): best 20-point solution recomputed here. 20 points, bounding box x 0..29, y 0..32, grid side 33, 190 pairs, 190 distinct squared distances. Post-contest improvements listed only for 25 and 26 points.
- Related OEIS entries checked in internal format: A193839 (min max squared distance, n <= 13), A335232 (counts), A351700 (rectangle triangle, rows n = 1..16). None gives a bound for this cell.
- OEIS contributor histories for Fausto A. C. Cariboni, Dmitry Kamenetsky and Bert Dobbelaere (recent page each): no later edit to A193838 or A271490 bounds.

## Web searches

Web searches run for "A193838", "A271490", "Golomb square" "distinct distances", Point Packing / Al Zimmermann, Cariboni, Kamenetsky, Dobbelaere, GitHub, Zenodo-related and recent-year phrasings. Results pointed only to the OEIS pages and history, the AZsPCs report, the 7x7 Golomb square Puzzling StackExchange thread, small-n blog/solver pages (Oscar Cunningham, June 2020, about the n x n unique distancing puzzle), and fohn.app task 17.

- fohn.app task 17 "Distinct distances, 15 points" (public API api.fohn.app/api/tasks/17): concerns a(15) only, status open, 0 reports, no published result. Not relevant to n = 20.
- arXiv API: queries for A193838, "Golomb square", and "distinct distances" + lattice/grid returned only asymptotic papers (e.g. arXiv:2009.12450, arXiv:1306.0242), none with finite-n records for n = 20.
- GitHub repository search for "A193838": 0 repositories.
- Not completed before wrap-up: a Zenodo API query and a GitHub code search were started but aborted; DuckDuckGo returned a bot challenge and a Bing query returned unrelated results. The verdict rests on the live OEIS pages and histories, the AZsPCs report, Erdős Problems #1208, the web searches above, and the full V3R1T4S PR scan.

## elder-plinius/V3R1T4S pull requests

- Listed all pull requests, open and closed/merged, via the public GitHub API: 1,539 PRs, numbers #1..#1601 (632 open, 907 closed, 404 merged). 1,538 have bodies; #145 has no body and is an unrelated LLM-bridge feature.
- Searched titles, bodies and head branches for "golomb-square", "golomb square", "golombsquare", "A193838", "A271490", "distinct distance", "distinct-distance", "point packing", "point-packing", "square grid", "lattice point", "golomb".
- Hits, all unrelated: #1239 (Golomb ruler order 29 bank proposal), #524 (hypersphere packing; the phrase "point packing" appears only in passing), #843 ("lattice point-group" in a dimer-constant claim).
- GitHub issue/PR search: "A193838" 0, "A271490" 0, "golomb-square" 0, "golomb square" 0; "golomb" returned #1239, #425, #433 (Golomb ruler / minimizer density, unrelated).
- Repository tree on main: the only file for this target is known-unknowns/record-tables/golomb-square-grid-distinct-distances.md, which records a(20) <= 33 and a(21) <= 36.
- Highest PR is #1601 (matrix permanent claims). No PR on this target existed at check time.
- Fork jawfish5-gif/V3R1T4S branches: no branch named for 5488a153 or 9ef4ec30, consistent with these packages not yet being pushed.

Competing pull requests on golomb-square-grid-distinct-distances: 0.

## Conclusion

Live best known upper bound U_live(20) = 33. No credible public source found that already published k <= 32 for n = 20. A193838(20) <= 32 is novel. pass: true.

pass: true
