# NOVELTY verdict: stable-marriage-max-stable-matchings, cell n = 10, object.prefs

context: I am a subagent started through the Claude Code Agent tool with a fresh context. I saw nothing of how the
claim was made; I was given only a copy of claim/ and the NOVELTY instruction of the kit, and I worked in my own
room (claim/ read-only, scratch in work/, this file in panel/).

## Object

- object.prefs, sha256 39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79 (sha256sum run by me).
- Sanity recount with the two counters copied from claim/thurber/: rotation_count.py printed
  "order 10: 43 rotations, 1008 down-sets"; enum_count.py printed "n=10 stable_matchings=1008".
  (The count itself is the REPRODUCE skeptic's job; this is only so I compare the right number.)

## Status source (one plain curl, default User-Agent, no cookies, no retry)

- URL: https://oeis.org/A357271
- time: `date -u` printed 2026-11-29T02:24:15Z immediately before, 2026-11-29T02:24:17Z after.
- HTTP status 200, 16933 bytes, sha256 1979ce3d66044f69bdd3b507adecf7471585df6eea6aec6a3a3cb70a2b417d40
  (differs from tables/oeis_A357271.html only in a per-request Cloudflare token line and the "Last modified" line,
  which reads "November 28 21:24 EST 2026").
- Value read: data line 1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, 1231, ...; **a(10) = 1000**. Comment: "a(6), a(8),
  a(10), a(12), and a(16) are also conjectured to be exact." Linked improvements (Ong et al.) are for odd n only.
  No challenge page.

## Other sources opened (each requested once)

| what | URL | UTC (date -u before request) | HTTP | read |
|---|---|---|---|---|
| record repo TROPHY_CASE.md (raw) | https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md | 2026-11-29T02:24:24Z | 200 | no stable-marriage entry (lines matching "stable" are other targets) |
| record table page (raw) | https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/known-unknowns/record-tables/stable-marriage-max-stable-matchings.md | 2026-11-29T02:24:28Z | 200 | criterion as in CLAIM.md; merged values n = 13 (7698) and n = 15 (30362, 27510); no n = 10 value |
| known-knowns listing (GitHub API) | https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns/stable-marriage-max-stable-matchings | 2026-11-29T02:24:36Z | 200 | four packages: 2026-10-14-r-nikhil-3a7359d3, 2026-10-14-r-nikhil-ec9b2daf, 2026-10-15-r-nikhil-30437fed, 2026-10-15-r-nikhil-ed514711 (the four in claim/calibration/merged/); none of order 10 |
| pull requests (GitHub search API, "stable marriage", open and closed) | https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+stable+marriage&per_page=100 | 2026-11-29T02:24:39Z | 200 | 16 hits. Merged: 144 (n=15, 27510), 150 (n=13, 7698), 151 (n=15, 30362), 190 (n=13, 9836). Closed unmerged: 147 (n=18), 153 (bank), 156 (n=14), 157 (n=22), 174 (n=28). Open: 191 (n=19), 194 (n=21), 195 (n=23), 848 (n=17), 857 (n=19), 936 (n=9, 412), 1256 (n=10, 1008: this same object). No other order-10 claim. |
| OEIS A371810 (text) | https://oeis.org/search?q=id:A371810&fmt=text | 2026-11-29T02:25:01Z | 200 | pseudo-Latin family; tenth term 656 |
| OEIS A357269 (text) | https://oeis.org/search?q=id:A357269&fmt=text | 2026-11-29T02:25:03Z | 200 | exact maxima 1, 2, 3, 10, 16 only |
| edamame-labs/smp-max README (raw) | https://raw.githubusercontent.com/edamame-labs/smp-max/main/README.md | 2026-11-29T02:25:48Z | 200 | table of known values up to order 7; no order-10 value |
| edamame-labs/smp-max releases | https://github.com/edamame-labs/smp-max/releases | 2026-11-29T02:25:51Z | 200 | no release links found in the page |
| insammael/stable-marriage-f7 releases | https://github.com/insammael/stable-marriage-f7/releases | 2026-11-29T02:25:54Z | 200 | no release links found in the page |
| insammael/stable-marriage-f7 README (raw) | https://raw.githubusercontent.com/insammael/stable-marriage-f7/main/README.md | 2026-11-29T02:25:57Z | 200 | order-7 proof (Zenodo 23329599); no order-10 value |

Pages read through the web-fetch tool (it reports no HTTP status; all returned content, between 02:25:03Z and
02:28:45Z by the surrounding `date -u` readings): arXiv 2610.05617 abstract (4 Oct 2026; census at order 4, no
order-10 value), arXiv 2607.10306 HTML (counts only at orders 4 and 6, no order-10 value), arXiv 2609.17418 HTML
(cyclic instance with at least n stable matchings; no order-10 count), arXiv 2611.06604 HTML first 100000
characters ("for n >= 8, the exact value of f(n) remains unknown"; small values up to 85 at order 7, no
order-8..12 lower bounds). Four web searches (order-10 lower bounds 2025-2026, arXiv small-n constructions, GitHub
hill-climbing instances, Eilers/Marks posters) found no order-10 value above 1000 anywhere except PR 1256.
The Haselman et al. poster (sources/) concerns odd orders only, as the claim says; I did not reopen it.

## Comparison with published objects of this cell and the neighbouring cells (my own computations, work/)

Counts by the claim's rotation counter copied into work/code/ (restrict.py and more.py are mine).

1. Published order-10 objects: 10cross and DS(5) (Thurber), each 1000 when built from claim/thurber/tlib.py.
   Local polish: every single transposition inside one preference list (900 neighbours each) gives at most 958;
   greedy climbing over this neighbourhood never exceeded 1000 (work/climb.log). Since counts are invariant
   under relabelling and men/women exchange, the object (1008) is not one transposition away from 10cross or
   DS(5) under any relabelling.
2. Deletion/restriction of published larger instances down to order 10 (delete one man and one woman per step):
   - Ong order 11 (1690): all 121 restrictions, best 512.
   - DS(3)pf2 order 12 (6472) and 12cross (4420): all 4356 two-step restrictions, best 776 and 545.
   - Ong 7123, merged 7698, merged 9836 (order 13): beam 20, best 472, 447, 640.
   - Jo 85 doubled, order 14 (24992): beam 200, best 920; the other product order (14450): beam 30, best 325.
   - Ong 27059 and merged 30362 (order 15): beam 200, best 645 and 535.
   Beam results are searches, not exhaustive, for orders 13 to 15.
3. Compositions: claim/records/fixed10.txt (the claim's audit) gives a largest order-10 composition value of 1000
   (10cross / DS(5)); doubled order-5 matrices reach 920 by search. I did not re-derive Thurber's rules myself;
   that is the CRITERION/REPRODUCE skeptics' ground. Nothing I computed reached 1000 by deletion, restriction or
   single-swap polish.
4. The object is not stated to be seeded from a published object (simulated annealing over rotation words,
   how-built/); nothing I found contradicts this.

## Limits

- Literature search is a sample of the last 24 months (arXiv, OEIS, GitHub, the record repository), not a survey.
- Restrictions from orders 13 to 15 used beam search; compositions were taken from the claim's audit, not redone.
- PR 1256 carries the same object and is unmerged, so it is not a bar.

## Finding

The status source reads a(10) = 1000. No published order-10 value above 1000 was found, nor any in the record
repository's merged results or trophy case. The trivial edits I tried on published objects of this cell and the
neighbouring cells stay at or below 1000 (most far below). 1008 strictly beats 1000; it is not a tie.

pass: true
