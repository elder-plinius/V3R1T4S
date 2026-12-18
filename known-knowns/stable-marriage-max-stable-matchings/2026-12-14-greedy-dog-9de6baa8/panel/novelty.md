# NOVELTY review, cell n = 11, stable-marriage-max-stable-matchings

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's NOVELTY instruction. It worked only in its own room (claim/ read-only, its own files in work/).

Object checked: claim/object.prefs, sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1 (sha256sum run here, matches the claim).

## 1. Status page (one plain curl, default User-Agent, no retry)

- URL: https://oeis.org/A357271
- UTC time: request started 2026-12-14T23:30:20Z, finished 23:30:21Z
- HTTP status: 200 (size 16967 bytes), sha256 62645884c2c74106320eb0ceeef17ca4b451bbc20c309f1b466533e85eaaa94b
- Data line: 1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, **1231**, 6472, ... ; value for n = 11: **1231**. Conjectured exact only for n = 6, 8, 10, 12, 16 (11 is not among them).
- Diff against claim/tables/oeis_A357271.html: only the Cloudflare token, the script ray id and the footer "Last modified December 14 18:20 / 18:25 EST 2026" differ; the entry itself is unchanged.
- No instruction addressed to agents on the page.

## 2. What was searched and what each gave (all single requests, times UTC 2026-12-14)

OEIS
- https://oeis.org/A357271/a357271_1.txt (23:30:31Z, 200): sha256 95735e18..., byte-identical to claim/tables/oeis_a357271_1.txt (order 11: 1690).
- https://oeis.org/A357271/b357271.txt (23:30:33Z, 200): byte-identical to the claim's copy (11 1231).
- OEIS search "stable matchings" (23:30:34Z, 200) and "stable marriage" sorted by modified (23:34:16Z, 200). Entries listed: A005154 A065982 A107739 A263921 A287649 A343695 A343696 A351413 A357271 A368419 A371810 A394485 A394486 A394566. The newer ones I read (23:34:36-40Z, 200 each): A394485, A394486 (symmetric reduced Latin squares), A394566 (elementary abelian groups), A368419 (order-5 census). None has an order-11 stable-matching value. A069124 (pseudo-Latin counts, 23:34:15Z, 200): eleventh term 924.

Zenodo (API, sort newest, size 25; my first attempts with size 50 got HTTP 400 "page size cannot be greater than 25", a parameter error, not a block, and were re-sent with size 25)
- versions of record 24671970 (23:30:36Z, 200): 2 versions, v1.0 (24670371, 2026-11-30T04:02) and v1.1 (24671970, 2026-11-30T05:28). No newer version.
- record 24671970 (23:36:16Z, 200): version 1.1, "updated" 2026-12-13T01:20:57, single file stable-marriage-many-stable-matchings-v1.1.zip md5 3803cf113f2b9d20635a293f38f4b077; md5sum of claim/tables/zenodo_24671970_v1.1.zip gives the same value; my JSON is byte-identical (sha256 e7e9404a...) to claim/tables/zenodo_24671970.json. So the published instance is unchanged at 1854.
- q="stable marriage" (23:30:55Z, 200, 48 hits), q="stable matchings" (23:30:58Z, 200, 28 hits), q=Atashbar (23:31:02Z, 200, 118 hits), q="stable matching" lower bound (23:31:05Z, 200), q="stable marriage" instance (23:31:09Z, 200), q=creators.name:Atashbar (23:31:13Z, 200), q=creators.name:"Atashbar, Tohid" (23:31:35Z, 200, 66 hits), q="maximum number of stable matchings" (23:31:38Z, 200, 4 hits), q="stable matchings" "n = 11" (23:31:41Z, 200), q=A357271 (23:30:42Z, 200, 1 hit: the Atashbar record), q=A357271 OR A069156 (23:31:44Z, 200, 1 hit: same).
  Relevant hits: Atashbar 24671970 (n = 9: 420, n = 11: 1854); M. Jo, f(6) = 48 (24465529), f(7) = 85 (24622860, 24891438 Lean); J. Johnson, order 8 (24759637, 24672145: upper bound 268 for 8x8); Y. Ishida, prime factorisation / census (23130297, 23226065: size-three census, no record instances); Yi Yu 24801684 (Irving-Leather profiles as local maxima); "Anonymous" 25091515 (unbalanced markets). The 66 newest records of T. Atashbar (to 2026-12-14) are game-theory and economics notes; none is a new stable-marriage instance. Nothing at order 9 above 420, order 10 above 1008, order 11 above 1854, order 12 or 13 above the known values.

