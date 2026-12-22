# Record Snapshot — OEIS A399997 (`a(18)` lower bound)

## 1. Live OEIS Fetch (`2026-12-22T18:59:58Z`, single shot each)

| Resource | URL | HTTP Status | Selected Headers | Bytes | Body SHA-256 |
|---|---|---|---|---:|---|
| OEIS JSON | `https://oeis.org/search?q=id:A399997&fmt=json` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: application/json`; `cache-control: public, max-age=300`; `last-modified: Tue, 22 Dec 2026 18:59:58 GMT` | 4525 | `43b04870379ab364be64a410f9562b4256ac876775af17b273c8ab9b550bbb62` |
| Edit history | `https://oeis.org/history?seq=A399997` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: text/html; charset=utf-8`; `cache-control: private, no-store` | 24906 | `3f535e637a51cc79b165dbb71b5df855212dd070c3728113fa14f9abc5bfc342` |
| b-file | `https://oeis.org/A399997/b399997.txt` | `HTTP/2 200` | `date: Tue, 22 Dec 2026 18:59:58 GMT`; `content-type: text/plain` | 133 | `af2c2575f32009ad88f3a4038dd60db1192eacb60d55bb61521654a1ed9771c4` |

### Extracted OEIS cell values
- **Keywords**: `nonn,hard,nice,more`
- **DATA (`offset: 3,1`)**: `3,6,9,13,19,26,32,40,49,58,68,79,91,103,117` (ends at `a(17) = 117`; auto-synthesized b-file also ends at `17 117`).
- **History**: Latest revision `#30` (`2026-11-30`), no pending drafts for `a(18)`.
- **Published OEIS lower bound for `a(18)`**: **`129`** (Ed Pegg Jr comment: `103, 116, 129, 143, 159, 175, 193, 211, 229` for `a(16)..a(24)`).

## 2. External Literature Comparison (`2026-12-22T19:01:08Z`)

- **Source**: `https://github.com/Verified-Superintelligence/math` (commit `06298bb1`, `2026-12-16T01:19:40Z`; Zenodo `https://doi.org/10.5281/zenodo.25162849`).
- **File**: `certificates/A399997/lower/witness_n18_131.txt` (sha256 `cd370ed40dda85f266dc96d0b879785a0645592a6a3efa52d5eab8ba04cb8004`).
- **Extracted external lower bound for `a(18)`**: **`131`**.

## 3. Comparison Summary

- **Claimed value**: `a(18) >= 133` (`object/witness_a399997_n18_D133.json`, sha256 `818c9bc2473568aa89c96fac43509b4fd5935c29d3d1d1579ab4e79033122c5a`).
- **Improvement**: **`+4`** over live OEIS (`129`), **`+2`** over best published external lower bound (`131`).
