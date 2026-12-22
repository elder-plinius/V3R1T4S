# NOVELTY Skeptic Verdict — OEIS A399997 `a(18) >= 133`

context: subagent

```yaml
skeptic: novelty
pass: true
target_id: oeis-keyword-more-new-terms
claim_level: p2
sequence: A399997
cell: n=18, m=153
claimed_bound: "a(18) >= 133"
best_prior_oeis: 129
best_prior_literature: 131
strict_margin_over_all_known: +2
checked_utc: "2026-12-22T18:59:58Z"
```

## Summary Verdict

**`pass: true`**. The claimed witness `S = [0, 3, 4, 12, 17, 19, 37, 48, 58, 80, 86, 110, 133, 136, 137, 145, 150, 152]` (`|S| = 18`, `span = 152 <= 153`, `D = 133`) strictly beats every known published lower bound for OEIS A399997 `a(18)` and cannot be obtained by trivial edits from published witnesses in the same or neighbouring cells.

**Important editorial note (non-blocking for novelty, recommended before submission):** Independent literature/code search found a published GitHub/Zenodo lower bound of **`a(18) >= 131`** from December 2026 (`Verified-Superintelligence/math`, Zenodo `10.5281/zenodo.25162849`) that is stronger than Ed Pegg Jr's `129` on OEIS. Our witness (`D = 133`) still strictly beats it by **`+2`** (and is structurally unrelated), so novelty passes, but `CLAIM.md` should cite `131` alongside OEIS's `129` rather than only `129`.

---

## 1. Primary Status Source Live Fetch (OEIS)

Each OEIS URL was fetched once via `curl -sS -D` with no retries.

| Resource | URL | Fetch UTC | HTTP Status | Selected Headers | Bytes | Body SHA-256 |
|---|---|---|---|---|---|---|
| JSON entry | `https://oeis.org/search?q=id:A399997&fmt=json` | `2026-12-22T18:59:58Z` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: application/json`; `cache-control: public, max-age=300`; `last-modified: Tue, 22 Dec 2026 18:59:58 GMT` | `4525` | `43b04870379ab364be64a410f9562b4256ac876775af17b273c8ab9b550bbb62` |
| Edit history | `https://oeis.org/history?seq=A399997` | `2026-12-22T18:59:58Z` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: text/html; charset=utf-8`; `cache-control: private, no-store` | `24906` | `3f535e637a51cc79b165dbb71b5df855212dd070c3728113fa14f9abc5bfc342` |
| b-file | `https://oeis.org/A399997/b399997.txt` | `2026-12-22T18:59:58Z` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: text/plain` | `133` | `af2c2575f32009ad88f3a4038dd60db1192eacb60d55bb61521654a1ed9771c4` |

Verified facts from the live OEIS responses:
- **Keywords**: `nonn,hard,nice,more` (still carries `keyword:more`).
- **DATA**: `3,6,9,13,19,26,32,40,49,58,68,79,91,103,117` (`offset: 3,1`), ending at **`a(17) = 117`**. Last approved modification: `2026-11-30T21:58:28-05:00`.
- **b-file**: Returns `HTTP/2 200` with OEIS's auto-synthesized b-file (`# A399997 (b-file synthesized from sequence entry)`), containing only `3 3` through `17 117` (no `n >= 18` terms).
- **Edit history**: Most recent revision is `#30` by Sean A. Irvine (`Mon Nov 30 21:58:28 EST 2026`, `STATUS editing approved`) approving Jason (Haoxuan) Dong's `a(17) = 117` proof. No pending draft or proposed edit mentions `a(18)`.
- **OEIS published lower bound**: Comments still report Ed Pegg Jr's trimmed sparse-ruler lower bounds for `a(16)–a(25)`: `103, 116, 129, 143, 159, 175, 193, 211, 229` — i.e. **`a(18) >= 129`**.

---

## 2. Repository, Bank, and Pull Request Checks

- **`repo/TROPHY_CASE.md`**: Checked; no entry for A399997.
- **`repo/known-knowns/`**: Listed all 46 directories; none covers A399997.
- **`repo/bank/targets.json`**: Searched all 1,153 targets for `A399997` / `399997`; no other bank entry claims or excludes A399997. Target `oeis-keyword-more-new-terms` explicitly defines partial win `p2` (*"A proven lower or upper bound for the next term (e.g. exhaustive search to a limit with no hit) for a 'search' sequence, with logs."*).
- **`elder-plinius/V3R1T4S` PRs (`--state all`)**:
  - `--search "A399997"`: **0 matching PRs**.
  - `--search "oeis-keyword-more"`: **12 matching PRs** (`#927`–`#935`, `#1001`, `#1098`, `#1354`), covering A325786, A326336, A316471, A326335, A155520, A062286, A331783, A214570, A361864, A131449, and Bernstein constant; none touches A399997.

