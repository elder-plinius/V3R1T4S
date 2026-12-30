context: subagent
date: 2026-12-30
role: NOVELTY skeptic
target_id: alternating-sign-hypermatrices-a144017-n7
claim: A144017(7) = 57106401448859236 (object/witness.json)

## 1. Primary status page check (single honest fetch)

- **URL:** `https://oeis.org/A144017`
- **User-Agent:** `V3R1T4S-hunter (jawfish5-gif; Grok Bot Newton)`
- **Fetch time:** `2026-12-30T17:42:14Z` (`2026-12-30 10:42:14 MST`, America/Denver)
- **HTTP status:** `200` (single request, no retries)
- **Response SHA-256:** `b5f5f81cd3ef3f29d19eb095c9ebfab07e1c98e5227736087e774e790777f273`
- **Live DATA (`KNOWN`):** `1, 1, 2, 14, 924, 852960, 27729279360` (`OFFSET 0,3`; `Table of n, a(n) for n=0..6.`)
- **Keywords / Status:** `nonn,hard,more` / `STATUS approved`
- **Last extension:** `a(6) by Ludovic Schwob, Feb 11 2026`
- **OEIS site footer:** `Last modified December 30 12:33 EST 2026. Contains 403306 sequences.`
- **Verdict on status page (`PROVED-HERE`):** `a(7)` is absent from live OEIS A144017 DATA.

## 2. OEIS revision history and pending drafts

- **Revision history:** `https://oeis.org/history?seq=A144017` (HTTP `200`, SHA-256 `c50794b7ad608760a616cf2ad2723eacf7cc1acee5a3f56f6ab16bd260622dfb`).
  - Latest revision is `#19 by Michael De Vlieger at Wed Feb 11 16:45:22 EST 2026` (`STATUS reviewed -> approved`), approving `#16/#17 by Ludovic Schwob at Wed Feb 11 14:03:56 EST 2026` (`a(6) = 27729279360`). No subsequent revisions exist.
- **Drafts:** `https://oeis.org/draft/A144017` (HTTP `200`).
  - Page explicitly reads: `(No pending changes for A144017.)` (`PROVED-HERE`).

## 3. V3R1T4S repository check (local and live)

- **Local repo (`TROPHY_CASE.md`, `known-knowns/`):** `rg -i "A144017|hypermatri|ASHM|57106401448859236|Schwob"` returned zero relevant matches (`PROVED-HERE`).
- **Live `github.com/elder-plinius/V3R1T4S` (`main` on 2026-12-30):**
  - `TROPHY_CASE.md` (HTTP `200`, 31,083 bytes): 0 matches for `A144017`, `ASHM`, `hypermatri`, `57106401448859236`, `Schwob`.
  - `known-knowns/` (HTTP `200`, 98 directories): 0 directories related to ASHMs or A144017.
  - Releases & release assets (`releases?per_page=50`, HTTP `200`): 0 releases.
  - Open and closed PRs & issues (`pulls?state=all&per_page=100`, plus GitHub issue/PR searches for `A144017`, `hypermatrix`, `hypermatrices`, `ASHM`, `alternating`, `A389236`, `57106401448859236`, all HTTP `200`): 0 open or closed PRs/issues for A144017 or alternating sign hypermatrices (`PROVED-HERE`).

## 4. Literature, preprints, code, and exact-integer search (last 24 months: 2025–2026)

- **Exact integer search (`57106401448859236`, `57,106,401,448,859,236`, `57 106 401 448 859 236`, `5.71064`, `57106401`):** 0 hits across web search, GitHub repository search (`total_count: 0`), Zenodo API, and arXiv (`PROVED-HERE`).
- **arXiv API (`alternating sign hypermatrices` / `alternating sign hypermatrix` / `A144017`, HTTP `200`):** 5 papers total; 2 in 2025–2026:
  - Angela Carnevale & Cian O'Brien, *A Bruhat order for Latin squares and alternating sign hypermatrices*, `arXiv:2605.25727` (2026-05-25): enumerative table gives ASHMs only through `n = 6` (`27,729,279,360`), explicitly crediting Ludovic Schwob and OEIS A144017 (`KNOWN`). No `n = 7` count.
  - Alena Ernst, Stefano Lia, Cian O'Brien, John Sheekey, Jens Zumbrägel, *Generalising Latin square orthogonality and Frobenius-König with alternating sign matrices*, `arXiv:2606.25884` (2026-06-24): studies Italian squares; no `A144017(7)`.
- **Ludovic Schwob check:** arXiv (`au:Schwob AND cat:math.CO`, 3 papers in 2025–2026: `2606.12129`, `2511.06968`, `2506.04007`), GitHub (`Siegfried68`, 1 repo), LIGM homepage (`http://monge.univ-eiffel.fr/~schwob/`), and OEIS Wiki (`User:Ludovic_Schwob`). No `A144017(7)` published; his latest ASHM terms are `A144017(6) = 27729279360` (Feb 11, 2026) and `A389236` up to `a(5) = 848320` (Sep 26, 2025).
- **Cian O'Brien check:** `arXiv:2605.25727` (May 2026), `arXiv:2606.25884` (June 2026), `arXiv:2212.11676`, `arXiv:2003.01647`. No `A144017(7)`.
- **Zenodo API (`alternating sign hypermatrices` / `A144017` / `57106401448859236`, HTTP `200`):** 2 records (2026-11-29, both on Italian squares); 0 matches for `A144017(7)`.
- **GitHub repo search (`A144017` / `alternating sign hypermatrices` / `57106401448859236`, HTTP `200`):** `total_count: 0`.

## 5. Comparison with published objects and neighbouring cells

- **Cell `n = 7`:** No published value exists (`A144017` stops at `n = 6`, `a(6) = 27729279360`).
- **Non-triviality vs neighbouring cells (`n <= 6`):** No closed-form formula or trivial recurrence/propagation rule yields `A144017(7)` from `a(0)..a(6)` (even the Latin square subset A002860 has no closed form). The claim's two C++ solvers (`code/ashm_m1.cpp`, `code/ashm_m2.cpp`) are standalone meet-in-the-middle partial-sum DPs rather than trivial edits of a published object.
- **Credit check:** `CLAIM.md` and `spec.md` properly credit Samuel Zbarsky (2008), R. Brualdi & G. Dahl (2018), Cian O'Brien (2020, 2023), and Ludovic Schwob (2026).

## Verdict

The claimed exact value `A144017(7) = 57106401448859236` is absent from live OEIS A144017 (DATA, history, and drafts), V3R1T4S (local/live `TROPHY_CASE.md`, `known-knowns/`, releases, and open/closed PRs), and all searched 2025–2026 literature and code (arXiv, Zenodo, GitHub, and works by Ludovic Schwob and Cian O'Brien). Subject to independent correctness verification by the REPRODUCE and CRITERION skeptics, the result is strictly new.

pass: true
