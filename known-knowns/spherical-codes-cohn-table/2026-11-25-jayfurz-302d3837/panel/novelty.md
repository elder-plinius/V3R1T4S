# Novelty check: a polynomial for row (3,33) of the table of spherical codes

context: subagent (fresh context; given only the claim folder and this role's instruction)

Role: NOVELTY skeptic. Question: is the integer polynomial of `result/polynomial.txt` (degree 97), or an equal or
stronger exact description of the cosine of the best known arrangement of 33 points on the sphere in 3 dimensions,
already public? Short answer: I found no public source that gives it, the table still lists no polynomial for the
row, and two public sources say in so many words that no polynomial was known to them. Details, limits and one
problem with the claim's credits follow.

## 1. Status page: the table itself, one request per page

```
2026-11-25T12:09:36Z https://spherical-codes.org/plain HTTP 200 370504 bytes sha256 cddd2d98be34617fc84c869498ef7acd5bb107d6ba825bfd375ab09bd96f3f3f
2026-11-25T12:09:37Z https://spherical-codes.org/ HTTP 200 2896285 bytes sha256 4369b5c0fbce824609bd6855836ad084d465e4d8d8b1616152ac18d0f276d941
```

Command for each: `curl -sS -L --max-time 120 -A "V3R1T4S-novelty-skeptic/1.0 (honest single fetch)" -o FILE -D HEADERS -w '%{http_code} %{size_download} %{url_effective}' URL`,
with `date -u` taken just before it; no retry, no cookies. Server `date:` headers of the two answers:
`Wed, 25 Nov 2026 12:09:36 GMT` and `Wed, 25 Nov 2026 12:09:37 GMT`.

What the table says now about d = 3, N = 33:

- `/plain`, line 26 (`grep -n '^3,33,'`): `3,33,0.806397613648`. Three fields; the 4th field (polynomial) is absent.
- Index page, row with id `3-33`:
  `<tr id="3-33"><td>3</td><td><a href="/coordinates/3/33">33</a></td><td><a href="/code/3/33">0.806397613648</a></td><td>D. A. Kottwitz, <cite>The densest packing of equal circles on a sphere</cite>, Acta Cryst. Sect. A <b>47</b> (1991), 158–165, doi:<a href="https://doi.org/10.1107/S0108767390011370">10.1107/S0108767390011370</a>.</td></tr>`
- Output of my reader (`scripts/table_now.py` in my scratch space) on the fresh files:

```
fresh plain row (3,33) fields after d,N: ['0.806397613648']
fresh plain rows with a non-empty 4th field (polynomial): 671
fresh d=3 rows with polynomial: [7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 25, 26, 27, 30, 31, 32, 38, 42, 48, 50, 52, 120, 180, 270, 300]
  "<math" in row: 0; "Minimal polynomial" in row: 0; "&ast;" in row: 0; "*" in row: 0; "needs more optimization" in row: 0
  in whole fresh index: "&ast;" 33, "Minimal polynomial" 96, "needs more optimization" 0, "<tr id=" 14794
  row 3-33 identical in claim copy of index and fresh index: True
```

So at 12:09 UTC the row has cosine 0.806397613648, no polynomial (neither in `/plain` nor on the index) and no star.
For comparison the neighbour row 3-32 carries the words "Minimal polynomial" once and the starred row 3-24 carries
`&ast;` once and one `<math` formula (same output).

- The row's own page https://spherical-codes.org/code/3/33 (requested 2026-11-25T12:11:21Z, HTTP 200, 881 bytes,
  sha256 30e3e0ca1cc83b382a0a59510c063670d6e52102555d21aac3baedb3fe387ae2) is byte for byte equal to
  `data/code_3_33.html` (`cmp`) and contains "minimal polynomial" 0 times (`grep -c -i`).
- The index page states the rule for listed polynomials: "Along with references, in some cases the table lists the
  minimal polynomial of the cosine of the minimal angle, in which case a code with this exact angle has been proved to
  exist." and "You can access a plain text table here, which includes all minimal polynomials".
- The table moved between the claim's snapshot (`data/fetch_record.txt`: 2026-11-25T11:24:21Z, 370526 and 2896712
  bytes) and mine, but not in this row:

```
rows that differ between claim copy (11:24Z) and fresh copy: 290
  of these with d = 3: []
  dimensions touched: [4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19]
  rows present only in one snapshot: [(13, 509)]
claim copy rows with a non-empty 4th field (polynomial): 671
```

## 2. Prior work opened, source by source

Every page below was requested once with the same kind of User-Agent (helper `scripts/fetch1.sh`, which refuses a
second request for a URL). The complete list of requests with times, statuses, sizes and hashes is in section 9.