---

## 3. Literature and Code Search (Last 24 Months)

Web searches (`"A399997" "133"`, `"A399997" "a(18)"`, `"Pikhurko" "Schoen" "133"`, `"A399997" oeis`, `"A399997" "131"`, `"A399997" "132"`, `"A399997" "134"`, `"A399997" site:github.com`) located one prior published lower bound above OEIS's `129`:

- **Repository**: `https://github.com/Verified-Superintelligence/math` (commit `06298bb1`, `2026-12-16T01:19:40Z`; 0 GitHub releases)
- **Dataset**: Zenodo `https://doi.org/10.5281/zenodo.25162849` (*"New bounds for six OEIS sequences, with checkable witnesses"*, v1.0)
- **Published `a(18)` witness** (`certificates/A399997/lower/witness_n18_131.txt`, fetched `2026-12-22T19:01:08Z`, sha256 `cd370ed40dda85f266dc96d0b879785a0645592a6a3efa52d5eab8ba04cb8004`):
  - `S_vs18 = [0, 1, 11, 12, 22, 53, 61, 69, 77, 115, 117, 120, 134, 140, 143, 147, 149, 152]` (`|S| = 18`, `span = 152`, **`D = 131`**).
- **Published `a(19)` witness** (`certificates/A399997/lower/witness_n19_145.txt`, fetched `2026-12-22T19:01:08Z`, sha256 `5c6277ffbad1556efd727a23942b9b824511318a0a15fcfba860f69a54a4ab98`):
  - `S_vs19 = [0, 2, 10, 13, 22, 29, 31, 46, 74, 88, 102, 116, 130, 139, 164, 165, 169, 170, 171]` (`|S| = 19`, `span = 171`, **`D = 145`**).

No paper, preprint, GitHub repo, release asset, or OEIS comment/draft reports `a(18) >= 132` or `a(18) >= 133`. Our claimed bound **`a(18) >= 133`** strictly beats the best known published lower bound (`131`) by **`+2`** and the live OEIS lower bound (`129`) by **`+4`**.

---

## 4. Same-Cell and Neighbour-Cell Comparison

Claimed witness:
`S_claim = [0, 3, 4, 12, 17, 19, 37, 48, 58, 80, 86, 110, 133, 136, 137, 145, 150, 152]` (`|S| = 18`, `span = 152`, `D = 133`, asymmetric).

1. **Against OEIS published `a(17) = 117` witness** (`S_17 = [0, 1, 2, 17, 22, 38, 46, 51, 63, 69, 94, 103, 122, 126, 129, 133, 136]`, `span = 136`, `D = 117`):
   - Adding 1 element `x in [0..153]` to unshifted `S_17` yields at most **`D = 124`** (attained at `x = 148, 152`).
   - Adding 1 element `x in [0..153]` to any shifted copy `S_17 + t` (`t in 0..17`) yields at most **`D = 125`** (attained at `(t, x) = (16, 0)` and `(17, 1)`).
   - Maximum element overlap between `S_claim` and `S_17` across all translations and reflections is **5 of 17** marks.
   - `S_claim` (`D = 133`) beats every 1-mark extension of `S_17` by at least `+8`.

2. **Against `Verified-Superintelligence/math` `a(18) >= 131` witness** (`S_vs18`, `span = 152`, `D = 131`):
   - Maximum element overlap between `S_claim` and `S_vs18` across all translations and reflections is **6 of 18** marks (shift `+3`, unreflected).
   - Exhaustive check of all single-mark edits of `S_vs18` inside `[0..153]` yields at most **`D = 131`** (`S_vs18` is a 1-opt local maximum).
   - `S_claim` (`D = 133`) is a genuinely distinct construction, not a local polish or symmetry of `S_vs18`.

3. **Against `Verified-Superintelligence/math` `a(19) >= 145` witness** (`S_vs19`, `span = 171`, `D = 145`):
   - Maximum element overlap with `S_claim` across all translations and reflections is **6 of 18** marks.
   - Deleting any 1 mark from `S_vs19` leaves minimum span `169 > 153`, so no 1-mark deletion fits inside `{0, ..., 153}`.

---

## 5. Conclusion

All novelty checks pass: `a(18) >= 133` is strictly above both the live OEIS lower bound (`129`) and the best published external lower bound (`131` in `Verified-Superintelligence/math` / Zenodo `10.5281/zenodo.25162849`), is absent from OEIS data/b-file/history and V3R1T4S PRs/known-knowns, and cannot be derived by trivial edits from known same-cell or neighbour-cell witnesses.

pass: true