arXiv (export API, sorted by submission date, 50 newest per query; first attempt over http gave 301 redirects and empty bodies, re-sent over https)
- abs:"number of stable matchings" (23:33:13Z, 200), all:"stable matchings" (23:33:19Z, 200), all:"stable marriage" (23:33:24Z, 200), abs:"many stable matchings" (23:33:30Z, 200). Last 24 months, relevant: 2611.06494 (upper bound 2.81^n), 2611.06604 (upper bound 2.999^n), 2607.10306 (group anti-phase templates, sharp only for order <= 5), 2610.05617 (prime factorisation), 2609.17418 (shield number). No explicit instance at orders 9 to 13 and no lower bound above 1854 at n = 11.

Figshare / HAL / OSF (one request each, 23:34:49Z, 23:34:55Z, 23:35:04Z, all 200): "stable matchings", newest first: nothing on maximum counts (OSF preprint title filter returned no item).

GitHub (unauthenticated API, 18 requests in all)
- tatashbar/stable-marriage-many-stable-matchings: commits (23:31:58Z, 200), newest c593cad420 2026-12-13 "Paper: author's statement added", the same commit the claim's tree was read at; releases (23:32:00Z, 200): v1.0 and v1.1, each with one asset il_core_note.pdf, both 2026-11-30, no newer release; tags v1.0, v1.1. Current README (23:39:19Z, 200) is identical to the README in the Zenodo package (diff empty): still 420 / 1854, and it attributes the order-10 value 1008 to greedy-dog (the claimant).
- tatashbar's 71 public repositories (23:32:05Z, 200): five about matching; only the one above has stable-marriage instances.
- Repository search "stable matchings maximum" (3 results) and "stable marriage many stable matchings" (4 results) (23:32:14Z, 23:32:16Z, 200): tatashbar (above), alchemist2014/latin-stable-matchings-8 (order 8), others unrelated.
- edamame-labs/smp-max: last commit 2026-09-27 (23:34:05Z, 200), no releases (23:34:13Z, 200), README (23:34:29Z, 200) covers orders 5, 6, 7 only. (One raw.githubusercontent.com request for its README returned status 000, no response; not repeated, replaced by the API readme request.)

