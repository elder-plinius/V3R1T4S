# Novelty skeptic verdict: VarBench Heisenberg/triangular_144_O

context: subagent (fresh Claude Code general-purpose agent, saw only claim/)

Claim under test: an SU(2) MPS (block2, M = 800 multiplets, diagonal site order) with exactly contracted
<H> = -298.56125011189005 (Pauli units, H = sum over 385 bonds of sigma_i . sigma_j, open 12 x 12 triangular
rhombus) = -0.5183355 per site in spin-1/2 units. sigma_new = 0 is taken as given (exact contraction). I did not
re-check the energy; that is the other skeptics' job. This verdict covers novelty only.

## 1. Status source (live VarBench table), one plain request each, User-Agent "V3R1T4S-agent"

| URL | UTC time | HTTP | value read |
|---|---|---|---|
| https://raw.githubusercontent.com/varbench/varbench/main/Heisenberg/triangular_144_O.md | 2026-12-09T08:19:30Z | 200 | 5 rows. Best (lowest) row: **-296.677327164**, DMRG bond dimension 3000, sigma blank (0), variance 37.53968. Others: -294.896 (2D gated RNN, arXiv:2207.14314, sigma 0.060), -294.6224149903317 (DMRG chi 1024), -278.5075 (RBM), -274.157 (Jastrow). sha256 231ddfa2...4f109b126, the same as the claim's copy. |
| https://api.github.com/repos/varbench/varbench/commits?per_page=5 | 2026-12-09T08:19:37Z | 200 | latest commit 390a21eab7eb, 2024-10-22 ("Add Science badge"). No newer commits. |
| https://api.github.com/repos/varbench/varbench/commits?path=Heisenberg/triangular_144_O.md | 2026-12-09T08:19:38Z | 200 | last change to this file: 7072e7be6d33, 2024-08-13 ("Add links for RNN") |
| https://api.github.com/repos/varbench/varbench/pulls?state=open | 2026-12-09T08:19:37Z | 200 | 1 open PR (#5, 2023-04-02, symmetry-projected RBM and Lanczos). I listed its files at 2026-12-09T08:19:43Z (HTTP 200). It touches square and triangular_36_P files only, **not triangular_144_O**. |
| https://api.github.com/repos/varbench/varbench/pulls?state=closed | 2026-12-09T08:19:44Z | 200 | 38 closed PRs. The only one for this cell is #19 (2024-08-02, not merged). I fetched its diff at 2026-12-09T08:19:49Z (HTTP 200): it only changes the reference link of the DMRG-3000 row. No energy is changed. |
| https://api.github.com/repos/varbench/varbench/releases | 2026-12-09T08:19:38Z | 200 | v1.1.0 (2024-08-27), v1.0.0 (2023-08-18). Both are older than the table's last change. |
| https://api.github.com/repos/varbench/methods/releases | 2026-12-09T08:22:51Z | 200 | v1.0.0 (2024-08-27), no assets. No published MPS or state files. |
| https://api.github.com/repos/varbench/methods/commits?per_page=3 | 2026-12-09T08:22:51Z | 200 | latest 2024-08-17 |

## 2. Literature (last 24 months, plus the table's references)

| URL | UTC time | HTTP | finding |
|---|---|---|---|
| https://arxiv.org/html/2505.20406v3/energies_open_ab.svg | 2026-12-09T08:20:11Z | 200 | Fig. 14 of arXiv:2505.20406v3 (RNN, open-boundary triangular). Values below. |
| https://arxiv.org/html/2505.20406v3 | 2026-12-09T08:20:11Z | 200 | Text: "Each variational energy is estimated with 10 x 10^3 samples". Fig. 14(b) shows variances per site. Table 4 lists the three OBC runs (U_sq L=2n, U_sq L=6n, U_tri L=6n). The comparison table gives the OBC thermodynamic-limit extrapolation -0.5497, which is not a finite-size variational energy. |
| https://arxiv.org/abs/2207.14314 | 2026-12-09T08:22:24Z | 200 | Source of the table's RNN row (-294.896). Its abstract says RNN beats DMRG only for sizes of 14 x 14 and larger, so its 12 x 12 value is not the best. |
| https://arxiv.org/html/2602.02665v1 | 2026-12-09T08:22:26Z | 200 | Transformer NQS for the triangular HAF up to 42 x 42: "All calculations are performed on periodic L x L clusters". Different system. |
| https://arxiv.org/html/2606.02794v1 | 2026-12-09T08:22:29Z | 200 | Transformer scaling laws, triangular 12 x 12 to 20 x 20, periodic boundary conditions. Different system. |
| https://arxiv.org/html/2611.04333v1 | 2026-12-09T08:22:31Z | 200 | LaQX toolkit. No open triangular Heisenberg 12 x 12 energy. |

**How I read Fig. 14 from the vector SVG.** I calibrated the axes from the tick coordinates in the SVG's own drawing frame:
- x axis: 1/L = 0 at 96.77694 and 0.025 at 146.83675.
- y axis: -0.55 at 75.80912 and -0.50 at 322.30137.

I then converted each marker's centre (its translate transform) to data values. Fig. 14(a), all series at L = 12 (E/N, spin-1/2 units):

