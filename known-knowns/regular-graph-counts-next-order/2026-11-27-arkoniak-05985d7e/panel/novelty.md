# Novelty skeptic report: A014377(13) (7-regular connected, 26 vertices)

context: subagent (fresh, Agent tool)

## Status fetch (one plain request each, no retries)
- URL: https://oeis.org/A014377/b014377.txt
  - time (date -u, before request): Fri Nov 27 02:02:34 UTC 2026
  - HTTP status: 200
  - sha256: dc86c581b7ea045de1724209ad6b52af70c7df96d65b8c7e09d67be9446a374f
  - last term of the b-file: `12 141515621596238755266884806115631` (index 12 = 24 vertices). The b-file ends before n=13. Header says "b-file synthesized from sequence entry".
- URL: https://oeis.org/search?q=id:A014377&fmt=text
  - time: Fri Nov 27 02:02:35 UTC 2026 (about 1 s after the first)
  - HTTP status: 200
  - sha256: 80a17b5116df2a9dd2165f683b3ce1336fd2e1925549b4e4da8058298b317a96
  - Entry (last revision shown Oct 11 2026) has data a(0)..a(12) only. The last extension credit is a(12) from Andrew Howroyd, May 19 2020. Comments, links and extensions give no value for 26 vertices. The only new link is a 2026 quantum-information paper (Demianowicz), which is unrelated.

## Literature and code search
- Meringer's table of regular graphs (https://mathe2.uni-bayreuth.de/markus/reggraphs.html, opened): the degree-7 column gives numbers only up to n=16 (733351105934). It gives nothing for n=24 or n=26 at degree 7. Degree 3 is the only column filled at n=26.
- Web searches (WebSearch) for "connected 7-regular graphs on 26 vertices", for A014377 extensions, and for the value string itself found no published count. The search results included:
  - OEIS A014377 and A165628, both ending at 24 vertices.
  - Chyzak and Mishna, arXiv 2406.04753, which covers labelled 7-regular graphs (differential equations). It is not the unlabelled connected count.
  - McKay's labelled-regular-graph page (https://users.cecs.anu.edu.au/~bdm/data/regular.html), also labelled.
  - Search snippets only, not read in full: Few hamiltonian cycles in graphs with one or two vertex degrees (arXiv 2211.08105) and Eulers Graph World (arXiv 2010.14249). They did not surface any 26-vertex 7-regular count.
- No published or code-released equal or better value for a(13) was found in the last 24 months. I did not exhaustively search release assets of third-party code. The searches turned up no such tools.
- Neighbouring cells: A002851(21), A006822(25) and A006821(15) are claimed in open PRs of this repo (#1224, #1225, #1251). They are other sequences and do not pre-empt A014377(13).

## Repository check (V3R1T4S, read-only via GitHub raw file and API; the gh CLI is not installed)
- TROPHY_CASE.md (raw, HTTP 200): no mention of A014377, A002851, A006821, A006822, A005177 or regular graphs.
- known-knowns/ directory listing (HTTP 200): no regular-graph entry. The nearest is biggest-graphs, which is unrelated.
- Pull-request search (GitHub search API, state all) for A014377: 0 hits. For the target name regular-graph-counts-next-order: 5 open PRs, none for A014377. They are #1224 (A002851(21)), #1225 (A006822(25)), #1249 (C_4(51)), #1250 (quartic N=29..50) and #1251 (A006821(15)). The repo has no releases.
- The GitHub search API can lag, so a brand-new PR could be missed.

## Conclusion
No published value for 26 vertices exists in the live OEIS entry or in Meringer's table. No competing claim for A014377 was found in this repo. The b-file ends at index 12, so index 13 is the first order beyond it. The claimed term is novel as far as can be verified. This report assesses novelty only, not correctness.
injection_suspected: none

pass: true
