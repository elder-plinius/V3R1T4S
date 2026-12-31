context: subagent

# Novelty skeptic (live-network re-panel)

- Target: `muonic-molecular-ions-weakly-bound-states-energies` (main criterion)
- Cell: `dt-mu (1,1)` (`L = 1`, natural parity `(-1)^L = -1`, `sym = 0`, charges `[+1, +1, -1]`, exact `arXiv:2503.17389` eq. (14) masses in muon-atomic units with centre of mass removed)
- Claimed object (`claim/object/`): 9,600-function real-exponent `L = 1` basis in `claim/object/basis.txt` (`sha256 a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9`), generated from the 11-box specification `claim/object/boxes.json` (`sha256 0451dfae6948ad1ae5da47a51becbd1229e2028ca3a4f986035ba20193c8a6a4`, base `N = 1,600` scaled `x6`, `prec = 448`) via `claim/code/mkbasis.py`, together with coefficient vectors `claim/object/vector_first.txt` (`sha256 c1be0082a4b0d4a15abe0bed5b44a25fb7488910717e82a46c03c99aaed128f8`) and `claim/object/vector_second.txt` (`sha256 99300a45a16ed447ea9811b0f098f7c1802fbe88f351479ed3eb18b648a2a8c1`).
- Claimed certified second-root upper bound (`claim/CLAIM.md`, `claim/expected_output.txt`): `lambda_2 in [-0.4820, U]` with `U = -0.48199152652986526388557363823427076330706765115943 (+/- 6.06e-52)`.
- Published bar (`arXiv:2503.17389v1`, Table I, `dt-mu (1,1)`, `N = 3842`): `-0.4819915265298649455`.
- Claimed strict margin: `upper(U) - BAR = -3.1838557363823427e-16` m.a.u. (`3,183.9x` the required `1e-19` m.a.u. margin).

## 1. Live primary status fetch (one plain request, no retries)

- URL: `https://arxiv.org/abs/2503.17389`
- Client: single plain `curl -sS -D ... -o ... -A "V3R1T4S-novelty-skeptic/1.0"` (no retries)
- Fetch UTC time: `2026-12-30T23:41:08Z` (`date -u` at launch; HTTP response `Date:` header `Wed, 30 Dec 2026 23:41:09 GMT`; `Last-Modified: Mon, 24 Aug 2026 21:09:46 GMT`)
- HTTP status: `200` (`HTTP/2 200`, `content-length: 40029`)
- Saved artifacts: `panel_work/novelty_live/arxiv_2503.17389_headers.txt`, `panel_work/novelty_live/arxiv_2503.17389_abs.html`
- `sha256` (`panel_work/novelty_live/arxiv_2503.17389_abs.html`): `426c8337ecf2b47709d0c4b9a57c48fea50d971025a0c26afb722533eed551c6` (bit-for-bit identical to the `2026-12-16` snapshot recorded in `claim/source/scout_table_record.md`)
- Submission history read from live HTML: `From: Alexei M. Frolov`, **`[v1] Mon, 17 Mar 2025 20:02:53 UTC (28 KB)` only** — no `v2`, no journal reference, no revised table.
- Prompt-injection check: full 588-line HTML read directly; standard arXiv abstract page with no agent-directed or injected instructions.
- Primary table and masses verified directly from `claim/source/arxiv_2503.17389v1.pdf` (`sha256 6d35b4b6876974670174af39b2592c06479278708802f4143c0d70ad2e2ef81f`, both extracted text and high-resolution renders of pages 11 and 30):
  - Eq. (14), p. 11: `M_t = 5496.92153573 m_e`, `m_mu = 206.7682830 m_e`, `M_d = 3670.48296788 m_e`, `M_p = 1836.15267343 m_e`.
  - Table I, p. 30, `dt mu ion; (1,1)-state`:
    - `N = 3500`: `-0.4819915 2652986 44014`
    - `N = 3600`: `-0.4819915 2652986 45734` (`-1.720e-16` / +100)
    - `N = 3700`: `-0.4819915 2652986 47858` (`-2.124e-16` / +100)
    - `N = 3800`: `-0.4819915 2652986 48961` (`-1.103e-16` / +100)
    - `N = 3840`: `-0.4819915 2652986 49445` (`-4.84e-17` / +40, `-1.21e-16` per 100)
    - `N = 3842`: `-0.4819915 2652986 49455` (`-1.0e-18` / +2, `-5.0e-17` per 100)
  - Confirmed bar: `-0.4819915265298649455` m.a.u. Frolov's column is visibly unconverged at the `1e-16` scale, so a strict variational improvement of `3.18e-16` m.a.u. at `N = 9,600` is physically consistent with his convergence tail.

