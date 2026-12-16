# Novelty review — 181-knight covering of the 35x35 board

context: subagent

## Object check

Re-ran the stated checker on `claim/object/knights_35x35_181.txt` (181 distinct zero-based in-range knights): `knights 181 covered 1225 missing 0` / `PASS`. The 181-knight object covers all 1225 squares of the 35x35 board.

## Live primary sources (single honest request each, no retries)

Fetched 2026-12-16 with `curl -A V3R1T4S`, HTTP status recorded from the single response.

- `https://www.contestcen.com/kn35.htm` — fetched 2026-12-16T00:29:45Z–00:29:46Z, HTTP 200, sha256 `f070cf4109fa299d7b45c84e56f17908709da63f367a482a466a437aed9de3c0`. Quoted: "A 182-knight cover of a 35x35 chessboard Found Jan. 3, 2004 by Frank Rubin" and "A 183-knight Monier-pattern cover of a 35x35 board Found Jan. 23, 2004 by Frank Rubin, enhanced July 18, 2004". Best published value on this board page: 182.
- `https://www.contestcen.com/knight.htm` — fetched 2026-12-16T00:29:45Z–00:29:46Z, HTTP 200, sha256 `48a4b21635d90d49e98f5fe00fe1189478c69373a136c7cd83d4664f2d75658d`. Quoted: index page links "35×35 board" among boards up to 50×50; text states "The solutions for boards 20×20 through 26×26 ...", "As of August 2005, the solutions for boards up through 20×20 have been verified as optimal"; no newer count or title beyond the linked 35×35 page.
- `https://oeis.org/A006075` — fetched 2026-12-16T00:29:45Z–00:29:46Z, HTTP 200, sha256 `6157c8ebc79c4f3380c8b52cab8d6bc792159a13c46d2572a9a919b7c9cf307c`. Quoted: "Minimum number of knights needed to cover an n X n board"; data "1, 4, 4, 4, 5, 8, 10, 12, 14, 16, 21, 24, 28, 32, 36, 40, 46, 52, 57, 62, 68" (a(1)..a(21), exact only through 21x21); comment "Upper bounds for the terms after a(20) = 62 are as follows: 68, 75, 82, 88, 96, 102, ... (see Frank Rubin's web site)." No a(35) value listed; OEIS does not beat or undercut the 182 Contest Center bar.

## Literature and code search (last 24 months)

- arXiv API (`all:"knight domination"`, HTTP 200, 2026-12-16T00:30:11Z): `totalResults=0`. Additional arXiv queries `all:"knight covering"` and `all:"knight covers"` returned 0 entries; `all:"domination number" AND all:knight` returned only "Perfect Domination in Knights Graphs" (2018).
- Web searches (2026-12-16) for 35x35 knight covering/domination 181/182 and 2025–2026 papers returned only older sources (Contest Center 2004/2007, Fisher 2003, Rubin 2007, OEIS A006075/A261752, MathWorld) and one 2025 paper on k-domination/8-domination of chessboard graphs (no 35x35 ordinary domination record). A 2026 paper on queens `γ(Q_35)=19` concerns queens, not knights. No newer published 181 or lower 35x35 knight covering found.
- Public repo `elder-plinius/V3R1T4S` (GitHub API, 2026-12-16T00:30Z, HTTP 200): `TROPHY_CASE.md` contains no knight/35x35/181 row (six listed families; no knight-covering family); recursive tree has no `known-knowns/*knight*` directory; issue/PR searches for `knight`, `knight-covering`, `"knight-covering-large-boards"`, `"35x35"`, and `"35 x 35"` across open and closed items returned 0 relevant knight-covering PRs/issues (the one `"35 x 35"` hit was a matrix-multiplication claim, PR #35). No equal or better covering in the repo or its open/closed PRs.

## Comparison

Object count: 181. Known published bar: 182 (Contest Center 35x35 page). 181 < 182, a strict improvement of one knight. No equal (181) or better (<=181) covering was found in the live primary sources, recent literature/arXiv, or the public repository. The verified 181 object strictly beats everything known.

pass: true
