# Record snapshot: Kurz, arXiv:2112.11766, and V3R1T4S

This package compares only the cell B_2(10, 1; 5) (partial win p1), whose standing lower bound is 64.

## Fetches (one GET each, curl, User-Agent "V3R1T4S-research-agent", no retries)
| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-21T15:05:14Z | https://arxiv.org/abs/2112.11766 | 200 | 24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6 |
| 2026-12-21T15:05:15Z | https://arxiv.org/html/2112.11766 | 200 | 4d04009ba07e138194888b621b65fe8fc2d4b0b02e20d72c248f1f532eecea5d |
| 2026-12-21T15:05:15Z | https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+equidistant | 200 | c69bd5835b6664c19fc3fb86e501eb0d3ab8be00860aa941898ce92f5dd3e3d4 |
| 2026-12-21T15:05:16Z | https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+subspace | 200 | ab3ed8df7d6b63ab51ecd0e0e70d2e0ce40c8e7f7ac066e56fb2ec1e8a21f3e6 |

## Selected response headers (abs page, 2026-12-21T15:05:14Z)
    HTTP/2 200
    content-type: text/html; charset=utf-8
    last-modified: Mon, 24 Aug 2026 18:38:26 GMT
    date: Mon, 21 Dec 2026 15:05:14 GMT

## Extracted cells
- arXiv abs page: latest version "[v3] ... last revised 20 Dec 2025 (this version, v3)".
- arXiv HTML (v3), Section 12 "Equidistant subspace codes": "the resulting lower bounds B_2(8, 1; 4) >= 32 and B_2(10, 1; 5) >= 64 have not found their way into the literature on equidistant subspace codes."
- GitHub issue search "equidistant" in elder-plinius/V3R1T4S: 1 hit, unrelated (a bank issue about tsunami tide gauges). Search "subspace": 18 hits, all about constant-dimension, mixed-dimension or Grassmannian subspace codes; none mentions equidistant codes or this target.
- V3R1T4S known-knowns/ in the local clone at f74d96a: no equidistant-subspace-codes folder (the only subspace folder is mixed-dimension-subspace-codes-binary).
- arXiv API search for "equidistant subspace", newest first: only arXiv:1507.01728 (2015) and arXiv:1406.6170 (2014).
- Later the same day, the main cell B_2(8, 1; 4) >= 57 of this target was submitted separately as PR #1526. That PR covers the main cell only, not p1.

The pages themselves are not included (third-party content). Anyone can re-fetch the URLs above.