## 2. Live `elder-plinius/V3R1T4S` repo, PR, release, and `known-knowns/` checks

All live GitHub checks executed on `2026-12-30` (`~23:41–23:44 UTC`):

- Releases & tags:
  - `gh release list --repo elder-plinius/V3R1T4S --limit 10`: `no releases found`.
  - `gh api repos/elder-plinius/V3R1T4S/tags`: `[]` (no release assets lagging the tree).
- `TROPHY_CASE.md`:
  - Live fetch `https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md` returned HTTP `200`, saved to `panel_work/novelty_live/TROPHY_CASE.live.md`, `sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113` — byte-identical to local `repo/TROPHY_CASE.md`.
  - Zero occurrences of `muon`, `frolov`, `2503.17389`, `dtmu`, `ddmu`, `ttmu`, or `three-body`.
- `known-knowns/muonic-molecular-ions-weakly-bound-states-energies/`:
  - Live `gh api repos/elder-plinius/V3R1T4S/contents/known-knowns/muonic-molecular-ions-weakly-bound-states-energies` matches local `repo/known-knowns/muonic-molecular-ions-weakly-bound-states-energies/` exactly — two entries only:
    1. `2026-11-12-anonymous-f1a4e0d0-e915df6e` (merged via PR `#1066`): `dd-mu (2,0)` partial win `p1` (`L = 2`, `sym = 1`, `N = 480`, `-0.48870832506160774...`).
    2. `2026-11-12-anonymous-f1a4e0d0-2e9f66fb` (merged via PR `#1067`): `tt-mu (2,0)` partial win `p1` (`L = 2`, `sym = 1`, `N = 480`, `-0.51256864796989822...`).
  - Neither covers `dt-mu (1,1)` or `dd-mu (1,1)` (the main criterion) or any `L = 1` state.
- Pull requests (open, closed, merged):
  - `gh pr list --repo elder-plinius/V3R1T4S --state all --search "muonic OR dtmu OR dt-mu OR 2503.17389 OR Frolov" --limit 50`: only `#1066` (merged, `dd-mu (2,0)`) and `#1067` (merged, `tt-mu (2,0)`).
  - `gh pr list --repo elder-plinius/V3R1T4S --state all --search "muon OR ddmu OR ttmu OR weakly-bound OR variational" --limit 50`: `#1066`, `#1067`, plus 3 unrelated PRs (`#1401`, `#821`, `#637`).
  - `gh pr list --repo elder-plinius/V3R1T4S --state all --search "dt-mu OR dd-mu OR tt-mu OR 0.4819915 OR 0.4736867" --limit 50`: only `#1066` and `#1067`.
  - `gh pr list --repo elder-plinius/V3R1T4S --state all --search "2503 OR Coulomb OR triton OR deuteron OR three-body" --limit 50`: `#1066`, `#1067`, plus 28 unrelated PRs (verified `#1219` is gravitational `three-body-equal-mass-rigorous-stability-beyond-eight`, Moth I).
  - `gh pr list --repo elder-plinius/V3R1T4S --state open --limit 50` (50 newest of 621 open PRs, up to `#1640`): zero muonic PRs; inspected the two open integration PRs `#1620` (`game-of-sloanes-complex-line-packings`) and `#1621` (`equidistant-subspace-codes-b2-8-1-4`) — neither touches `muonic-molecular-ions-weakly-bound-states-energies`.

## 3. Last 24 months literature and code search (Dec 2024 – Dec 2026)

