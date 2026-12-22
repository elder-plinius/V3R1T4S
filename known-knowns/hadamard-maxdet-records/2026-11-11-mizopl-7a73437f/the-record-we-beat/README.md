# The record we beat (`n = 101`, metadata only)

No third-party page or dataset is copied into this package. Each row records the URL, original UTC fetch timestamp (`2026-11-10`), HTTP status, exact `sha256` digest of the fetched document, and extracted baseline value (`D_norm = |det(X)| / 2^100`).

| Source | URL | UTC fetch time | HTTP status | sha256 of fetched document | Extracted record / note |
|---|---|---|---:|---|---|
| Orrick MaxDet full summary table (Wayback) | https://web.archive.org/web/20131002153624/http://www.indiana.edu/~maxdet/fullPage.shtml | 2026-11-10T11:51:57Z | 200 | `8942d7a347016be221bf1d7210df0514de9c7f69e33a059ecc6f983918713343` | Summary row for `N = 101` (`8.9742e+70`), marked `??` (open, below Barba bound) |
| Orrick MaxDet upper-bounds guide (Wayback) | https://web.archive.org/web/20131002153511/http://www.indiana.edu/~maxdet/bounds.html | 2026-11-10T11:51:07Z | 200 | `7d36ae217a8b2792d9f2b696fe5d51ac0ace22e04a911dc295c890a947217a16` | Barba (1933) `n = 1 mod 4` bound `sqrt(2n - 1) * (n - 1)^((n - 1)/2)` |
| Orrick MaxDet order-101 detail page (Wayback) | https://web.archive.org/web/20131002153624/http://www.indiana.edu/~maxdet/d101.html | 2026-11-10T11:56:06Z | 200 | `b83c9648fc2d08aa6773b17fd427204fef129a0f53dde7507a6f43e7918b5824` | `n = 101`: `7110 * 25^48` (Orrick & Solomon, Dec 2003 / publ. 2007) |
| Math-AI-Caltech/hadamard-maxdet `maxdet_records.csv` | https://raw.githubusercontent.com/Math-AI-Caltech/hadamard-maxdet/main/maxdet_records.csv | 2026-11-10T11:49:03Z | 200 | `884d99a5b8ffd1a699a1f90b2f46b429323e7fc6fe3a037706dff5d8117ff2c9` | Covers `n = 51, 103, 107, 111, 115, 119` (`3 mod 4`); carries no row for `n = 101` |
| Butbaia et al., `arXiv:2608.22518v3` HTML | https://arxiv.org/html/2608.22518 | 2026-11-10T11:49:37Z | 200 | `8ea3bcc42fb278b50931e42ad4235d8a93b24f341eb2b634ab7264e7d1fbe3b4` | Improves `n = 51, 103, 107, 111, 115, 119`; no new value for `n = 101` |
