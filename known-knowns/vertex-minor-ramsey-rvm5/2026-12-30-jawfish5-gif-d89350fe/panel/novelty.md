# Novelty Skeptic Report — `vertex-minor-ramsey-rvm5`

context: subagent
date: 2026-12-30
target_id: vertex-minor-ramsey-rvm5
claim_summary: `object/p30.g6` (bordered Paley graph $P_{29} + K_1$, $N = 30$) has $\beta(G) = 7 \le 7$, giving $R_{\mathrm{vm}}(8) \ge 31$.

## 1. Primary Status Source Check

Fetched once honestly with `User-Agent: V3R1T4S-hunter (jawfish5-gif; Grok Bot Newton)` (no retries):

- **URL:** `https://arxiv.org/abs/2604.13434`
- **HTTP status:** `200`
- **Time:** `2026-12-30 09:43:08 MST` (`2026-12-30T16:43:08Z`)
- **Version:** `[v1] Wed, 15 Apr 2026 03:27:16 UTC` (Ji Ho Bae, *Vertex-minor Ramsey numbers: exact values and extremal structure*) — unchanged since `target.json` (`status_checked: 2026-10-30`).
- **Value for $k = 8$:** Corollary 6.3 gives explicit lower bound $R_{\mathrm{vm}}(8) \ge 23$, i.e., **$N = 22$** vertices with $\beta(G) \le 7$ (constructed by disjoint union of Bae's 10-vertex extremal graphs with $K_2$ / $\overline{C_6}$). Neighbouring cells in Corollary 6.3: $k=5 \Rightarrow N=12$, $k=6 \Rightarrow N=16$, $k=7 \Rightarrow N=20$, $k=9 \Rightarrow N=26$.

## 2. V3R1T4S Repository Check (Local & Live GitHub)

Checked both the local V3R1T4S copy and live `https://github.com/elder-plinius/V3R1T4S` (via GitHub REST API with identifying User-Agent, HTTP 200):

- **`TROPHY_CASE.md` (local & live sha `18b731d7d4bf99efd323d48740284daccb8501b0`):** 0 entries for `vertex-minor-ramsey-rvm5` or any vertex-minor Ramsey bound.
- **`known-knowns/` (local & live, 98 directories):** no `vertex-minor-ramsey-rvm5` directory.
- **Releases & release assets:** 0 releases on `elder-plinius/V3R1T4S`.
- **Open and closed pull requests / issues:** inspected latest 100 PRs and ran GitHub Search API queries (`vertex-minor`, `rvm5`, `2604.13434`, `Ramsey`, `Paley`). Zero PRs or issues relate to `vertex-minor-ramsey-rvm5` or vertex-minor Ramsey numbers.

## 3. Literature & Code Search (Last 24 Months: 2025–2026)

Checked arXiv, Zenodo, aiXiv (`aixiv.science` and `aixiv.online`), GitHub, Project Diderot, Hexagon, ideosphere.ai, and workshop open-problem lists for follow-ups to `arXiv:2604.13434` and `arXiv:2602.09049`:

- **Ascoli, B. Frederickson, S. Frederickson, McFarland, Post (`arXiv:2602.09049`, Feb 2026; LIPIcs APPROX/RANDOM 2026):** introduces $R_{\mathrm{vm}}(k)$ and proves $(1+o(1))k^2/(2\log_2 3) \le R_{\mathrm{vm}}(k) \le 2^k - 1$. Probabilistic lower bound only; no explicit $k=8$ graph.
- **Chao & Xu (`arXiv:2603.13600v3`, May 2026):** random graph vertex-minor universality; no explicit $k=8$ graph.
- **2026 Barbados Graph Theory Workshop Open Problems (Problem 12, McFarland):** restates $\Omega(k^2) \le R_{\mathrm{vm}}(k) \le 2^k - 1$; no explicit $k=8$ graph.
- **Zixuan He (Zenodo `24807952`, 2026), Ronak Patel (`github.com/ronak14p/vertex-minor-ramsey-five`, 2026), Zi-Ning Ye (`aixiv.online/abs/2612.04942` & `2612.06468`, Zenodo `25206379`, Dec 2026):** independently settle **$R_{\mathrm{vm}}(5) = 15$**, using Danielsen & Parker's $n=14$ circulant (`deg(Q)=4`) for the lower bound and exhaustive extension/core elimination for the upper bound. None gives a new explicit lower-bound graph for $k = 8$. (Note: $k=5$ is now closed at $N=14$, whereas $k \in \{6,7,8,9\}$ remain open.)
- **Project Diderot Batch 18, Result 10 (`projectdiderot.com/papers/7ea2f196-a98b-4d31-b8f8-062f02b106ee`, Nov 26, 2026) & `github.com/fightandwin/vertex-minor-ramsey-1.4622-affine-cover` (2026):** improve the general *upper* bound to $R_{\mathrm{vm}}(k) \le (1.462202+o(1))^k$ via Rains/Aaltonen quaternary code bounds. No explicit lower-bound graph for $k=8$.
- **Tripodo (Hexagon `2612.00113`, Dec 1, 2026; `github.com/jjtripodo-lgtm/vertex-minor-threshold`):** proves two-point concentration for edgeless vertex-minors of $G(n,1/2)$; finite checks only up to $n \le 6$.
- **Goodenough & Sales (`arXiv:2608.21526`, Aug 2026), Grier–Pashayan–Schaeffer (`arXiv:2610.02037`, Oct 2026, nearest stabilizer product states), Goodenough (`arXiv:2611.08620`, Nov/Dec 2026), `arXiv:2608.07847`, `arXiv:2611.05961`:** none computes $\beta(P_{29}+K_1)$ or exhibits an explicit $N \ge 30$ graph with $\beta \le 7$.
- **Oumazouz (JCMCC 126, 2025):** studies LC sequences of Paley graphs only for $p \le 13$.
- **ideosphere.ai:** no vertex-minor Ramsey or $P_{29}+K_1$ interlace-polynomial results found.

## 4. Older Literature Under Equivalent Names

Searched under all equivalent formulations of $\beta(G)$: degree of the interlace polynomial $Q(G)$ ($\deg Q(G)$), $\log_2 \mathrm{PAR}_{IHN}$ (peak-to-average power ratio under $\{I,H,N\}^n$ transforms), maximum independence number over the LC orbit ($\lambda(G)$), maximum nullity of $A[S]+D$ over $\mathbb{F}_2$, geometric measure of entanglement of graph states, and the $[[30,0,12]]$ self-dual additive $\mathbb{F}_4$-code:

- **Aigner & van der Holst (LAA 2004), Riera & Parker (WCC 2005 / Coding & Cryptography 2006), Danielsen & Parker (SETA 2004 / `arXiv:cs/0504102`, MSc thesis `quant-ph/0503236`, PhD thesis 2008, `arXiv:0804.2576v2` / DAM 158(6) 2010):** establish $\beta(G) = \lambda(G) = \deg Q(G) = \log_2 \mathrm{PAR}_{IHN}(G)$.
- **Danielsen & Parker (`arXiv:0804.2576v2`, Table 6)** compute $\deg(Q)$ for graphs from optimal/circulant self-dual quantum codes only up to **$n = 25$**.
- They explicitly mention in `arXiv:0804.2576v2` (and Danielsen's 2008 PhD thesis) that bordered quadratic residue codes (extended Paley graphs) yield optimal quantum codes at lengths $5, 6, 29, 30$ (specifically $[[30,0,12]]$), and Danielsen's 2008 PhD thesis explicitly poses as an open problem: *"Is it possible to give a bound on the size of the largest independent set in the LC orbit of a Paley graph, or any other family of graphs?"* In `arXiv:cs/0504102` and his MSc thesis, only a non-exhaustive sample (~10 million graphs) of the $[[30,0,12]]$ LC orbit was explored; $\deg Q(P_{29}+K_1)$ / $\lambda(P_{29}+K_1)$ / $\mathrm{PAR}_{IHN}$ was **never computed or published**.
- **No other paper** found in coding theory, graph theory, or quantum graph-state literature publishes $\beta(P_{29}+K_1) = 7$ or any explicit graph with $N \ge 30$ and $\beta \le 7$.

## 5. Propagated Bar & Comparison with Published Objects

Because $\beta$ is additive under disjoint union ($\beta(G_1 \sqcup G_2) = \beta(G_1) + \beta(G_2)$), valid propagation from published objects in neighbouring cells yields the following bars for $k = 8$ ($\beta \le 7$):

| Prior source | Construction / propagation | Order $N$ | $\beta$ | Note |
|---|---|---|---|---|
| Bae (`arXiv:2604.13434`, Cor. 6.3 — status source) | Disjoint union of 10-vertex extremals ($\beta=3$) + $K_2$ | 22 | $\le 7$ | Spec baseline |
| Danielsen & Parker (`arXiv:0804.2576v2`, Table 6) | Printed $n=25$ circulant `(0000011111001100111110000)` ($\deg Q = 6$) $\sqcup K_2$ | 27 | $\le 7$ (face value) | Noted in `CLAIM.md` |
| Danielsen & Parker (`arXiv:0804.2576v2`, Table 6) | Printed $n=23$ circulant `(00000111110110111110000)` ($\deg Q = 5$) $\sqcup \overline{C_6}$ ($\beta=2$) | **29** | $\le 7$ (face value) | Missed in `CLAIM.md`; see erratum note below |
| Verified Table 6 circulants (spot-checked via `code/cert_subspace_mt.cpp`) | $n=23$ circulant ($\beta=6$) $\sqcup K_2$, or $n=25$ circulant ($\beta=7$) | **25** | 7 | Spot-check found `has_Ek=1` at $k=6$ for printed $n=23$ string (matching Danielsen's 2008 PhD thesis Table 6, which had $\deg Q = 6$) and `has_Ek=1` at $k=7$ for printed $n=25$ string |

Under **every** reading of the prior literature (whether $N = 22$, $N = 25$, $N = 27$, or the face-value propagated bar $N = 29$), the claimed **$N = 30$ strictly beats everything known** ($30 > 29$).

## 6. Does Certifying a Previously Uncomputed $\beta$ for a Well-Known Graph Count as New?

**Yes.** Under the novelty instruction:

1. `object/p30.g6` ($P_{29} + K_1$, the $[[30,0,12]]$ bordered Paley graph) is a well-known classical graph, **not** a trivial edit (deletion, restriction, disjoint-union propagation, relabelling, symmetry, or local polish) of any published object in the $R_{\mathrm{vm}}(k)$ / $\deg Q(G)$ table (which terminates at $n = 25$).
2. `CLAIM.md` and `object/witness.json` explicitly name the graph as the known bordered Paley / extended quadratic residue graph $P_{29}+K_1$ ($[[30,0,12]]$) and credit Danielsen & Parker (`arXiv:0804.2576v2`). (For full credit under V3R1T4S rules, the final package should also cite Paley 1933 and Calderbank–Rains–Shor–Sloane 1998.)
3. Certifying a previously uncomputed extremal/Ramsey invariant ($\beta(G) = 7$, i.e., $R_{\mathrm{vm}}(8) \ge 31$) on a classical graph that strictly beats all known lower bounds and propagated bars ($30 > 29$) is a genuine new record for cell $k = 8$ (analogous to classical Paley Ramsey lower bounds).

## 7. Sources Not Directly Readable in Full

- **Zenodo record `24807952`** (Zixuan He, *The vertex-minor Ramsey number for five independent vertices*, 2026): direct PDF curl returned an HTML gate and the Zenodo API returned empty metadata, but the full abstract, Theorem 1, and Section 4 enumeration table were verified via indexed excerpts showing it addresses only $R_{\mathrm{vm}}(5) = 15$.
- **Paywalled journal versions** of older coding-theory/combinatorics papers without open preprints could not be downloaded in full, though the primary prior-art paper (Danielsen & Parker, DAM 2010) was inspected in full via `arXiv:0804.2576v2` and Danielsen's 2008 PhD thesis.

## Verdict

The primary status page (`https://arxiv.org/abs/2604.13434`) was fetched honestly (HTTP 200) and confirms $N = 22$ for $k = 8$. Across the V3R1T4S repository/PRs, 2025–2026 follow-ups, and older literature under all equivalent names, the best prior explicit bound for $k = 8$ ($\beta \le 7$) is at most $N = 29$ (face-value disjoint-union propagation from Danielsen & Parker `arXiv:0804.2576v2` Table 6; $N = 25$ on verified Table 6 circulants; $N = 22$ in Bae `arXiv:2604.13434`). Certifying $\beta(P_{29}+K_1) = 7$ at $N = 30$ strictly beats all prior values and is not obtainable by trivial edits of any published table object.

pass: true