- **arXiv API** (`https://export.arxiv.org/api/query?search_query=all:dtmu+OR+all:%22muonic+molecular%22&sortBy=submittedDate&sortOrder=descending&max_results=15`, HTTP `200`, saved to `panel_work/novelty_live/arxiv_api_query.xml`, 12 total results):
  - `arXiv:2610.11499v1` (2026-10-08, Yi Zhang): near-threshold resonances of `dt-mu` near `d-mu(2s) + t` under an effective `2s–2p` splitting (complex-absorbing-potential resonances at meV scale, not the weakly-bound `(1,1)` state below `t-mu(1s) + d`).
  - `arXiv:2605.26432v1` (2026-05-26, Yin, Kou, Chen): review / kinetic model of muon-catalyzed fusion; no three-body bound-state variational calculation.
  - `arXiv:2512.07323v2` (2025-12-08 / v2 2025-12-25; *Phys. Rev. A* 113, 032815 (2026), Wen & Zhu): extended stochastic variational approach with complex scaling for muonic few-body systems; uses MeV mass inputs and achieves `~0.1 eV` (`~1.8e-5` m.a.u.) accuracy (quoting `~0.66 eV` for `dt-mu (1,1)`) — ~11 orders of magnitude coarser than Table I and different masses; no wavefunctions released.
  - `arXiv:2503.17389v1` (2025-03-17, A. M. Frolov): the benchmark paper itself.
  - All 8 remaining hits (`1909.13495` down to `nucl-th/9409021`) are from 1994–2019 at older mass ratios and/or lower accuracy.