| source | what I read | result for (3,33) |
|---|---|---|
| https://cohn.mit.edu/spherical-codes/ (HTTP 200) | "The following table shows the best constructions known with up to to 32 points"; "When a minimal polynomial is listed, I have checked that there exists a code achieving this exact value." | N = 33 is outside that table |
| https://cohn.mit.edu/minimal-polynomials/ (HTTP 200) | anchors of dimension 3: 3-7 to 3-20, 3-22, 3-24, 3-25, 3-26, 3-27, 3-30, 3-31, 3-32 | no 3-33; the leading coefficient 600943707809825894724619744721 occurs in neither Cohn page (`grep -o`: no output) |
| https://dspace.mit.edu/handle/1721.1/142661 (HTTP 200) | "Small spherical and projective codes", "for up to 32 points on spheres" | out of range by its own description; its files were not downloaded |
| https://dspace.mit.edu/handle/1721.1/153543 (HTTP 200) | "Table of spherical codes", Date Issued 2024-02-18, "It archives the data from https://spherical-codes.org"; files shown: data-4.txt 88.42 MB, data-8.txt 205.01 MB | archive of the table of section 1; the data files were not downloaded |
| D. A. Kottwitz, Acta Cryst. A47 (1991), https://doi.org/10.1107/S0108767390011370 | HTTP 403, header `cf-mitigated: challenge`, body "Just a moment... Enable JavaScript and cookies to continue" | NOT READ (blocked, no retry) |
| Buddenhagen and Kottwitz, "Multiplicity and Symmetry Breaking in (Conjectured) Densest Packings of Congruent Circles on a Sphere", preprint; copy saved by the web archive in 2008 (`toggles7.pdf`, HTTP 200, 123163 bytes, 20 pages, read with pdftotext) | "we provide in Table 1 all minimal polynomials for u that we have been able to compute [...] These minimal polynomials are for u when n ≤ 18 and when n = 20, 24, 27,30, 32, 38, 48,50,52,120" | no polynomial for n = 33 |
| J. Buddenhagen's page of polynomials, archived copies (`uu.txt` snapshot of 2007, HTTP 200, 2476 bytes; `minpoly.htm`, `howfound.htm`, `exist.htm`, `u_algebr.htm`, `intro.htm`, `data.htm`) | `uu.txt` has the line `# u33 -- u37  unknown` between `u32 := ...` and `u38:=...`; the archive index lists three snapshots of `uu.txt` (20071213090238, 20081122075440, 20180211232722) with one and the same digest | explicit: unknown to that author, in every archived copy |
| the same site today, http://www.buddenbooks.com/jb/pack/sphere/intro.htm | 302 to a domain-sale site, then HTTP 403 with `cf-mitigated: challenge` | NOT READ live (no retry); the archived copies above were read instead |
| Tarnai and Gaspar, Math. Proc. Cambridge Philos. Soc. 93 (1983), https://doi.org/10.1017/S0305004100060485 (HTTP 200, abstract only) | "the conjectured solutions of this problem for n = 18, 27, 34, 35, 40 are improved [...] The cases of n = 17 and 32 are also dealt with" | not about n = 33 |
| Tarnai and Gaspar, Proc. Roy. Soc. London A 433 (1991), https://doi.org/10.1098/rspa.1991.0046 | HTTP 403, `cf-mitigated: challenge` | NOT READ (blocked, no retry); its title on Cohn's page is "Arrangement of 23 points on a sphere (on a conjecture of R. M. Robinson)" |
| N. J. A. Sloane, tables of packings, http://neilsloane.com/packings/ (HTTP 200, 32225 bytes) | line `3 33 36.2545530 ref D.A. Kottwitz (Acta Cryst., A47, 158-165(1991)) thanks to Jim Buddenhagen` (I left out the mail address that follows on that line); the page has 0 lines with "polynomial" | an angle in degrees only; my `acos` of the claim's cosine: `acos(c*) in degrees = 36.2545529755` |
| J. Wang, arXiv:0805.0776v2 (PDF, HTTP 200, 17 pages, pdftotext) | "tables of the exact codes, in dimensions four through eight"; "Lastly, we have a single new minimal polynomial in three dimensions, concerning the 22-point code." | nothing for 33 points |
| L. Hars, "Numerical Solutions of the Tammes Problem for up to 60 Points" (PDF, HTTP 200, 180 pages, pdftotext) | section "10.33. N = 33": "cos(α) = 0.8063976136, α = 0.632761318 rad" and coordinates with 9 decimals | numerical only |
| arXiv:2610.19988, I. Vahteristo, "New spherical codes by tuning an annealing solver", submitted 14 Oct 2026 (abstract page and HTML v1, both HTTP 200) | "From our records, we find 24 codes with an exact algebraic cosine."; on its improved codes: "few elsewhere, and none at D = 3"; my parse of its Table 1: `rows of Table 1 (N, D) parsed: 24; D values: [7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 20, 21, 24, 25, 26, 28]; smallest D: 7` | no exact cosine in dimension 3 |
| its repository github.com/ilmari99/Spherical-code-solver (file tree through the public API, HTTP 200; pushed 2026-10-12T16:13:22Z) | `certificate files NxD in the solver repository: 24; dimensions D present: [7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 20, 21, 24, 25, 26, 28]; any with D = 3: False` | nothing for (3,33) |
| github.com/arhancanli/quantavane-spherical-codes | see section 4 | explicit: "no polynomial of degree <= 30" |
| github.com/chrispbsmolen/spherecert ("Exact certifier for the table of spherical codes, with certified improvements"; README, results/poly_checks.csv, results/exact_value_entries.csv, file tree) | poly_checks.csv has 708 lines; its d = 3 rows are 7 8 9 10 12 13 14 15 16 17 18 19 20 22 24 25 26 27 30 31 32 38 42 48 50 52 120 180 270 300 (the rows that the table lists a polynomial for); `lines of spherecert results/poly_checks.csv starting with "3,33,": 0` | checks the table's own polynomials; none for (3,33) |
| other repositories found by the searches of section 6 (file trees or README only) | Volkopat/Spherical-Codes-Records: code files of dimensions 6 to 31 only; maxime-fleury/open-problems-lab: `tammes_d3_n015.json` to `tammes_d3_n023.json` only; wkusner/kisscrit: its README speaks of N = 12 only ("exact minimal polynomials for eight of them") | nothing for 33 points |
| Zenodo record 24398923, "Certified discovery methodology (v1) and its first out-of-domain test: the Tammes problem (M-T1)", 2026-11-20 (API, HTTP 200) | "M-T1, Tammes problem [...], N = 5-14 and 24" | not about N = 33 |

Remark on the one author pair who could plausibly have had it: Kottwitz is a co-author of the later preprint whose
Table 1 holds "all minimal polynomials for u that we have been able to compute" and has none for n = 33. That is why
the unreadable 1991 paper does not worry me much; it stays listed as not read.

## 3. This repo: TROPHY_CASE.md, known-knowns, open pull requests

