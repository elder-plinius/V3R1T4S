# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,3)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:50Z

## Claim under review

N(3,11,3) >= 40824, object/N-3-11-3-40824words.txt. My own quick check (written from the definition, run before and without reading verify-it-yourself/): sha256 `83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e` (matches), 40824 non-comment lines, 40824 distinct, 0 lines failing the pattern 3 binary + 11 ternary digits. Pairwise distance is not part of this role and was not checked by me.

## 1. Live table

One plain curl request at 2026-12-01T03:35:43Z (start time from `date -u`):

- HTTP status 200
- Date: Tue, 01 Dec 2026 03:35:44 GMT
- Last-Modified: Thu, 26 Nov 2026 21:32:30 GMT
- Content-Length: 51985 (51985 bytes received)
- sha256 of body: `652d59273303e54edef4915dd5dbb076b42bfc3f66a3bc9057d49d2bbd4c03d4`, the same as the claimant's snapshot in the-record-we-beat/RECORD.md (same ETag "cb11-66134ae426095"), so the page has not changed since the claimant fetched it.

Axes: the header row of the d = 3 section reads `m\n`, and the text says "m indexing the rows and n indexing the columns" (m binary, n ternary). In the second d = 3 table (columns n = 8..14), row 3, column 11 is `<td>40095-52488</td><!--Codigo-->`. Lower bound 40095, upper bound 52488. 40824 > 40095 and 40824 <= 52488.

Notes covering this cell: "The bounds N(8,6,3) ≥ 6912, N(7,7,3) ≥ 10368, N(6,8,3) ≥ 15552, N(5,9,3) ≥ 23328, N(4,10,3) ≥ 34992, N(3,11,3) ≥ 40095 were announced by Código. All follow from the last two. No explicit construction was given." The HTML comment after that note gives "11T03D_D3_40095 ... (that is: 55 cosets of a 3^6 code given by the above)". The note is the page's only statement on this cell, and no comment on the page names a larger value or a larger coset count. The other recent item on the page, Jiang Chang's preprint (Nov. 2026), gives N(2,8,3) ≤ 1249 and N(2,11,3) = 26244, nothing for m = 3.

## 2. Sources the page names

- Forum post linked from the note (free1x2.com, t=27028&start=556): one plain request, connection timed out after 30 s (curl exit 28, status 000). I did not retry. One request to a web.archive.org copy returned 404. **I could not read the post.**
- The quinielandia blog page (todas-las-combinaciones-distancia-3): HTTP 200, 180233 bytes. Its current record table image (d3.PNG; rows D = binary "dobles", columns T = ternary "triples") shows row 03, column 11 = 40.095 (the older image 3.JPG shows 39.366). The page links an updated record archive D3.zip ("Actualizado el 27/03/2016", 115 files). One download: HTTP 200, 1625138 bytes, sha256 `89d3741f2e627d7cb7fe1273e4f6f12d8853392f6df3b84ef13a0ee8a0983c98`. Its only file for 3 binary and 11 ternary places is `D3/11T03D_D3_40095.txt` (dated 04-02-2011), with 40095 lines and 40095 distinct lines. The blog text and the archive do not mention 40824 or a 56-coset count.

## 3. Literature search (2025-2026)

arXiv API queries sorted by submission date, all HTTP 200, run around 2026-12-01T03:38Z:
- all:"mixed binary ternary": 4 results. The only coding paper is 1606.06930 (Litjens, 2016, upper bounds).
- all:"football pool": 2 results, 2504.01932 (semidefinite lower bounds for covering codes) and 2210.00531, both about covering, not packing.
- all:"mixed codes" AND all:ternary: 0 results.
- abs:"binary/ternary": 83 results. The 30 newest (2022-11 to 2026-11-25) contain no mixed-code packing paper.
- all:"mixed binary" AND ternary AND codes: 2 results, neither relevant beyond 1606.06930.
- au:Chang_Jiang AND ti:codes: 0 results; ti:"mixed binary": 25 results, all optimisation or physics. all:"two binary coordinates": 0. Jiang Chang's preprint is not on arXiv as far as these queries show. By its title and the page's note it is about upper bounds with two binary places.

Web search (`seek`) for "N(3,11,3)" and for mixed binary/ternary codes with d = 3 in 2026: it returned only Brouwer's page and the 1998 paper, plus a GitHub repository (AlexOnGidhup/improved-code-bounds) with mixed-code claims dated 25 Nov 2026. Its README (HTTP 200) claims N(2,12,7) and N(3,11,7) only, nothing at d = 3.

No source found gives N(3,11,3) > 40095.

## 4. V3R1T4S repository

- TROPHY_CASE.md on main (raw, HTTP 200, 31306 bytes): no row for mixed binary/ternary codes; "brouwer" only appears in constant-weight-code rows.
- The GitHub REST tree request answered 403 (rate limit). I stopped there and used authenticated read-only search instead:
  - code search for `brouwer-mixed-binary-ternary-codes` found only the target description and the record-tables README. The target file on main reads "open as of 2026-10-28" and lists no win.
  - code search for "N(3,11,3)" and for "23codes": no claim files.
  - PR search for "N(3,11,3)": 0. PR search for "brouwer-mixed": #1202 (a q-ary A3 claim) and #393 (bank values), neither for this cell. PR title search for "mixed": cage-graph claims only.
- No existing or pending claim on this cell in that repository.

## 5. Derived bounds from the page's other cells

Computed by my script in my scratch folder, which parses the d = 3 grids:

| route | source cell (page lower bound) | implied N(3,11,3) >= |
|---|---|---|
| N(m+2,n-1,3) >= N(m,n,3) with m=1, n=12 | N(1,12,3) = 39366 | 39366 |
| ternary place to two binary: needs N(5,10,3) | not on page | n/a |
| shortening N(4,11,3)/2 | not on page | n/a |
| shortening N(3,12,3)/3 | not on page | n/a |
| lengthening from N(2,11,3) | 26244 | 26244 |
| lengthening from N(3,10,3) | 17496 | 17496 |
| binary place read as ternary: N(4,10,3) | 34992 | 34992 |

Largest derived value: 39366 < 40095 < 40824.

## Problems found

- The forum post behind the 40095 announcement could not be read: the connection timed out, and the archived copy is a 404. This leaves open whether a later forum post states 56 or more cosets. Three things make that unlikely without ruling it out: the live table (modified 2026-11-26) still lists 40095, the blog's record archive updated in 2016 still holds a 40095-word file, and the blog's current table shows 40.095. The success criterion needs the live table and an arXiv/journal search, and both were done. So I record this as a limitation, not a failure.
- Otherwise none.

## Reasoning

The live table gives 40095 for N(3,11,3) (upper bound 52488). The record archive that the page points to for d = 3 holds exactly 40095 words for this cell. arXiv and web searches for 2025-2026 give nothing larger. V3R1T4S has no claim on this cell. The page's other cells imply at most 39366. M = 40824 beats every value found by 729 and stays under the upper bound.

pass: true