| series | E/N | E (Pauli) |
|---|---|---|
| U_tri, L=6n (teal triangle) | **-0.5174812** | **-298.0692** |
| U_sq, L=6n | -0.5165748 | -297.5471 |
| U_sq, L=2n | -0.5165498 | -297.5327 |

This confirms the claim's value of -0.51748122.

Fig. 14(b) at N = 144 gives Var/N = 0.01260 (U_tri), 0.01497 (U_sq 6n) and 0.01624 (U_sq 2n), in spin-1/2 units. Cross-check: the U_sq 2n value matches the VarBench RNN row's variance (37.824 / 16 / 144 = 0.0164). With 10^4 samples, sigma_pub = 4 sqrt(Var/N x 144 / 10^4) in Pauli units:
- U_tri: 0.054
- U_sq 6n: 0.059
- U_sq 2n: 0.061

These assume independent samples, which holds for autoregressive RNN sampling.

**arXiv API searches.** Each was one request, HTTP 200, between 2026-12-09T08:21:44Z and 08:22:04Z. A first attempt over http at 08:21:18 to 08:21:34Z got HTTP 301 redirects, not blocks, so I re-issued the queries once over https. The queries were:
1. abs "triangular" AND "Heisenberg" AND "open boundary"
2. abs "triangular lattice" AND "Heisenberg" AND "variational"
3. abs "triangular" AND "Heisenberg" AND "DMRG"
4. abs "triangular" AND "Heisenberg" AND (neural OR transformer OR PEPS)
5. all "varbench"
6. abs "triangular" AND "12x12"

Recent hits I screened from abstracts:
- 2612.08449, 2611.04333, 2607.14766, 2606.31021 (iPEPS), 2606.02794, 2605.26814 (small-N SSE), 2602.14892, 2602.02665, 2601.14458, 2512.08768, 2510.04907 (iPEPS), 2507.21236, 2505.20406, 2504.12411 and 2503.09695.

Apart from 2505.20406, none reports a finite-size variational energy for the open 12 x 12 triangular Heisenberg model.

## 3. V3R1T4S repo (github.com/elder-plinius/V3R1T4S)

| URL | UTC time | HTTP | finding |
|---|---|---|---|
| https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md | 2026-12-09T08:19:53Z | 200 | No mention of varbench, triangular, Heisenberg or 144. |
| https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns | 2026-12-09T08:19:54Z | 200 | 92 entries, none for VarBench or Heisenberg. |
| https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all&per_page=100 | 2026-12-09T08:19:54Z | 200 | latest 100 PRs. The only triangular hits are HP-folding claims, which are unrelated. |
| https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+varbench | 2026-12-09T08:20:04Z | 200 | 1 hit: PR #637 (open, J1J2/square_100_P_0.9). This is a different cell. |
| same search, "triangular_144_O" | 2026-12-09T08:20:05Z | 200 | 0 hits |
| same search, "Heisenberg triangular" | 2026-12-09T08:20:06Z | 200 | 0 hits |

## 4. Trivial-edit check

No published state object for this cell is downloadable:
- The DMRG rows publish code only.
- varbench/methods v1.0.0 has no release assets.
- The RNN papers publish energies, not MPS.

The claimed object is a new SU(2) MPS. It cannot come from deletion, restriction, relabelling or symmetry of a published object, because no such object exists. The ordering choice (lattice relabelling) does not create energy. The RNN papers use the same 385-bond graph up to reflection (relabelling), so they describe the identical system.

## 5. Margins (sigma_new = 0; E = -298.56125011)

| comparator | E_pub (Pauli) | sigma_pub | required margin | E_pub - E | result |
|---|---|---|---|---|---|
| table best, DMRG chi 3000 | -296.677327 | 0 | 2.99e-4 | 1.88392 | beats |
| table RNN (arXiv:2207.14314) | -294.896 | 0.060 | 0.180 | 3.665 | beats |
| arXiv:2505.20406v3 Fig 14(a), U_tri, L=12 | -298.0692 | 0.054 | 0.162 | 0.492 | beats |
| arXiv:2505.20406v3, U_sq 6n | -297.5471 | 0.059 | 0.176 | 1.014 | beats |
| arXiv:2505.20406v3, U_sq 2n | -297.5327 | 0.061 | 0.184 | 1.029 | beats |

The U_tri result would still beat the bar if sigma_pub were as large as 0.164, three times the estimated value.

## What I could and could not read

**Read:** every URL above, each returning HTTP 200; no source was blocked.

**Not done or not available:**
- No general web or Google Scholar search, no GitHub-wide code search, and no non-arXiv journals.
- The arXiv searches are abstract-keyword queries, so a paper that reports an open 12 x 12 energy only in its body, without these words in its abstract, could be missed.
- For the V3R1T4S PR listing I read only the latest 100 PRs directly. Older PRs were covered by the GitHub issue search.
- I did not verify the claimed energy itself.

novelty: PASS. The claim strictly beats the live table's best row (-296.677327164) and every published finite-size variational energy I found for the identical system, the best being arXiv:2505.20406v3 RNN U_tri at -298.0692 ± 0.054, each by more than the required margin.

pass: true