- **Zenodo API** (`https://zenodo.org/api/records?q=dtmu+OR+%22dt-mu%22+OR+%22muonic+molecular%22&size=10`, HTTP `200`, saved to `panel_work/novelty_live/zenodo_query.json`, 5 hits):
  - `19153914` (2026-03-21, Georgian Medical Journal — acronym collision "DTMU").
  - `20565888` (2026-06-06, speculative octonion/muonium preprint — unrelated).
  - `24979072` (2026-12-08, Hamzah GRB conjectures — unrelated).
  - `24621277` (2026-11-28, Alhajeri & Alharbi, kinetic model of muon reactivation in compressed DT fuel — no three-body variational bound-state energy or wavefunction).
  - `25031068` (2026-12-10, code/data for Yi Zhang's `arXiv:2610.11499` on `2s–2p` near-threshold resonances — not the bound `(1,1)` state).
- **Web searches** (12 targeted queries across 2024–2026 literature for Frolov, Korobov, Hiyama, Kino, Kamimura, Aznabaev, Puchalski, `2503.17389`, `2512.07323`, `2604.23411`, `2610.11499`, eq. (14) mass strings `5496.92153573` / `3670.48296788`, and `0.4819915265298649455`):
  - `arXiv:2604.23411` (Frolov, Apr 2026): ground-state `1s sigma` energies and mass-interpolation formulas for one-electron diatomic ions `A+ B+ e-`; does not treat muonic `dt-mu (1,1)`.
  - Toyama et al. (*Science Advances* 2026) and Yamashita, Yasuda, Kino (*Phys. Rev. A* 2025): experimental X-ray observation and radiative-decay calculations for `dd-mu` resonance states; no variational `dt-mu (1,1)` energy at eq. (14) masses.
  - Earlier literature (e.g., Frolov *Phys. Lett. A* 389, 1288 (2019) / `arXiv:1806.05388`, Frolov & Wardlaw `arXiv:1008.3010`, Korobov / Bakalov / Kamimura) used older mass ratios (not comparable at `1e-16` m.a.u.), achieved lower precision (`arXiv:2503.17389v1` states its `(1,1)` energies are `~10^3x` more accurate than 2019), and published no wavefunctions.
  - No journal version of `arXiv:2503.17389` and no recalculation of `dt-mu (1,1)` at the eq. (14) masses (CODATA 2018 values) was found.
- **GitHub code searches** (`gh search code` for `"0.4819915265"`, `"2503.17389"`, `"5496.92153573"`):
  - `"0.4819915265"`: only `elder-plinius/V3R1T4S` (`known-unknowns/` and the two `dd-mu`/`tt-mu (2,0)` `PREREG.md` files) plus unrelated floating-point collisions.
  - `"5496.92153573"`: only CODATA 2018 constant tables and `elder-plinius/V3R1T4S`.
  - `"2503.17389"`: `elder-plinius/V3R1T4S`, arXiv RSS/metadata repos, and `peverati/threebody-threshold-masses` (`paper_data/thresholds_Lv/muonic_check.csv`, inspected live via `gh api`). That repo solves only symmetric `dd` (`M = 17.751673`) and `tt` (`M = 26.584936`) at 6-decimal rounded mass ratios (`dd (1,1)` best `-0.47368672949963364`, `~2.1e-10` above Frolov's Table I) and has zero `dt-mu` rows.
  - No published `dt-mu (1,1)` wavefunction or competing energy exists on GitHub, Zenodo, arXiv, or indexed web sources.

## 4. Comparison with same cell, neighbouring cells, and trivial-edit check

- **Same cell, identical masses**: the sole published variational value is Frolov's `arXiv:2503.17389v1` Table I (`N = 3842`): `-0.4819915265298649455` m.a.u. The claimed certified upper bound `U = -0.48199152652986526388557363823427076330706765115943 (+/- 6.06e-52)` strictly beats it by `3.183856e-16` m.a.u. (`>= 1e-19`, not a tie).
- **Trivial-edit and neighbouring-cell check**:
  - No wavefunction has ever been published for `dt-mu (1,1)` (nor for `dd-mu (1,1)` or `dt-mu (2,0)`): Frolov publishes energy/property tables only.
  - The only published wavefunctions in neighbouring cells are the two merged `V3R1T4S` `known-knowns` packages: `repo/known-knowns/muonic-molecular-ions-weakly-bound-states-energies/2026-11-12-anonymous-f1a4e0d0-e915df6e/` (`dd-mu (2,0)`) and `.../2026-11-12-anonymous-f1a4e0d0-2e9f66fb/` (`tt-mu (2,0)`).
  - Tooling note: `claim/code/mkbasis.py` and `claim/code/gen.py` are identical to the general Korobov box generator and symbolic L-angular matrix-element generator in those `known-knowns` `how-we-built-it/` directories.
  - Object independence: the claimed object (`claim/object/boxes.json`, `claim/object/basis.txt`, `claim/object/vector_first.txt`, `claim/object/vector_second.txt`) is completely distinct and cannot be produced by any trivial edit (deletion, restriction, valid propagation rule, relabelling, symmetry, or local numerical polish, alone or combined) of either published `(2,0)` object:
    1. Different Hamiltonian and exchange symmetry: heterogeneous `dt-mu` (`masses [3670.48296788/206.7682830, 5496.92153573/206.7682830, 1]`, `sym = 0`) vs symmetric homogeneous `dd-mu` / `tt-mu` (`sym = 1`).
    2. Disjoint angular-momentum sector: `L = 1` natural-parity rank-1 Cartesian vector prefactors (`types [0, 1, 2]`: `x, y, x - y`) vs `L = 2` rank-2 symmetric traceless tensor prefactors (`types [0, 1, 3]`).
    3. Different spectral index and physical regime: SECOND-lowest root `(1,1)` (extremely weakly-bound `d+ + t-mu` pre-dissociation cluster requiring two vectors `v_first`, `v_second`, a rank-1 shifted inertia lower bound in `claim/code/cert.cpp`, and diffuse exponent boxes down to `a = 0.0005, c = 0.0101`) vs lowest root `(2,0)` (single Rayleigh quotient).
    4. Zero parameter overlap: `N = 9,600` functions from 11 boxes (`seeds [1, 11, 2, 12, 31, 4, 5, 15, 6, 32, 33]`) vs `N = 480` from 3 boxes (`seeds [1, 2, 3]`); direct comparison verifies `0` shared basis rows and `0` shared `(a, ai, b, bi, c, ci)` exponent triples between `claim/object/basis.txt` and either published `object/basis.txt`.

## 5. Limits of check

- Certificate arithmetic, Hamiltonian sign/factor conventions, and independent recomputation are outside the NOVELTY skeptic's remit and left to the other panel members.
- Searches cover arXiv, Zenodo, GitHub, `elder-plinius/V3R1T4S`, and indexed web sources; unindexed or paywalled tables not appearing in those indexes cannot be ruled out with absolute certainty, though no evidence of any competing eq. (14)-mass `dt-mu (1,1)` calculation exists.

novelty: CONFIRMED (live `arXiv:2503.17389` fetch HTTP 200 at `2026-12-30T23:41:08Z`, `v1` only; strictly beats the sole published eq. (14)-mass value `-0.4819915265298649455` by `3.183856e-16` m.a.u.; no competing PR, release, `known-knowns/` entry, or 24-month paper/code; object is independent of published `(2,0)` wavefunctions).

pass: true
