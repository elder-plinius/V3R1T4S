# NOVELTY verdict: constant-weight-codes, cell A(76,14,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:58:53Z

## Object size (own check, written from the definition)

I wrote my own checker (checkobj.py in my scratch folder) from the definition before looking at anything in verify-it-yourself/. I did not open verify-it-yourself/ at any point in this review.

```
402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6  object/A-76-14-8-90words.txt
M 90 distinct 90
weights [8]
min dist 14
```

So M = 90, length 76, weight 8, minimum distance 14. The sha256 matches the brief.

## 1. Brouwer's table

One plain curl request, started at 2026-12-07T20:52:37Z:

```
http=200 size=131721
date: Mon, 07 Dec 2026 20:52:38 GMT
content-length: 131721
last-modified: Mon, 07 Dec 2026 13:02:33 GMT
etag: "20289-6620ad6d773bf"
60020fb9c3d685ffd3a7e27b85a04725c9c4d23b1bdd0feac9a6c494a6bb1d14  andw.html
```

This is the same page version that the-record-we-beat/RECORD.md records (same Last-Modified, ETag, length and sha256).

"Values of A(n,14,8)", n = 61 to 76, as printed in the page source:

```
<td>57-61</td><td><a href="cwc/d14/a62.14.8.58">58</a><sup>Sa</sup>-62</td><td>63.</td><td>72.</td>
<td>-73</td><td>-74</td><td>-75</td><td>-76</td>
<td><a href="cwc/d14/a69.14.8.77">77</a>.<sup>Bo</sup></td>
<td>-78</td><td>80<sup>s</sup>-87</td><td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

- A(76,14,8): the cell is `-95`. It has no lower bound of its own and the upper bound is 95. Monotonicity in n (appending zero coordinates) gives A(76,14,8) >= A(72,14,8) >= 89. The other cells give less: 80 at n = 71 (label s), 77 at n = 69 (Jordan Boisclair, label Bo), 72 at n = 64 (AG(2,8)), 63 at n = 63, and 58 at n = 62 (Ankan Sadhu, label Sa).
- A(76,14,68): the page does not print weights above n/2. By complement it equals A(76,14,8), so the bound is the same: 89 by monotonicity, upper bound 95.
- The only d = 14 note for this region is "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." The other notes cover n ≤ 64 (PG(2,7), AG(2,8), S(2,4,25) and so on), A(65,14,9) = 520 from S(3,9,65), and A(37,14,9) = 37 and A(36,14,9) = 28 from a 2-(37,9,2) design.
- A(n,14,7) and A(n,14,9) near n = 75 to 77 are not printed. The main d = 14 table stops at n = 32. A(n,14,7) = floor(n/7), because weight-7 words at distance 14 have disjoint supports, so A(75,14,7) = 10.
- Labels in this region: SHP is Smith, Hughes and Perkins (EJC 13, 2006). MS is Montemanni and Smith (IEEE Trans. IT 55, 2009). Bo is Jordan Boisclair (emails 2026). Sa is Ankan Sadhu (email 2026-07-25). s means a shortened code.

## 2. arXiv

- arXiv:2608.13906 (Echols, v1 only, 2026-08-14), PDF read in full as text. Table 1 has 124 cells. Its only d = 14 cells are (29,14,13), (30,14,13), (34,14,14) and (38,14,14). It has no row for (76,14,8), and the number 76 appears only as a code size for (27,10,8).
- arXiv:2607.19550 (Lysenstoen, v1 only, 2026-07-21), PDF read. It covers only d = 6 cells: A(18..28,6,w). It gives no value for this cell.
- Newer papers. I ran an arXiv API query for constant-weight-code titles and abstracts sorted by date (HTTP 200) and a second query for packings, partial linear spaces and block size 8 (HTTP 200). Of the 2025-2026 hits, I read these PDFs: 2611.24958 (thirteen improved codes, cyclic orbit certificates), 2610.24025 (prescribed-automorphism search), 2603.00174 (Rosin) and 2611.03682 (kissing numbers). None of them contains the token 76 or a (14,8) cell. The other hits (Steiner systems, set packing approximation, insertion-deletion bounds and so on) give no code tables for this cell.
- A web search for the quoted string "A(76,14,8)" with "constant weight code" returned "No results found."

## 3. The V3R1T4S repository (read only, plain requests, no git or gh)

- TROPHY_CASE.md on main (HTTP 200, 31306 bytes): no row for any A(n,14,8) cell and no row matching "A(7x,14".
- known-knowns/constant-weight-codes/ on main (contents API, HTTP 200): 10 folders. I read each README.md title (all HTTP 200). They are Delsarte LP upper bounds for A(33,14,14), A(35,14,14), A(35,12,12), A(36,12,12), A(29,6,11), A(29,6,12), A(29,6,13) and A(29,6,14), plus A(45,8,7) >= 1913 and A(27,8,10) >= 1740. None is this cell.
- Pull requests. Page 1 of the pulls API (state=all, 100 PRs, numbers 1365 down to 1261) has no title or body matching 76,14,8 or (14,8). The Link header shows 14 pages. The unauthenticated core rate limit had 6 requests left, so I did not page through the rest. I used the GitHub search API instead, which covers every open and closed issue and PR of the repository. The query "76,14,8" gave total 0. The query "14,8" with "constant" gave total 0. The query "A(76" gave 11 hits, all for other targets: covering designs C(85,24,3) <= 76, A(24,10,10) >= 76, A(31,14,14) >= 75, and other families. No existing or pending claim on A(76,14,8) was found.

## 4. Derived codes

(a) Hosted codes. I downloaded each once (all HTTP 200) and checked them with my own loader (hosted.py):

```
39-8-14-10.cod n>=39 M=10 ... 48-8-14-19.cod n>=48 M=19   (weights [8], mindist 14)
a51.14.8.26  n>=51 M=26 weights=[8] mindist=14
a62.14.8.58  n>=62 M=58 weights=[8] mindist=14
a69.14.8.77  n>=69 M=77 weights=[8] mindist=14
a30.14.9.10  n>=30 M=10 weights=[9] mindist=14
a32.14.9.12  n>=32 M=12 weights=[9] mindist=14
```

- Zero-padding the weight-8 codes to length 76 gives at most 77.
- The page hosts no weight-7 codes. Lengthening the trivial A(75,14,7) = 10 code with an all-ones coordinate gives 10.
- No weight-9 code at length 77 or weight-8 code at length 77 is listed or hosted. The hosted weight-9 codes have 10 and 12 words, and shortening them gives at most 12.
- The S(3,9,65) code A(65,14,9) = 520 (not hosted), padded and shortened on a coordinate of its support, gives the 520*9/65 = 72 blocks through a point. That is AG(2,8) again, so 72.
- No file is hosted for the 89-word A(72,14,8) code. Its size by padding is 89.

(b) Constructions on the page. Deleting coordinates and truncating can never increase the size of a code. So only parent codes with at least 90 words can reach 90.

- AG(2,8), A(64,14,8) = 72: padded, 72.
- PG(2,8), A(73,16,9) = 73: padded by 3 and each line truncated to 8 points, 73.
- PG(2,9) minus a Baer subplane, A(78,16,9) = 78: deleting 2 coordinates leaves at most 78.
- AG(2,9), A(81,16,9) = 90, 9-point lines. Five points must be deleted. A line survives, truncated to 8, only if it contains at most 1 deleted point. ag29.py builds AG(2,9) over GF(9), checks 90 lines with every pair of points on exactly one line, and tries every 5-point set containing two fixed points. AGL(2,9) is 2-transitive, so this covers every 5-point set. Output: `5-sets tried 79079 kept-line histogram [(89, 35), (85, 2520), (84, 8820), (82, 42000), (80, 25704)]`. The maximum is 89, reached by the 35 = C(7,3) collinear sets. The table's 72-point construction padded to 76 also gives 89.
- Whether that 89-word code takes a 90th word by choosing the truncation points well (ag29_add.py, ag29_add_max.py). A new weight-8 word must have every pair of its points either on the deleted line or on a 9-point line truncated at one of the two points, with no three of its points on a surviving line. An exhaustive search over the 76 points gives `valid 8-sets: 0 largest valid set size: 6`. So 89 is the most this route gives.
- PG(2,9), A(91,18,10) = 91, 10-point lines. Delete 15 points and keep lines with at most 2 deleted points. A dynamic program over the incidence and pair equalities (planedp.py) gives at most 90 kept lines. Ninety kept lines would mean exactly one line ℓ with at least 3 deleted points. Then the other m = 15 - k >= 5 deleted points form an arc whose C(m,2) secants all meet ℓ in its 10 - k = m - 5 points outside the deleted set. Each such point lies on at most floor(m/2) secants. But C(m,2) > (m-5)·floor(m/2) for every m, so this is impossible. Ninety-one is ruled out because a 15-arc does not exist (the largest arc in PG(2,9) has 10 points). Result: at most 89.
- A(99,16,9) = 132 (Mathon). The code is regular: 132*9 = 99*12 and floor(98/8) = 12. Deleting 23 coordinates, the counting bound in bounds.py gives at most 72.
- A(135,22,12) = 135 (Mathon), regular of degree 12. Deleting 59 coordinates and keeping words with at most 4 deleted gives at most 89 by the counting bound.
- A(90,18,10) = 81 and A(82,18,10) = 41 have fewer than 90 words.

(c) Other bounds. The Johnson-type bound is floor(76/8 * floor(75/7)) = floor(76*10/8) = 95, which equals the table's upper bound. Since 90 <= 95, the claim does not exceed the upper bound.

Largest value found or derived for this cell: 89.

## Problems found

None that affect the verdict. One limitation: I read the pull request list only for its first API page (100 of about 1365 PRs) because of the unauthenticated rate limit. The remaining PRs were covered by the repository-scoped GitHub search, which found nothing for this cell.

## Reasoning

M = 90 is strictly greater than every value I found or derived for A(76,14,8) and for the mirror cell A(76,14,68). The table cell has no lower bound, 89 follows by monotonicity, 77 and 72 come from padding the hosted and listed codes, and every AG(2,9), PG(2,8), PG(2,9), Baer and Mathon derivation gives at most 89. Neither Echols, Lysenstoen nor any newer arXiv paper I found lists this cell. V3R1T4S has no existing or pending claim on it. M is also not above the upper bound 95. The margin over the trivially derived 89 is one word.

pass: true