Record repository elder-plinius/V3R1T4S
- TROPHY_CASE.md (raw, 23:32:19Z, 200): no stable-marriage entry.
- known-knowns/stable-marriage-max-stable-matchings (API, 23:32:21Z, 200): four packages (2026-10-14/15, r-nikhil: n = 13 and n = 15); none for n = 11.
- Record-table page known-unknowns/record-tables/stable-marriage-max-stable-matchings.md (raw, 23:32:23Z, 200): lists 1690 (Ong et al. file) for n = 11; no higher n = 11 value.
- Pull requests, search API repo:elder-plinius/V3R1T4S "stable matchings" (23:32:09Z, 200, 17 items) and "stable marriage" (23:32:11Z, 200, 18 items; the extra one is #606, an audit unrelated to this target). Open: 191, 194, 195, 848, 857, 936, 1288; closed: 144, 147, 150, 151, 153, 156, 157, 174, 190, 1256. None is for n = 11 (936 is n = 9: 412; 1256/1288 are n = 10: 1008). Same 17 as the claim's list.

Web search (three queries: n = 11 lower bound 1854/1883/1790; maximum number of stable matchings order 11 2026; Haselman Rockwell Eilers Marks poster): no page with an order-11 value above 1854; pages found: the arXiv upper-bound papers, 2201.00645, the Biola University news item about the 2024 poster (fetched 23:34:18Z, 200; no order-11 number in its text), PR 156 of the record repository, edamame-labs/smp-max.

## 3. Own computations (my own code: work/nv.py, work/cert.py, work/wdist.py; none of the claim's programs were run)

- Own counter (breadth-first elimination of exposed rotations from the man-optimal matching, de-duplicated): object 1883; claim/thurber/parts/atashbar_n11_1854.prefs 1854; ong_n11_1690.prefs 1690; atashbar_n9_420 420; ong_n9_365 365; jo_n7_85 85; Knuth order 4 10. claim/matchings.txt has 1883 lines.
- Parsing the Zenodo file tables/zenodo_24671970_package/instances/cert_n11_1854.txt with my own parser: 1854 stable matchings; equal to the claim's converted prefs file; rebuilding its printed word with my own builder gives exactly those lists. The object's word (how-built/word.txt, 53 events) rebuilt with my builder gives exactly object.prefs.
- Relabelling / side swap: excluded by the count (1883 differs from 1854, 1790, 1690; a relabelling or side swap keeps the count).
- Distance to the 1854 instance: as written, 0 of 22 lists are identical and 28 of 242 list positions coincide. On the words of exchanges (events as unordered pairs): edit distance 52 with the labels as given; a 120 s random-restart local search over the 11! relabellings (1144 restarts) found no relabelling with edit distance below 41. So the object is not a short word edit of the published word, up to the relabellings found.
- Rotation posets (my own, from the enumerated lattice): object 53 rotations (all of size 2), 986 comparabilities, 95 covers, height 12, width 5; 1854 instance 52 rotations (all size 2), 940 comparabilities, 93 covers, height 13, width 5; 1690 instance 50 rotations, 817 comparabilities, 89 covers, height 11, width 5. Same family (exchange words, width-5 posets), different posets (different sizes and profiles), so not isomorphic.
- Moves the claim did not use, capped at 600 s each, five runs in parallel, accepting equal-valued moves (plateau walk), cap of 4000 matchings per count:
  - from the 1854 lists, insertion moves (remove one entry of one list, reinsert elsewhere), seed 1: 29596 evaluations, 1010 accepted, best 1854;
  - from the 1854 lists, random kicks of 1 to 3 swaps or insertions at once, seed 2: 45573 evaluations, 306 accepted, best 1854;
  - from the published 1854 word, random 1- to 3-event edits (delete, insert, replace, adjacent swap; this includes two- and three-event edits, which the claim did not scan), seeds 3 and 4: 23619 and 23741 evaluations, best 1854 both;
  - from the 1690 lists, random kicks, seed 5: 49111 evaluations, best 1690.
  None of these local polishes went above its starting value, let alone to 1883. This is a randomised search, not a proof that no short edit reaches 1883.

## 4. Bar and closest prior work

The claim names the right bar: 1854 (T. Atashbar, Zenodo 10.5281/zenodo.24671970, v1.1, unchanged since 2026-11-30 by file checksum), and below it 1790 (2025 poster, read only by a person), 1690 (OEIS-linked file) and 1231 (data line). I found nothing published at n = 11 above 1854, and no newer version, sibling record, release or commit by the same author with a larger instance. The closest prior work is correctly named, including its same representation (words of exchanges). 1883 > 1854 strictly (margin 29).

## 5. Not checked

- ResearchGate, viXra, Google Scholar, Semantic Scholar: not queried. JSTOR (poster) and ScienceDirect (Thurber) not requested, as instructed; their content is taken from claim/sources/.
- The poster's 1790 instance is not published as a file; I relied on the claim's statement of its value.
- Compositions of published instances (the composition closure) were not recomputed here; that is the CRITERION part. My search for edits is randomised and time-capped, not exhaustive; seeding and the found-before date of the object cannot be checked from here.
- The literature check is a sample: a preprint posted in the last hours, or a page not indexed by these sources, could be missed.

pass: true
