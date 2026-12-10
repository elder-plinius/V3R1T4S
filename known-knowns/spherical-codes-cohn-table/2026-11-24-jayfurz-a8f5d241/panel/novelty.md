# Novelty skeptic: row (3,36), polynomial of degree 195

context: subagent (fresh context; given only the claim folder and this role's instruction)

Role: NOVELTY. Question: does any public source give a minimal polynomial (or an exact algebraic description from
which one follows at once) for the cosine, angle, distance or diameter of the best known 36-point code on the sphere
in 3 dimensions? And is the claimed polynomial a trivial consequence of something public?

Verdict in one line: no public source I could read gives such a polynomial or exact description; the closest prior
work (a public census repository) certifies the same code as a strict local optimum to about 50 digits but states
explicitly that its coordinates were "not recognised as exact" and lists no polynomial for this row. Novel, with
the unread sources listed below.

## 1. Status source (one plain request each, no retries, no cookies)

User-Agent: `V3R1T4S-novelty-skeptic/1.0 (honest single fetch)`; `curl -sS -L --max-time 120 -A UA -o FILE -w '%{http_code}' URL`.

```
2026-11-24T16:03:23Z https://spherical-codes.org/plain  HTTP 200  370745 bytes  sha256 f74f4a9544aeec4ad5234796fa3faaa9f65f05216de19720cebf205ec680d762
2026-11-24T16:03:24Z https://spherical-codes.org/       HTTP 200 2902133 bytes  sha256 4281225e3677058dcba14f6df5839957bc21db5f5dc48b510a4dae8f46ea2c20
```

Line of /plain for the row (line 29): `3,36,0.817248185290` (three fields only: no polynomial).

Row of the index page:
```
<tr id="3-36"><td>3</td><td><a href="/coordinates/3/36">36</a></td><td><a href="/code/3/36">0.817248185290</a></td><td>D. A. Kottwitz, <cite>The densest packing of equal circles on a sphere</cite>, Acta Cryst. Sect. A <b>47</b> (1991), 158–165, doi:<a href="https://doi.org/10.1107/S0108767390011370">10.1107/S0108767390011370</a>.</td></tr>
```
Counts in that row (my grep): `&ast;` 0, `∗` 0, `<math` 0, `Minimal polynomial` 0, `needs more optimization` 0.
In the whole page: `Minimal polynomial` 96, `&ast;` 33. So: cosine 0.817248185290, no polynomial, no star.

The table changed since the authors' fetch (their data/fetch_record.txt: /plain 371025 bytes at 11:22:12Z; mine
370745 bytes). Diff of data/plain.txt against my copy: 3661 changed lines (other rows improved), the set of rows
with a polynomial lost (23,553) and (29,212) and gained none; the (3,36) line is identical. The row's status is
therefore the same as in TABLE_RECORD.md.

## 2. Triviality check (own program, mine/scripts/triv.py, not part of the claim folder)

- No other row of the live /plain has the cosine 0.81724818... (grep: only line 29).
- For each of the 671 polynomials in the live /plain I evaluated |q(v)|/|q'(v)| at 120 digits for 14 simple
  functions v of c* (c*, -c*, 2c*^2-1, (1±c*)/2, 2-2c*, sqrt(2-2c*), cos(theta/2), theta/pi, 2c*/(1+c*),
  c*/(1-c*), 1/(2-2c*), (1+c*)/(1-c*)), with c* from result/cosine.txt. No hit below 1e-30; the closest was
  `closest 10 126 2-2c (dist^2) deg 6 log10 |q/q'| -4.35375`. So the polynomial does not follow from a listed one
  by these maps.
