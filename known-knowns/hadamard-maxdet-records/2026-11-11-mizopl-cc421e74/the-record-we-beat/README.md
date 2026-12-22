# The record we beat (`n = 93`, metadata only)

No third-party page or dataset is copied into this package. Each row records the URL, original UTC fetch timestamp (`2026-11-10`), HTTP status, exact `sha256` digest of the fetched document, and extracted baseline value (`D_norm = |det(X)| / 2^92`).

| Source | URL | UTC fetch time | HTTP status | sha256 of fetched document | Extracted record / note |
|---|---|---|---:|---|---|
| Orrick MaxDet full summary table (Wayback) | https://web.archive.org/web/20131002153624/http://www.indiana.edu/~maxdet/fullPage.shtml | 2026-11-10T11:51:57Z | 200 | `8942d7a347016be221bf1d7210df0514de9c7f69e33a059ecc6f983918713343` | Summary row for `N = 93` (`4.5305e+63`), marked `??` (open, below Barba bound) |
| Orrick MaxDet upper-bounds guide (Wayback) | https://web.archive.org/web/20131002153511/http://www.indiana.edu/~maxdet/bounds.html | 2026-11-10T11:51:07Z | 200 | `7d36ae217a8b2792d9f2b696fe5d51ac0ace22e04a911dc295c890a947217a16` | Barba (1933) `n = 1 mod 4` bound `sqrt(2n - 1) * (n - 1)^((n - 1)/2)` |
| Orrick MaxDet order-93 detail page (Wayback) | https://web.archive.org/web/20131002153624/http://www.indiana.edu/~maxdet/d93.html | 2026-11-10T11:55:48Z | 200 | `4403d6cc096fd2c307648da1775b0f6bee8ef9145d462572978fda7b460cb50e` | `n = 93`: `239 * 23^45` (Orrick & Solomon, Dec 2003 / publ. 2007) |
| Math-AI-Caltech/hadamard-maxdet `maxdet_records.csv` | https://raw.githubusercontent.com/Math-AI-Caltech/hadamard-maxdet/main/maxdet_records.csv | 2026-11-10T11:49:03Z | 200 | `884d99a5b8ffd1a699a1f90b2f46b429323e7fc6fe3a037706dff5d8117ff2c9` | Covers `n = 51, 103, 107, 111, 115, 119` (`3 mod 4`); carries no row for `n = 93` |
| Butbaia et al., `arXiv:2608.22518v3` HTML | https://arxiv.org/html/2608.22518 | 2026-11-10T11:49:37Z | 200 | `8ea3bcc42fb278b50931e42ad4235d8a93b24f341eb2b634ab7264e7d1fbe3b4` | Improves `n = 51, 103, 107, 111, 115, 119`; no new value for `n = 93` |