- Pinned local copy (`git log -1`: 7aca3835635e5323b48cdf3b5b59fcde502cab28, 2026-10-13T15:12:17-07:00): TROPHY_CASE.md
  has 100 lines; `grep -n -i -E 'spherical|tammes|kottwitz|cohn|minimal polynomial|kissing|sphere'` prints nothing.
  known-knowns/ holds 6 folders (bigger-codes, biggest-graphs, faster-matrix-multiplication, lehmer-past-10-to-the-50,
  robustbench-cifar100-stronger-attack, vnncomp-2026-unsolved-instances); the only file of the copy that matches
  `spherical|tammes|kottwitz` is bank/targets.json (the target's own entry).
- Live TROPHY_CASE.md (raw file of branch main, 2026-11-25T12:13:02Z, HTTP 200, 31306 bytes, 100 lines):
  `grep -n -i -E 'spherical|tammes|kottwitz|minimal polynomial|cohn'` prints nothing.
- Live known-knowns/ (API, 2026-11-25T12:18:54Z): 47 entries, one of them `spherical-codes-cohn-table` with 8 result
  folders. Their objects, from the file trees and one CLAIM.md: `object/29x60.txt`, `object/30x62.txt`,
  `object/27x56.txt`, `object/7x365.txt`, `object/651.txt` (the closed pull request of that date, #622, is titled
  "(25, 651) c* = 0.242691253763"), `object/code_6_256.txt`, `object/31_64.txt` and "cell 29-727". By these names all
  are codes for rows of dimension 6 and above; none is a polynomial and none is in dimension 3.
- Open pull requests of github.com/elder-plinius/V3R1T4S (API, 6 pages of 100, 2026-11-25T12:11:21Z to 12:12:05Z,
  all HTTP 200), output of `scripts/pulls.py`:

```
open pulls in total: 575 (distinct numbers: 575)
open pulls whose title or body mentions spherical / tammes / the target id / kottwitz: 4
  #524 | [claim] packomania-hyperspheres-hsp4-hsp6: hsp4 N=170 radius 0.2156450594684 (live 0.215589695168) | ... | mentions row (3,33): False | "polynomial" in text: False
  #626 | [claim] spherical-codes-cohn-table: (25, 650) c* = 0.242535404106 (beats 0.242872702057) | ... | mentions row (3,33): False | "polynomial" in text: False
  #822 | [claim] fmm-catalogue-small-format-rank: <13,14,15> rank 1644 over Q (main criterion), tables 1681, merged 1645 | ... | mentions row (3,33): False | "polynomial" in text: False
  #1048 | [bank] Kissing numbers in dimensions 5–7: exact values and certified upper bounds | ... | mentions row (3,33): False | "polynomial" in text: False
open pulls that mention both the topic and the row (3,33): []
issue search for the target id: total_count 28, incomplete_results False, items 28
```

  Of the 28 issues and pull requests (open and closed) that name the target id, none is about row (3,33) and none
  claims the partial win p3 of this target (the string p3 occurs in two closed items, #232 and #372, both about
  another target, packomania). The word "polynomial" occurs in two closed ones (#722, #807), both in the sentence "Not an
  exact (algebraic) angle: the table lists no minimal polynomial for this row, and none is claimed here." One closed
  item (#399) matched my row pattern only through the text "for n = 33, 34" about another target.

So neither the same row nor the same kind of result (a polynomial for a table row) is in the trophy case, in the
accepted results or in an open pull request.

## 4. The public repository that CLAIM.md item 12 credits

- The two copies in `data/` are equal to the live files (`cmp`, requested 2026-11-25T12:13:33Z and 12:13:34Z, HTTP 200,
  sha256 9e606b0ee4dae8619259e4fdd2889f7a2c70400b587f6286ee006cc9793caced and
  f9bfa51fa35eed477917ca1dafa6d94e3abf8066a4c3785edddb94e5f3580cd0, the values of `data/prior_work_record.txt`).
- What they mean for novelty. By that repository's own files (I did not re-run its certificate), the following was
  public on 2026-11-07, before this claim: the posted code lies next to an exact local optimum ("krawczyk": true,
  "status": "LOCALMIN") with "contacts": 66 and "rattlers": 0, whose cosine lies in the 30-digit interval
  ["806397613647562794335514760860", "806397613647562794335514760861"]; and its search found "no polynomial for the
  cosine". Hence the configuration, the 66 contact pairs, the absence of rattlers and the rigidity (items 2 to 4 of
  CLAIM.md) are not new; CLAIM.md says so itself ("what it adds is the polynomial of items 5 to 8"). The only part that
  can be new is the polynomial.
- The repository holds more about this row than the two credited files (file tree through the API, HTTP 200, not
  truncated, 45993 entries):

```
paths of the quantavane repository that contain d3_n33: 6
    certify/census/exact_v4/strict/d3_n33.json
    certify/census/results_v4/d3_n33.json
    certify/census/strict_v4/d3_n33.json
    certify/paper_v6/phase2/out_open/d3_n33.json
    certify/paper_v8/phase2/out_open/d3_n33.json
    certify/paper_v9/recog/out_all/d3_n33.json
```

  I read three of the four uncredited ones; the fourth, the paper_v8 file, has the same blob id (27be511bbd) as the
  paper_v6 file in the tree:
  - `certify/paper_v9/recog/out_all/d3_n33.json` (957 bytes; the only commit that changed it: a324104fcd,
    2026-11-15T16:40:17Z): `"bits": 2000, "maxdeg": 30, ... "contacts": 66, "extra": 2, "rattlers": 0, ...
    "c_digits": "806397613647562794335514760860545462055761484324157959560259", ... "status": "no polynomial of degree <= 30"`.
  - `certify/census/exact_v4/strict/d3_n33.json`: `"status": "coordinates not recognised as exact"`.
  - `certify/paper_v6/phase2/out_open/d3_n33.json`: `"automorphisms_found": 0, ... "status": "no symmetry"`.
  - `certify/paper_v9/exactdata/INDEX.tsv` (the repository's list of exact descriptions):
    `lines of paper_v9/exactdata/INDEX.tsv starting with "3<TAB>33<TAB>": 0 (data lines in the file: 393)`.
  - `certify/paper_v9/VERIFY_v9.md`: "the survey of the 630 open entries (2,000 bits, LLL degree <= 30)".
  - The preprint attached to its only release (census_preprint_2026-11.pdf, 356335 bytes, pdftotext): my patterns for
    the row (`(3,33)`, `3,33`, `N = 33`) match no line; it speaks of "degree at most 30".
  - The repository has 0 issues and pull requests (API answer of 2 bytes) and its newest commit is 953ae61c0c of
    2026-11-21T12:25:13Z.
- Reading: by its files that public work looked for a polynomial of the cosine at least twice and published that it
  found none (the later time up to degree 30, with 2000 bits). The claimed polynomial has degree 97, beyond that
  search, so the public record there is a negative one. It also publishes 60 decimals of the cosine, and they agree with the root of the claimed polynomial
  (section 5).

## 5. Is the result a trivial consequence of something public?

My own program `scripts/poly_vs_public.py` (mpmath and python-flint; it parses `result/polynomial.txt` and every
polynomial of the fresh `/plain` itself), decisive lines:

```
claimed polynomial: degree 97, leading coefficient 600943707809825894724619744721, constant term -729
flint factorisation: content 1, factors (degree, multiplicity): [(97, 1)]
|root - c*(first 113 decimals of result/cosine.txt)| = 2.0103e-114
table value - root = 4.37206e-13  (table is rounded up to 12 decimals)
ceiling of the root at 12 decimals: 0.806397613648
   leading decimals of my root equal to c_digits: 60 of 60
   my root inside that interval: True
polynomials listed in the fresh /plain: 671
rows with degree 97: 0; degrees that are multiples of 97: []
rows whose polynomial equals the claimed one (up to sign): []
```

and from `scripts/table_now.py` and `scripts/nearest_listed.py`:

```
rows with cosine string equal to that of (3,33) (0.806397613648): [(3, 33)]
rows with cosine within 1e-9 of it: [((3, 33), '0.806397613648')]
claimed polynomial: 3364 characters; occurs verbatim in fresh plain: False
largest polynomial degree in fresh plain: 101 at row [(3, 26)]
five smallest Newton steps |q(r)/q'(r)| (row, listed cosine, degree, step, |listed cosine - r|):
   (4,120) cosine 0.809016994375 degree 2 step 0.002626 |cos - r| 0.002619
smallest |listed cosine - r| over rows with a polynomial: 0.0026194
```

- No other row has this cosine, so the polynomial cannot be copied from a row that lists one.
- No listed polynomial has a root near the claimed root (by the Newton-step estimate above the closest candidate is
  0.0026 away), none has degree 97, and none equals the claimed one.
- The claimed polynomial has a single factor over Q (it has no proper factor over Q) and its degree, 97, is a prime
  number. If it is the minimal polynomial of the cosine, the field of the cosine has no subfield between Q and itself,
  so the cosine is not a rational expression in a listed cosine of smaller degree either. It does not follow from a
  listed polynomial.
- The public digits (30 certified, 60 printed, section 4) are far too few to determine a polynomial of degree 97 with
  coefficients of up to 37 digits; the claim itself needed 2800 decimals for the search.
- For orientation only (this is the other skeptics' subject): `scripts/eval7000.py` on the claim's files prints
  `log10|p(c*)| = -6972.4, log10|p'(c*)| = 28.27, log10 of the ratio = -7000.67`.

One honest limit of the word "new" here: the method is the standard one. Buddenhagen and Kottwitz ("found using the
well known LLL algorithm [10] with superrefined inputs"), Wang, the table's maintainer, arXiv:2610.19988 and the
repository of section 4 all refine the contact system and then recognise the cosine. What is new is the object for
this row, obtained by applying the known method with a degree bound and a precision that nobody had published for it.
The bank's criterion counts exactly that ("adds a polynomial the table lacks"), so I judge it against that.

## 6. Literature of the last 24 months

- arXiv listing API (export.arxiv.org, 7 queries, all HTTP 200, 3 seconds apart, sorted by submission date), read
  with `scripts/arxiv_list.py` (the text in parentheses at the end of a line is my description of the query, not
  program output):

```
ax_q1: totalResults 156, entries 156, published 2002-03-06 .. 2026-11-17      (all:"spherical codes")
ax_q2: totalResults 481, entries 200, published 2020-07-13 .. 2026-11-03      (all:Tammes; the index also matches "Tamm")
ax_q3: totalResults 155, entries 155, published 2002-03-06 .. 2026-11-17      (all:"spherical code")
distinct entries: 356; published on or after 2024-11-25: 106
ax_q4: totalResults 15, entries 15, published 1999-07-07 .. 2024-11-25        (all:"Tammes problem")
ax_q5: totalResults 3, entries 3, published 2020-08-11 .. 2026-09-30          (all:"minimal polynomial" AND (spherical OR sphere OR Tammes))
ax_q6: totalResults 335, entries 200, published 2017-05-29 .. 2026-11-24      ("table of spherical codes" OR "circles on a sphere" OR "points on a sphere")
ax_q7: totalResults 94, entries 94, published 1991-08-20 .. 2026-11-05        (spherical code(s) or Tammes AND exact/algebraic/certified/rigorous)
distinct entries: 306; published on or after 2024-11-25: 84
```

  I read all 106 + 84 titles of the window. The only entry whose title or abstract speaks of exact or algebraic
  cosines of spherical codes is 2610.19988 (section 2). The other entries on the subject in the window are bounds,
  kissing numbers, numerical solvers (for example 2602.10233) or other dimensions (2411.16038, "The Tammes Problem in
  R^n and Linear Programming Method"); none is about an exact value for 33 points. These searches see titles and
  abstracts only, not the body of papers.
- OpenAlex (one query answered, HTTP 200: `oa_tammes meta count 728 returned 100`, search "tammes problem" from
  2024-11-25): 18 titles on the subject, among them deposits on N = 15 and N = 16 and the record of section 2 on
  N = 5-14 and 24; none on N = 33. Two further OpenAlex queries got HTTP 429 and were not repeated.
- Zenodo search API (3 queries, HTTP 200, newest first, 25 records each): "tammes" (`zen_q1 total 30 returned 25`),
  "spherical codes" in quotes (`zen_q2 total 51 returned 25`), "minimal polynomial" with tammes or spherical code(s)
  (`zen_q3 total 0 returned 0`). The records on the subject are code collections, bounds for kissing numbers, the
  deposits on N = 15 and N = 16 and the deposits of repositories already listed in section 2 (spherecert, kisscrit,
  arXiv:2610.19988). One collection covers dimension 3 (record 24414185, "285 best known spherical codes in
  dimensions 3, 5 to 20 and 22 to 32 [...]", 2026-11-21); its description, read through the API, matches
  `polynomial` 0 times, `algebraic` 0 times and my patterns for the row 0 times: it is about numerical codes.
- Repository searches (GitHub public search API, HTTP 200): "tammes" (27 repositories), "spherical codes" in quotes
  (20), "spherical-codes.org" in quotes in README or description (11), "minimal polynomial" with "spherical codes" in
  quotes (1: spherecert), "minimal polynomial" with tammes (1: kisscrit), tammes with polynomial, unquoted (7). The ones that deal with exact values or
  with this table are in the table of section 2. Two looser searches (818 and 1397 fuzzy matches, first 100 each) gave
  mostly unrelated repositories and add nothing.
- Code index: a search for the leading coefficient 600943707809825894724619744721 on sourcegraph.com returned
  `"done":true,"matchCount":0` twice (default time limit and the 47 s limit the service proposed), each time with the
  notice "Timed out while searching", so it is not exhaustive. The same search on grep.app got HTTP 429 (a security
  checkpoint page) and was not repeated.

## 7. Problems found

1. Incomplete credit in CLAIM.md item 12 (not a novelty failure, but it should be fixed before publication). The
   credited repository has, since the commit of 2026-11-15T16:40:17Z, a third file about this row that item 12 does
   not name: `certify/paper_v9/recog/out_all/d3_n33.json`, with 60 printed decimals of the cosine and
   "status": "no polynomial of degree <= 30" at 2000 bits; also `certify/census/exact_v4/strict/d3_n33.json`
   ("coordinates not recognised as exact") and `certify/paper_v6/phase2/out_open/d3_n33.json` ("no symmetry").
   Item 12 quotes 30 decimals and the earlier status only. The omission makes the earlier work look slightly smaller
   than it is; it does not touch the novelty of the polynomial, since all of these statements are negative.
2. No source for the row's polynomial exists in the claim folder beyond item 12; CLAIM.md says so ("this folder holds
   no search of the literature"). The search is this file.
3. Scope of "new": the object is new, the method is not (section 5). CLAIM.md does not claim a new method.
4. The table lists a polynomial only where "a code with this exact angle has been proved to exist" (section 1).
   CLAIM.md states that it has no existence proof of its own and that the agreement is numerical. That is a matter of
   the criterion, not of novelty; I note it because a reader could take "adds a polynomial the table lacks" to mean
   that the table would list it as it stands.
5. The table is edited often (290 rows changed in the 45 minutes between the claim's snapshot and mine). The row
   should be read again right before anything is published.

No fetched text gave me instructions that I followed. Two pages carry ordinary requests to their human readers (to
write to a help desk, to open an issue); I did not act on them and contacted nobody. No injection suspected.

## 8. Not checked, or not readable

- D. A. Kottwitz (1991), the row's reference: blocked (HTTP 403, challenge). Not read.
- Tarnai and Gaspar (1991): blocked (HTTP 403, challenge). Not read. The 1983 paper: abstract only.
- The data files of the two DSpace data sets (88.42 MB and 205.01 MB for the table's archive): not downloaded. I rely
  on the live `/plain`, which the index page says "includes all minimal polynomials".
- The Zenodo data deposits of arXiv:2610.19988 (10.5281/zenodo.23270586 and 23270597): not opened; I read the paper's
  Table 1 and the repository's list of certificate files instead.
- The two solver papers that arXiv:2610.19988 compares with (Jay et al. 2026, Kravatskiy et al. 2026): bodies not
  opened; only the arXiv title of the second.
- No general web search engine was used (the session's web search tool was not permitted), and no signed-in code
  search. A page outside arXiv, OpenAlex, Zenodo, GitHub repository names and READMEs, the web archive of one site and the
  sources named above would have escaped me. The code-index search by coefficient was not exhaustive.
- arXiv and OpenAlex searches match titles and abstracts, not full texts.
- The body of the pull requests' files was not opened; titles and descriptions of all 575 open ones were.
- I did not re-run the claim's tools (`code/run_checks.sh`, `code/build_claim.sh`) and I did not check the claimed
  agreement independently of `result/cosine.txt`, apart from the 60 public decimals and the 30-digit public interval.
  Correctness of the polynomial is the subject of the other skeptics.
- I did not verify the other repository's Krawczyk certificate; I report what its files say.

## 9. How: programs and the list of requests

Scratch space (not part of the claim folder): `scripts/fetch1.sh` (one `curl` per URL into a new folder `dl/NAME/`,
log line into `fetch_log.txt`), `scripts/table_now.py`, `scripts/pulls.py`, `scripts/arxiv_list.py`,
`scripts/poly_vs_public.py`, `scripts/nearest_listed.py`, `scripts/eval7000.py`, `scripts/h2t.py` (HTML to text),
`pdftotext` for the four PDF files; outputs in `*_out.txt`. All Python ran as `python -I` from a scripts folder kept
apart from the downloads. The folder `dl/` holds third-party pages exactly as received and their text conversions;
their wording is not mine. No long computation was needed (each program ran for seconds; the three numeric ones ran
under `nice` and `timeout`).
Nothing in the claim folder was changed.

All requests (UTC time, URL, HTTP status, bytes received, sha256 of the body), in the order made. The first two are
the table pages. Statuses other than 200: three 403 (two publisher pages and the domain-sale page, all with a
challenge), three 429 (grep.app once, OpenAlex twice) and seven 404 (my guess `CLAIM.md` for seven result folders
of the live repo, whose file trees I then read through the API). None was repeated.

```
2026-11-25T12:09:36Z https://spherical-codes.org/plain HTTP 200 370504 bytes sha256 cddd2d98be34617fc84c869498ef7acd5bb107d6ba825bfd375ab09bd96f3f3f
2026-11-25T12:09:37Z https://spherical-codes.org/ HTTP 200 2896285 bytes sha256 4369b5c0fbce824609bd6855836ad084d465e4d8d8b1616152ac18d0f276d941
2026-11-25T12:11:21Z https://spherical-codes.org/code/3/33 HTTP 200 881 bytes sha256 30e3e0ca1cc83b382a0a59510c063670d6e52102555d21aac3baedb3fe387ae2
2026-11-25T12:11:21Z https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=open&per_page=100 HTTP 200 2033725 bytes sha256 6aa972e3d3523c6c644d1990c6238e979aa34527cb9af9d8eb12fd854193482d
2026-11-25T12:11:23Z https://api.github.com/repos/elder-plinius/V3R1T4S HTTP 200 5400 bytes sha256 fd8ba0937071f9d1df2d36b7c07735e8210e74681c37eb9095d071c402b30d58
2026-11-25T12:11:23Z https://cohn.mit.edu/spherical-codes/ HTTP 200 143742 bytes sha256 73fee47d992c5b482010a22737c8ab6bdb300b3a7faedeaceffeac2a24a48dfa
2026-11-25T12:11:24Z https://cohn.mit.edu/minimal-polynomials/ HTTP 200 141740 bytes sha256 614eac126c80f54dc6073e70070e8679c69ade18cda3ad8d9a3f12924a7b2838
2026-11-25T12:11:25Z https://arxiv.org/abs/2610.19988 HTTP 200 41527 bytes sha256 3165b1dbff87eb27c839755868b5e01b6a9a5c98b767779e02df180de45bfb89
2026-11-25T12:11:25Z https://arxiv.org/abs/0805.0776 HTTP 200 38329 bytes sha256 da2980098df03f455f563e5a7457259094a934f602982d4b7911101a3c431117
2026-11-25T12:11:39Z https://arxiv.org/html/2610.19988v1 HTTP 200 355214 bytes sha256 b09f7161024a61ed6648f386c5405a50263a466fc5a1aea5e72974207628a0bb
2026-11-25T12:12:00Z https://api.github.com/repositories/1011751194/pulls?state=open&per_page=100&page=2 HTTP 200 1999641 bytes sha256 756ccdd7b814bde9df62008d98940f393fd3f66f447f099303aeb6b5f4b2b6a4
2026-11-25T12:12:01Z https://api.github.com/repositories/1011751194/pulls?state=open&per_page=100&page=3 HTTP 200 1932535 bytes sha256 0c5065c023fe5e3336cd5722dc21b3657d15b3cd1b8a78d75462866af6a988b2
2026-11-25T12:12:03Z https://api.github.com/repositories/1011751194/pulls?state=open&per_page=100&page=4 HTTP 200 2129454 bytes sha256 15a989bf907a9e18666f7ead999d78faad33f8910c342f91efb9a3bd5165ade0
2026-11-25T12:12:04Z https://api.github.com/repositories/1011751194/pulls?state=open&per_page=100&page=5 HTTP 200 2136450 bytes sha256 66a87d62abb026f6848bbca19fbfeab935ad66016b02601c5039b8b62e944ea6
2026-11-25T12:12:05Z https://api.github.com/repositories/1011751194/pulls?state=open&per_page=100&page=6 HTTP 200 1535176 bytes sha256 bcc80464291a040dfd7d073e39f0a8d602c8e29f36133e5ba0550ca7528135d0
2026-11-25T12:12:07Z https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+spherical-codes-cohn-table&per_page=100 HTTP 200 230942 bytes sha256 35cf22bdf2dcb9ebdb47539a41cc978b42e011b6b995512f19357cf0ed2a6a18
2026-11-25T12:12:56Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes HTTP 200 6046 bytes sha256 f13a11330daff31da7c50741b8d848c8420b00f528919b0b9c3217104589df4f
2026-11-25T12:12:57Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/commits?per_page=100 HTTP 200 72260 bytes sha256 cff3b31fc113a8f8b15c3fd898da35f96458e9c2434a624fa1fb08a84c7f620e
2026-11-25T12:12:57Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/git/trees/HEAD?recursive=1 HTTP 200 12480261 bytes sha256 a732d6736290eab669507b3127ddda25d6d91c25a6eecec8e197e988ec56918f
2026-11-25T12:13:01Z https://api.github.com/repos/ilmari99/Spherical-code-solver HTTP 200 5745 bytes sha256 a31e9dbf30845c45e1b8e3c96c89aeefb73b12f282b4ff39f7e71baff15ac243
2026-11-25T12:13:01Z https://api.github.com/repos/ilmari99/Spherical-code-solver/git/trees/HEAD?recursive=1 HTTP 200 12503 bytes sha256 29e6653bee40a1da6ee2d9794c3016924c2a12ca710a4a1b016e1f8e4d382dca
2026-11-25T12:13:02Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md HTTP 200 31306 bytes sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113
2026-11-25T12:13:33Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/recog/out_all/d3_n33.json HTTP 200 957 bytes sha256 1d0caa3e0e5339abd0b5bf486c3e066b6ce72828435daa2547d274be8c7f65fb
2026-11-25T12:13:33Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v6/phase2/out_open/d3_n33.json HTTP 200 645 bytes sha256 888e2fff96592be3dcd1391861144cd9adfc30bca758c6ef91bb702ad5245e52
2026-11-25T12:13:33Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/census/exact_v4/strict/d3_n33.json HTTP 200 190 bytes sha256 2feecaf9625f8ae7d218d3ec20a5fb66f5998e7444d7aeb9050f5c81803059dd
2026-11-25T12:13:33Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/census/results_v4/d3_n33.json HTTP 200 3066 bytes sha256 9e606b0ee4dae8619259e4fdd2889f7a2c70400b587f6286ee006cc9793caced
2026-11-25T12:13:34Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/census/strict_v4/d3_n33.json HTTP 200 547 bytes sha256 f9bfa51fa35eed477917ca1dafa6d94e3abf8066a4c3785edddb94e5f3580cd0
2026-11-25T12:13:34Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/README.md HTTP 200 3483 bytes sha256 08e3b694c66a628ecb4a100812da97709edb0a2991edfdcbb94ff2d3b397788c
2026-11-25T12:13:34Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/README.md HTTP 200 17587 bytes sha256 9b38feb7ac5b8a7a63ebd0f74327c09267adc88ff4338a9b27577a7336dde119
2026-11-25T12:13:34Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/USED_BY.md HTTP 200 743 bytes sha256 ccd71dd354846c8275eb7cf7c73f93735e0ebfa26012525d3ff1aaa713942c31
2026-11-25T12:13:35Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/VERIFY_v9.md HTTP 200 6247 bytes sha256 fc010cd9c9bf9bfabd281808f8a935fed97c8b8064f598f4f890b75f69f18dbe
2026-11-25T12:13:35Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/recog/recognised_pass1.txt HTTP 200 335 bytes sha256 92042b9c36e740225f941525abed6d49ce4092a4f2d87a590a9a0357cd0834ef
2026-11-25T12:13:35Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/recog/recog9.py HTTP 200 11049 bytes sha256 25049ccb50d2785e6281fc5aa736f2bfe3ea8344f5ad063344010c4cd7309cee
2026-11-25T12:13:36Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/v10_tab_recog9.tex HTTP 200 3361 bytes sha256 ff06c56acf819b031731ec8cb4800d2f8a7c363487218edb78d89598b769e7c0
2026-11-25T12:13:56Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/main/certify/paper_v9/exactdata/INDEX.tsv HTTP 200 57868 bytes sha256 8464376a195beb08dd34b3c9eb95c843a271a7b414c9fe40dab4e3e8ef6cbe1e
2026-11-25T12:14:17Z https://arxiv.org/pdf/0805.0776v2 HTTP 200 149601 bytes sha256 30fa3be3d9c57fae5153b3c1ac3a3d6ab9765e6c3600e251111f0cd97b1792f7
2026-11-25T12:14:17Z https://export.arxiv.org/api/query?search_query=all:%22spherical+codes%22&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending HTTP 200 288096 bytes sha256 66c8b6460614e85856db94c083ee5f2d1ca88408387965a61fe67108ca93879c
2026-11-25T12:14:22Z https://export.arxiv.org/api/query?search_query=all:Tammes&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending HTTP 200 443410 bytes sha256 55c91eef9de2dc78a7c49b986b3b444aae37dce547dabafd2bd31b2de3b3c5bc
2026-11-25T12:14:26Z https://export.arxiv.org/api/query?search_query=all:%22spherical+code%22&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending HTTP 200 285841 bytes sha256 bb7e026c08c525ef0187acea21ff5d8c6b21cd70f593e0ae48ee81f4b515054f
2026-11-25T12:15:00Z https://export.arxiv.org/api/query?start=0&max_results=200&sortBy=submittedDate&sortOrder=descending&search_query=all:%22Tammes+problem%22 HTTP 200 29890 bytes sha256 bd86671b1194e0de36f133ae324d654455907a48afb6f12bb82b65fcc4036784
2026-11-25T12:15:03Z https://export.arxiv.org/api/query?start=0&max_results=200&sortBy=submittedDate&sortOrder=descending&search_query=all:%22minimal+polynomial%22+AND+%28all:spherical+OR+all:sphere+OR+all:Tammes%29 HTTP 200 6221 bytes sha256 eb255b4d288b0853d8f2475ead7b0f18e16aea4c3f49372aa009ee7008938200
2026-11-25T12:15:07Z https://export.arxiv.org/api/query?start=0&max_results=200&sortBy=submittedDate&sortOrder=descending&search_query=all:%22table+of+spherical+codes%22+OR+all:%22circles+on+a+sphere%22+OR+all:%22points+on+a+sphere%22 HTTP 200 380358 bytes sha256 fecca9fc8daa9171bb579a4ec5ed413f0e7a2ae9468a330c8cc4d61f020b93ad
2026-11-25T12:15:15Z https://export.arxiv.org/api/query?start=0&max_results=200&sortBy=submittedDate&sortOrder=descending&search_query=%28all:%22spherical+codes%22+OR+all:%22spherical+code%22+OR+all:Tammes%29+AND+%28all:exact+OR+all:algebraic+OR+all:certified+OR+all:rigorous%29 HTTP 200 195818 bytes sha256 92bacfb2e3c56a3d72bba11c6a203d3642f2039daa0a8e96356b05e65a3838fc
2026-11-25T12:16:22Z https://dspace.mit.edu/handle/1721.1/153543 HTTP 200 598314 bytes sha256 000b849f4b81ef0452d344d7e87cfb44a259a2e48f515a752946ea9d3430bd05
2026-11-25T12:16:22Z https://dspace.mit.edu/handle/1721.1/142661 HTTP 200 565968 bytes sha256 8fce6792e19ff6608c85dc42651ce71afb4098a9c7fd968d167b0ad6c03ea307
2026-11-25T12:16:23Z http://neilsloane.com/packings/ HTTP 200 32225 bytes sha256 6f48b8820b32ae1a6e1ff2484f31b868233665a01fab28470bcc8b706bf1cbac
2026-11-25T12:16:23Z http://www.hars.us/Papers/Numerical_Tammes.pdf HTTP 200 13927128 bytes sha256 e8f3294221be444c2513b22f937ea143f7e32d050a6e41c0c7b67c3576e84609
2026-11-25T12:16:25Z https://doi.org/10.1107/S0108767390011370 HTTP 403 5545 bytes sha256 5e7fc6d40d54e65c47a0e2c421cc74c892cb900c4d7ac084bb30b32960be6cf9
2026-11-25T12:16:25Z http://www.buddenbooks.com/jb/pack/sphere/intro.htm HTTP 403 5607 bytes sha256 94aa33ec60b28f1cf70f4f9db46345306e271165285e8b39beaf1a3dfd3a452d
2026-11-25T12:17:07Z http://web.archive.org/cdx/search/cdx?url=buddenbooks.com/jb/pack/*&output=txt&collapse=urlkey&limit=400&fl=original,timestamp,statuscode,length HTTP 200 5720 bytes sha256 d55bc0dd9d4644daaa0ac49fb59d574da59bbe761d7858f3496341a2527081ca
2026-11-25T12:17:32Z http://web.archive.org/web/20071211003746id_/http://www.buddenbooks.com:80/jb/pack/sphere/minpoly.htm HTTP 200 2646 bytes sha256 45cefc282870258efbdd4696b4a6487ccb79483d915c336ec8031783bc0fd357
2026-11-25T12:17:35Z http://web.archive.org/web/20071213090233id_/http://www.buddenbooks.com:80/jb/pack/sphere/u_algebr.htm HTTP 200 1437 bytes sha256 3495c9144804652857e33372f7e8db6913fcbc69ad00e7aa6b276c6a86c0f5c1
2026-11-25T12:17:40Z http://web.archive.org/web/20071213090238id_/http://www.buddenbooks.com:80/jb/pack/sphere/uu.txt HTTP 200 2476 bytes sha256 be78ec254c6fec1b1d2c426d4cd2c680c90a65b6753ca1beecbe94069c60aa7e
2026-11-25T12:17:43Z http://web.archive.org/web/20071208205945id_/http://www.buddenbooks.com:80/jb/pack/sphere/intro.htm HTTP 200 3586 bytes sha256 dff14e64fa73637be9b3359d779089dfc597e3be004064f3acc0732b8544c3b5
2026-11-25T12:17:45Z http://web.archive.org/web/20071208205940id_/http://www.buddenbooks.com:80/jb/pack/sphere/data.htm HTTP 200 936 bytes sha256 a061336cecce71d7fe4c19ee06770c9691c3b6bb3179e599a653a21d1a8f12bc
2026-11-25T12:17:48Z http://web.archive.org/web/20071213090222id_/http://www.buddenbooks.com:80/jb/pack/sphere/exist.htm HTTP 200 1119 bytes sha256 5246f6e7dfc44abc618eace235fe59f2514fb289b547260e295de8f46a098895
2026-11-25T12:17:50Z http://web.archive.org/web/20071213090226id_/http://www.buddenbooks.com:80/jb/pack/sphere/howfound.htm HTTP 200 1611 bytes sha256 9c04a6765fa503515c4d3d1680142d0ebc014c581ab763e19a32eee445538491
2026-11-25T12:18:04Z http://web.archive.org/cdx/search/cdx?url=buddenbooks.com/jb/pack/sphere/uu.txt&output=txt&fl=timestamp,statuscode,digest,length HTTP 200 171 bytes sha256 357d7bff98f94dad78553c3c89a68a6bcecc8cbb925b9b4c636b679b25e42a36
2026-11-25T12:18:08Z http://web.archive.org/cdx/search/cdx?url=buddenbooks.com/jb/pack/sphere/minpoly.htm&output=txt&fl=timestamp,statuscode,digest,length HTTP 200 1764 bytes sha256 7c8a858bfb9481edbb2fbdb12847852ee14c1185123ff406fd52af6a43786676
2026-11-25T12:18:10Z http://web.archive.org/web/20080905171755id_/http://www.buddenbooks.com/jb/pack/sphere/toggles7.pdf HTTP 200 123163 bytes sha256 fdff90f1fd20263dd82d138f454bc931817299246f155fa69b48fb0c7bc3480f
2026-11-25T12:18:54Z https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns HTTP 200 41275 bytes sha256 14116fdc3a66e9986259157106247b8e18677b4633954fe60838419a683c67eb
2026-11-25T12:18:54Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/issues?state=all&per_page=100 HTTP 200 2 bytes sha256 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
2026-11-25T12:18:55Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/releases?per_page=20 HTTP 200 7625 bytes sha256 adebce47c7e056d1e93787bac2233de074e30050a27484965d7fc1f39e91585e
2026-11-25T12:18:55Z https://api.github.com/search/repositories?q=tammes&sort=updated&order=desc&per_page=100 HTTP 200 239368 bytes sha256 612932ef6835971df24ebf335de023d469903f3973cd86563d22abb8183ac8f3
2026-11-25T12:18:57Z https://api.github.com/search/repositories?q=%22spherical+codes%22&sort=updated&order=desc&per_page=100 HTTP 200 113605 bytes sha256 8fe3545d9eebd33a79fc7b56c0c8cd5b4b0cf4af09bd2853ff1dfd6bfb76688c
2026-11-25T12:19:13Z https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns/spherical-codes-cohn-table HTTP 200 8215 bytes sha256 9b1d0c18afa6fffd0e7417a706e7ce8aaa6da6cf411ee4bcc45f57b22678d5f2
2026-11-25T12:19:13Z https://api.github.com/repos/chrispbsmolen/spherecert/git/trees/HEAD?recursive=1 HTTP 200 9735 bytes sha256 8ca4f074876040f6990421975bee328ab3bfa034194268c3ae969c3de03bf1f6
2026-11-25T12:19:13Z https://api.github.com/repos/Volkopat/Spherical-Codes-Records/git/trees/HEAD?recursive=1 HTTP 200 43334 bytes sha256 9080e1d6e2eceab5b62741971e700bca3bac972d10af96bdc0330fab04169d7f
2026-11-25T12:19:14Z https://api.github.com/repos/maxime-fleury/open-problems-lab/git/trees/HEAD?recursive=1 HTTP 200 68431 bytes sha256 d799333730a0b6216f3034b426402501381f261bd6b22e4d22835eced5b695df
2026-11-25T12:19:33Z https://raw.githubusercontent.com/chrispbsmolen/spherecert/HEAD/README.md HTTP 200 6560 bytes sha256 21132b4ae4b3968338e51dd67704f63824a0063b2b5f00e57936efd3172cbb3d
2026-11-25T12:19:33Z https://raw.githubusercontent.com/chrispbsmolen/spherecert/HEAD/results/exact_value_entries.csv HTTP 200 3213 bytes sha256 3747c12ab1e3dfeb57f4e170b9ff5f1f2e153ec33250e1a3e265def01e3d0e2c
2026-11-25T12:19:33Z https://raw.githubusercontent.com/chrispbsmolen/spherecert/HEAD/results/poly_checks.csv HTTP 200 14471 bytes sha256 dff387b2b5881eff314e595c093b000b482ac6a2c70191c2554ce70b26fb19f4
2026-11-25T12:19:38Z https://grep.app/api/search?q=600943707809825894724619744721 HTTP 429 25098 bytes sha256 484911cabcea264df9e0c4e6de773f99acad4f552cf86ef66a6bda711fa0b4a4
2026-11-25T12:19:43Z https://sourcegraph.com/.api/search/stream?q=600943707809825894724619744721&v=V3&t=literal HTTP 200 18802 bytes sha256 771ce7569fa16e3e87c4dc2a951ff7e884ce3b025b363d349d1cde755d5e2203
2026-11-25T12:20:22Z https://api.openalex.org/works?search=tammes%20problem&filter=from_publication_date:2024-11-25&per-page=100&select=id,title,publication_date,doi HTTP 200 24713 bytes sha256 7f5185542558db7047aecd0ed8ae29c3d58782b452d399bff06035e910f4068c
2026-11-25T12:20:23Z https://api.openalex.org/works?search=%22spherical%20codes%22&filter=from_publication_date:2024-11-25&per-page=200&select=id,title,publication_date,doi HTTP 429 253 bytes sha256 5ad8e164917a3ee2d25259ef79abb5a4222f95bee0546662b8b67dbf5013c2d1
2026-11-25T12:20:23Z https://api.openalex.org/works?search=%22circles%20on%20a%20sphere%22%20packing&filter=from_publication_date:2024-11-25&per-page=100&select=id,title,publication_date,doi HTTP 429 253 bytes sha256 4e5e704a5e4afeb22a9163b77f037c0dbf09186b8b5e47cea970aad52195c2a1
2026-11-25T12:20:31Z https://zenodo.org/api/records/24398923 HTTP 200 6249 bytes sha256 b70d7be41be740fcaaf3b84273709e7f17461d590652b8a00bc4daffe1d3b314
2026-11-25T12:21:30Z https://github.com/arhancanli/quantavane-spherical-codes/releases/download/census-preprint-2026-11/census_preprint_2026-11.pdf HTTP 200 356335 bytes sha256 31ebcf19c0ce5583270f2b8611d9978b8cc160760800a92484e49c66fcd0921d
2026-11-25T12:21:40Z https://api.github.com/search/repositories?q=spherical+codes+minimal+polynomial+in:name,description,readme&sort=updated&order=desc&per_page=100 HTTP 200 563902 bytes sha256 1a905ed3b2076d34542b737001ac0907c05683d6f4bf94737cf24512a7e176b4
2026-11-25T12:21:44Z https://api.github.com/search/repositories?q=spherical-codes.org+in:name,description,readme&sort=updated&order=desc&per_page=100 HTTP 200 564547 bytes sha256 283baf19f21359bf45abaa74ff5ca94a47b477722f6e9655abf57279c6b4a118
2026-11-25T12:21:48Z https://api.github.com/search/repositories?q=tammes+polynomial+in:name,description,readme&sort=updated&order=desc&per_page=100 HTTP 200 38588 bytes sha256 b0ba9f6259fd9fe295a58a40273902c82c4033a3c7f3e6cc7d832178bc4f16c2
2026-11-25T12:22:04Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-18-calgulbenkian-98d6ad8f/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:05Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-18-calgulbenkian-b2aaa05c/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:05Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-18-calgulbenkian-bb2ef11f/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:06Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-18-calgulbenkian-fcb7516b/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:06Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-23-mjtechguy-23ad10a0/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:06Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-10-25-abshalom-dayan-f1478e6a/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:07Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-11-01-benmeadows-38ad0da4/CLAIM.md HTTP 404 14 bytes sha256 d5558cd419c8d46bdc958064cb97f963d1ea793866414c025906ec15033512ed
2026-11-25T12:22:07Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-knowns/spherical-codes-cohn-table/2026-11-08-benjamin-meadows-a796ba15/CLAIM.md HTTP 200 2822 bytes sha256 aa02a94a5883e7b9209754abe752abcd98603cba03730df0edca130f850190f7
2026-11-25T12:22:16Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/231eecb4701d0b8b3070308cef44aab829014070?recursive=1 HTTP 200 5696 bytes sha256 b9f408c809a3aba9584f8406000ef8baa494ac459a467178d9b5175c3a29f380
2026-11-25T12:22:16Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/95298cb50501dad38dbd07eb192ca33715a25a4a?recursive=1 HTTP 200 6186 bytes sha256 1d26c567503907049b85083baa6c1f0260451b5f792e1fbaeb17a3d9c014f343
2026-11-25T12:22:17Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/9ae537bfde8538582ff92c6035d64cc534d6f495?recursive=1 HTTP 200 6186 bytes sha256 fea039706b55bb0390abd4ef38b495cf7faf5e7a4ab2aea9e8c56e3f563c4db5
2026-11-25T12:22:17Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/4be84348ee467d0d337b6aef358f0a2fbc4b3bfa?recursive=1 HTTP 200 7611 bytes sha256 8afae0ab9c87cb7618cddfb09a9fb7adc0ddf25dd5abe2daf8ca7f5dc5723abd
2026-11-25T12:22:18Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/db05f007f8d53e97a087e0458a1a610fcf9954fe?recursive=1 HTTP 200 7571 bytes sha256 802556980ffb463a6d56d3f8fa692293dfa4e9230547fbe01ed0938e53e8a2ed
2026-11-25T12:22:18Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/e626c3f87b7489635b889afecbaf02274b949558?recursive=1 HTTP 200 6623 bytes sha256 14713dffd9d046a2215c78f450b71a937250590b2492da7317cbd452de8ee7e7
2026-11-25T12:22:18Z https://api.github.com/repos/elder-plinius/V3R1T4S/git/trees/b9853884f96834140740388315105e274ade6882?recursive=1 HTTP 200 9758 bytes sha256 71a07bc1fd16954b5fc454ece6b0055f8241ba2f34f0c39f73cb4eefb1d81adf
2026-11-25T12:23:45Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/commits?path=certify/paper_v9/recog/out_all/d3_n33.json&per_page=20 HTTP 200 5072 bytes sha256 664bd627546b643270240313d40ed03e42c13fbad4a612aff3ff016e725c818a
2026-11-25T12:23:46Z https://sourcegraph.com/.api/search/stream?q=timeout:47s+600943707809825894724619744721+patternType:literal&v=V3 HTTP 200 9336 bytes sha256 3870a67510c755c5bc2321113ca724af440992dd2b732bc5c53e99565e847884
2026-11-25T12:24:38Z https://doi.org/10.1017/S0305004100060485 HTTP 200 1085850 bytes sha256 1132fe3efeabb6885fc6d9362f54d33c62f7070b5a28e71937f491cd95699b53
2026-11-25T12:24:39Z https://doi.org/10.1098/rspa.1991.0046 HTTP 403 5774 bytes sha256 3c4cda92cdd5756c271b4de21e88a96a2f2a2a2d5601d678ffbe66c4876a9c05
2026-11-25T12:26:32Z https://api.github.com/search/repositories?q=%22spherical-codes.org%22+in:readme,description&sort=updated&order=desc&per_page=100 HTTP 200 61022 bytes sha256 c0e701854bdfb36f2f4f46e8a11b9859e7c6ade083e9d407309870d3536c0365
2026-11-25T12:26:33Z https://api.github.com/search/repositories?q=%22minimal+polynomial%22+%22spherical+codes%22+in:readme,description&sort=updated&order=desc&per_page=100 HTTP 200 5529 bytes sha256 bbe79098a2effc30bffc91078cb22a219d88989c380d0472cb007847370c634c
2026-11-25T12:26:34Z https://api.github.com/search/repositories?q=%22minimal+polynomial%22+tammes+in:readme,description&sort=updated&order=desc&per_page=100 HTTP 200 5041 bytes sha256 a8bd27a1b1c4881ef0e7254349d0e553ce040d5b8439105d393707e27098901a
2026-11-25T12:26:44Z https://raw.githubusercontent.com/antoine-olivier/research-register/HEAD/README.md HTTP 200 13436 bytes sha256 e4d560ea7b0099c297380d7488728e0f8cea6247dae1d7baa291f7235336e081
2026-11-25T12:26:45Z https://raw.githubusercontent.com/wkusner/kisscrit/HEAD/README.md HTTP 200 6500 bytes sha256 c1cc5c9e40c8bed379c486da68cc4ecaf1a5c90dfb742af79536d33fade13f9c
2026-11-25T12:26:45Z https://raw.githubusercontent.com/EG-Shiva/Uncharted/HEAD/README.md HTTP 200 6866 bytes sha256 d6a9083d1806d2b425251c32934920639ddce1128b1c5694d04467a03f171b60
2026-11-25T12:26:45Z https://raw.githubusercontent.com/matevz-kovacic/active-model/HEAD/README.md HTTP 200 9502 bytes sha256 2b6492b39e9cefefd32d43e0fc388951f7001668d825a7fdaf1ed5be7b5e5e0c
2026-11-25T12:26:46Z https://raw.githubusercontent.com/TheBenMeadows/packing-records/HEAD/README.md HTTP 200 29167 bytes sha256 1188be221d4920586995a3ce127d7a9666a0bbe3eaa9be46b96bccf30f1257f2
2026-11-25T12:26:46Z https://raw.githubusercontent.com/antoine-olivier/antoine-olivier/HEAD/README.md HTTP 200 4426 bytes sha256 0e2fc164c3884c5464d27b7eb3d7903c5de843a0c40f8e2270e138300ba4dcfd
2026-11-25T12:32:43Z https://zenodo.org/api/records?q=tammes&sort=mostrecent&size=25 HTTP 200 193067 bytes sha256 a8677299fb1db984450109c1505d3807f610f25821ea375ed898f7871c52228b
2026-11-25T12:32:46Z https://zenodo.org/api/records?q=%22spherical+codes%22&sort=mostrecent&size=25 HTTP 200 638637 bytes sha256 b6be74d129952e694851226fbd1f56407c73596b86db9e7c0f62ffdc8b5fd4c7
2026-11-25T12:32:50Z https://zenodo.org/api/records?q=%22minimal+polynomial%22+AND+%28tammes+OR+%22spherical+code%22+OR+%22spherical+codes%22%29&sort=mostrecent&size=25 HTTP 200 513 bytes sha256 62da473f0601361af5fc35567613b0a524aa8253607c9226d5989c763f68c513
2026-11-25T12:33:00Z https://zenodo.org/api/records/24414185 HTTP 200 18968 bytes sha256 a6967f2e308548875c9c5d4ba28d6f745c2e1b56918f8d8fb3eb33bb8fda9adf
```

## Conclusion

The status page was read (twice 200): row (3,33) lists cosine 0.806397613648, no polynomial, no star. Every source
named for this check that could be read is negative, two of them in so many words (`# u33 -- u37  unknown`;
"no polynomial of degree <= 30"); the three unread ones are two papers of 1991 and bulk data that mirrors the table.
The repo's trophy case, accepted results and 575 open pull requests hold neither this row nor a result of this kind.
The polynomial does not follow from any listed one. Within the limits of section 8, the polynomial of
`result/polynomial.txt` is not public, and the claim's own novelty condition, "adds a polynomial the table lacks",
holds at 2026-11-25T12:09:36Z. Item 12 of CLAIM.md should name the third file of section 4.

pass: true
