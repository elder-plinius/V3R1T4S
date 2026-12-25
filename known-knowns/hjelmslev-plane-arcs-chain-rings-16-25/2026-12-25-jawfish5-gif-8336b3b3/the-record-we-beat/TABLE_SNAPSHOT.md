# Record snapshot: m_23(Z25)

This package compares only the cell m_23(Z25), the maximum number of points of a (k,23)-arc in the projective Hjelmslev plane PHG(2,Z25), where Z25 = Z/25Z. The bar is the lower bound for this cell in Table 6 of Thomas Honold, Michael Kiermaier and Ivan Landjev, "New Results on Arcs in Projective Hjelmslev Planes over Small Chain Rings", arXiv:2409.02099v1 (submitted 3 Sept 2024).

## Fetches (plain GET requests with curl, one each, User-Agent "V3R1T4S-research-agent")

| when (UTC) | when (Mountain Time) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|---|
| 2026-12-25T15:57:48Z | 2026-12-25 08:57:48 MST | https://arxiv.org/abs/2409.02099 | 200 | bd7d1b994737f09d927809dd81d42ad14925f8d14d0a73e9d16f80b1361c65f9 |
| 2026-12-25T15:57:48Z | 2026-12-25 08:57:48 MST | https://arxiv.org/e-print/2409.02099 | 301 (redirect to /src/2409.02099) | not used |
| 2026-12-25T15:57:54Z | 2026-12-25 08:57:54 MST | https://arxiv.org/src/2409.02099 | 200 | 9f9f3abecf029e72b56d5f2e4dd6b2e1fb4506ba09b5852e6cec02643fa63b80 |
| 2026-12-25T15:58:18Z | 2026-12-25 08:58:18 MST | https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html | 200 | f36c2bae604fce79c7c8cc90f1788ee031a7404bf68a4379e57fe4714631ad1f |
| 2026-12-25T15:58:43Z | 2026-12-25 08:58:43 MST | https://export.arxiv.org/api/query?search_query=all:%22Hjelmslev%22&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending | 200 | 42e0c4cfd3b91aac1e8747afd5a229ee8c3280afeb6dfd856896bcf2d48d554c |

The UTC times are the Date response headers of each fetch. The 301 on https://arxiv.org/e-print/2409.02099 is arXiv's redirect to the source URL, not an access block; the source was then fetched once from https://arxiv.org/src/2409.02099.

The source download is a gzip file (content-disposition filename "arXiv-2409.02099v1.gz"). Its sha256 is 9f9f3abecf029e72b56d5f2e4dd6b2e1fb4506ba09b5852e6cec02643fa63b80, identical to the copy downloaded earlier the same day at about 15:43Z. Decompressed, it is the single file Small_Arcs_2024_arXiv.tex, sha256 ec66d669e0ad34d449e2f9946f80bfc3f0bd9c61e4a528188ea69cbbc0d6d4f4.

## Selected response headers

https://arxiv.org/abs/2409.02099

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:57:48 GMT
    content-type: text/html; charset=utf-8
    last-modified: Mon, 24 Aug 2026 20:20:39 GMT

https://arxiv.org/src/2409.02099

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:57:54 GMT
    last-modified: Sat, 24 Oct 2026 19:46:03 GMT
    content-type: application/gzip
    content-disposition: attachment; filename="arXiv-2409.02099v1.gz"
    content-length: 58628

https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html

    HTTP/1.1 200 OK
    Date: Fri, 25 Dec 2026 15:58:18 GMT
    Last-Modified: Wed, 16 Jun 2021 12:33:41 GMT
    Content-Type: text/html; charset=utf-8

## Extracted cell

- Abstract page: submission history "[v1] Tue, 3 Sep 2024 17:55:22 UTC (57 KB)"; only v1 exists.
- The LaTeX source has six table environments. The fifth is "Bounds for arcs in projective Hjelmslev planes over chain rings of order q^2=16" (label tbl:q=4) and the sixth is "Bounds for arcs in projective Hjelmslev planes over chain rings of order q^2=25" (label tbl:q=5). These are the Tables 5-6 named by the target.
- Table 6 excerpt: lines of the source from its \begin{table} through its \end{table}, sha256 f7b78871e8cb262e231be3aa2c9452de6c6ced048c9e619fb12dfc013056022c.
- In Table 6, the row n = 23 in the Z25 column gives the interval 565-585: lower bound 565, upper bound 585.
- Kiermaier's online table "Arcs in the projective Hjelmslev Planes" (last modified 16 Jun 2021) lists best known size 566 for u = 23 in the corresponding plane. Discrepancy noted honestly: Kiermaier's online table (last modified 16 Jun 2021, before the Sept 2024 paper) lists 566 for u = 23 in PHG(2,Z25), while the later arXiv:2409.02099 Table 6 prints the lower bound 565 for m_23(Z25). The claimed arc has 567 points, which is strictly larger than both 565 and 566.

- arXiv API search for "Hjelmslev", newest first: 16 entries. The only entries submitted after 2409.02099 are 2611.14277 (Thales's theorem in higher dimensions) and 2602.12219 (A Chain Ring Analogue of the Erdos-Ko-Rado Theorem); neither reports arc sizes in these planes. No later arXiv paper improving this cell was found.
- Bar used: lower bound 565 from arXiv:2409.02099 Table 6; upper bound 585. This package: 567, with 565 < 567 <= 585.

The pages and the source are not included (third-party content). Anyone can re-fetch the URLs above and extract the table.