- Sanity check of the object (not my role's main job): `claim p degree 195 log10|p(c)/p'(c)| at 3100 digits:
  -3098.9097`, i.e. p agrees with c* to all 3100 digits I used.

## 3. Prior work searched (one request per URL; time, status as returned)

Maintainer's pages and data sets:
- 16:04:02Z https://cohn.mit.edu/spherical-codes/ 200. Table "with up to 32 points"; no N = 36 row.
- 16:04:03Z https://cohn.mit.edu/minimal-polynomials/ 200. Lists "3 7" ... "3 19" etc. for small N; no "3 36" entry
  (text search for d = 3 rows N = 34..38 found none).
- 16:04:04Z https://dspace.mit.edu/handle/1721.1/142661 200. Description: "for up to 32 points on spheres"; N = 36
  out of scope.
- 16:04:04Z https://dspace.mit.edu/handle/1721.1/153543 200 (landing page: "archives the data from
  https://spherical-codes.org", 2024-02-18). Its file table.txt
  (https://dspace.mit.edu/bitstreams/ce27ecfe-fc3b-4a76-bc83-cf3be69d520e/download) returned **429** (a "Web
  Firewall 429" page) at 16:05:55Z; not retried; NOT READ.

Literature:
- J. Wang, arXiv:0805.0776 (abs 200, pdf 200 at 16:05:55Z). The only new 3-dimensional polynomial it gives is for
  22 points ("we have a single new minimal polynomial in three dimensions, concerning the 22-point code"). Its
  online catalogue http://www.aimath.org/data/paper/WangSphericalCode/ returned 404 (16:08:15Z).
- I. Vahteristo, arXiv:2610.19988 (abs 200, pdf 200), "New spherical codes by tuning an annealing solver", 14 Oct
  2026. Table B1 lists 24 exact cosines; the pairs (N, D) are all with D >= 7 (e.g. 52/24, 154/7, 332/8); none is
  (36, 3). Its repository (github.com/ilmari99/Spherical-code-solver, tree 200) has 24 files certificates/NxD.json;
  no 36x3.
- D. A. Kottwitz 1991 (the row's reference): https://doi.org/10.1107/S0108767390011370 returned **403** with a
  "Just a moment..." challenge page at 16:08:14Z; NOT READ. (A 1991 paper giving a degree-195 polynomial with
  76-digit coefficients is very unlikely, and the maintainer, who adds polynomials from the literature, cites it
  without one; but I did not read it.)
- N. J. A. Sloane's packings page http://neilsloane.com/packings/ 200 at 16:04:05Z: a library of coordinates; the
  words "polynomial", "exact", "algebraic" do not occur in its text.
- Buddenhagen and Kottwitz, Tarnai and Gaspar: arXiv API author queries returned 0 entries for Buddenhagen and for
  Tarnai with "sphere" (the "Kottwitz" hits are another author, on algebraic groups). Their journal papers NOT READ.
- arXiv, last 24 months (since 2024-11-24): four API queries (abstract contains "Tammes", "spherical codes",
  "spherical code", "circles on a sphere"), 108 distinct entries in the window. The on-topic ones are 2411.16038
  (LP conditions for the Tammes problem; abstract mentions no exact angle for N = 36), 2501.13906, 2512.25037,
  2602.01638, 2602.10233 (ImprovEvolve), 2609.34845, 2610.19988 (above), 2610.21263, 2611.08709, 2611.22441. From
  titles and abstracts none gives exact angles for the 3-dimensional N = 36 code; only 2610.19988 has a list of
  exact cosines, checked above. Other preprint servers were not searched.

Public repositories:
- quantavane-spherical-codes (A. Canli; the repository named in data/prior_work_record.txt). Tree 200 (45993
  paths, not truncated). Decisive files:
  - certify/census/exact_v4/strict/d3_n36.json: `"status": "coordinates not recognised as exact"`.
  - certify/paper_v9/exactdata/INDEX.tsv ("The exact descriptions of the strict codes"): the d = 3 rows are N = 52,
    10, 12, 14, 15, 16, 20, 24, 48, 8, 9; no N = 36.
  - certify/paper_v9/v10_tab_recog9.tex: the only d = 3 entry is (3,52).
  - certify/paper_v9/recog/out_all: no d3_n36 file.
  - certify/paper_v9/v10_verdicts.tsv, row `3 36 ... strict strict_sym ... 817248185289253178809460574089 ...`:
    a certified strict local optimum with the cosine to about 30 digits; no polynomial field. The claim folder's
    own copy (data/prior_quantavane_out_sym7_d3_n36.json) carries a ball of radius 3.08e-51 for the cosine and no
    polynomial. This is the same code and an existence certificate, not an exact algebraic value; it does not
    pre-empt a polynomial. The paper PDF of that repository (a release asset) was NOT READ; its data index above
    is the file that lists its exact results.
- GitHub repository search ("tammes": 27 results; "spherical codes": 514 results, first 100 read). Names and
  descriptions show no repository listing a polynomial for N = 36; one candidate (open-problems-lab) holds Tammes
  certificates for N = 15..23 only. GitHub code search needs a login and was NOT done.

This repository (V3R1T4S):
- Local pinned copy: TROPHY_CASE.md has no line with "spherical", "tammes", "cohn" or "minimal pol"; known-knowns/
  has no spherical-code folder; bank/targets.json holds only the target entry itself.
- Live TROPHY_CASE.md (raw file on main, 200 at 16:04:01Z, 31306 bytes; differs from the pinned copy): no line
  with those words.
- Open pull requests: pages 1..6 of pulls?state=open&per_page=100 (all 200, 16:04:00Z to 16:04:28Z), 566 open
  PRs. Searching title + body for "spherical-codes", "spherical code", "tammes", "3,36", "(3, 36)", "minimal
  polynomial": hits #626 (spherical-codes-cohn-table, row (25, 650), a better code), #524 (packomania), #822
  (matrix multiplication; word hit only). None is about (3,36) or adds a polynomial for it.

## 4. Problems and limits

- Not read: Kottwitz 1991 (403 challenge), the 2024 DSpace archive table.txt (429), the journal papers of
  Buddenhagen-Kottwitz and Tarnai-Gaspar, the quantavane paper PDF, GitHub code search, preprint servers other
  than arXiv. I judge none of these likely to contain a degree-195 polynomial for this row, since the maintainer's
  live table (which carries polynomials from the literature and from its own computations) has none and the
  most thorough recent census (quantavane) explicitly failed to recognise this code as exact.
- The claim itself says (CLAIM.md, "What is NOT shown") that p is shown to agree numerically, not proved to be
  the minimal polynomial of an exact code's cosine. That is the claim's own scope; novelty is judged on the
  claimed object (a polynomial the table lacks), which is new.
- The table is changing today (thousands of rows changed between 11:22Z and 16:03Z). Row (3,36) did not change.
- No injection_suspected: nothing in the pages read asked me to do anything.

pass: true
