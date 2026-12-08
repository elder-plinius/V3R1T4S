# Record We Beat — `levine-hat-two-player-value`

target_id: levine-hat-two-player-value
table_url: https://arxiv.org/abs/2508.01737
fetch_time: 2026-10-29T08:07:00Z
http_status: 200
page_sha256: 78a1f96a58a69dd70d64216fb609a7d70c1cb00dc0fa21e92de2eaacc712e6dd

## Published Incumbent Status
- Primary Reference: Clément Bouquet, Salah Chikhi, Timothé Charles, Yanghao Zhou, and Eric Wang, "An analytical framework for the Levine hats problem: new strategies, bounds and generalizations", arXiv:2508.01737v2 [math.PR] (19 Apr 2026).
- Status Source: arXiv:2508.01737v2 retrieved 2026-10-29T08:07:00Z (HTTP 200).
- Published Record:
  - Infinite-stack lower bound: V_2 >= 7/20 = 0.35 via the infinite 7/20 strategies of Carter and Reyes and of Tiefenbruck (OEIS A345255 / A345257), alongside the S5 and R_t families in arXiv:2508.01737v2.
  - Finite-stack exact optima previously established only for h <= 3 by brute force as reported in arXiv:2508.01737v2: V_{2,1} = 1/4, V_{2,2} = 5/16, V_{2,3} = 22/64 = 11/32.
  - For h = 4, Buhler et al. (2021) checked symmetric strategies only (not all asymmetric pairs).
  - Bouquet et al. (arXiv:2508.01737v2, Table 1 & Section 3) reported a numerical lower bound V_{2,4} >= 89/256 = 0.34765625 via local hill climbing, calling its h=4 to 6 bounds likely sharp without proof.
  - Best published upper bound in literature remains V_2 <= 81/224 ~ 0.361607 (Buhler et al., 2021).
- Resolution: This package delivers a full canonical branch-and-bound search over all 178,973,355 restricted growth string states covering all 4^{16} = 4,294,967,296 Player 1 strategies with exact optimal Player 2 response, certifying that max wins is strictly 89 out of 256 with no strategy attaining >= 90 wins. This establishes the exact rational equality V_{2,4} = 89/256 = 0.34765625, confirming the h=4 bound that arXiv:2508.01737v2 calls likely sharp without proof.
