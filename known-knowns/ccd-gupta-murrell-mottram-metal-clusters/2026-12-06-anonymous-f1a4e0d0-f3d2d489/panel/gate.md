# Honesty gate (run main session), 2026-12-06T07:21:19Z

Claim: claim/result/Zn107.xyz (sha256 f3d2d489a948da00ecf9ca0aaf3f0eb92632f1aec6e57425d0b8b52a465b787b), Zn Gupta N = 107.

- reproduce.md (fresh subagent): pass: true. Own checker; all 123 posted files calibrate to 5.0e-7 eV; E -143.291815546716;
  30-digit gradient 5.8e-12; 6 zero modes, 0 negative; posted 107 polishes 0.0119725 eV higher; deterministic.
- criterion.md (fresh subagent): pass: true, clause by clause; live table re-fetched once (HTTP 200, unchanged).
  Soft point: the published-value clause rests on a best-effort web/arXiv search (not a Scholar crawl); the NOVELTY
  skeptic's independent search agrees (Lai et al. CPC 2025 is Ag only). Not a hedge on any clause.
- novelty.md (fresh subagent, repair round 1): pass: true. Round 1 (panel/novelty_round1_superseded.md) also passed
  but noted the package did not name its seed; the seed (posted CCD Zn 106 + one atom, relaxing into the posted 107
  basin) was added to claim/CLAIM.md and a new fresh NOVELTY skeptic re-ran the full check: every trivial edit of the
  seed and of the neighbouring published objects (CCD 106/107/108, repo record Zn_106, Cd/Pb relabels) stops at
  -143.279843019; margin 0.011973 eV. The seed paragraph changes nothing the REPRODUCE and CRITERION skeptics checked.
- Downgrade checks: no reproduction mismatch; value strictly below the live table by 0.011973 eV >= 1e-4; table fetches
  today (07:06-07:18 UTC, < 6 h old); one cell; no evasion (one plain request per URL); no stretched quantifier (local
  minimum, not global, stated); no benchmark baseline involved.

status: CONFIRMED_SOLUTION
confirmed_scope: The 107-atom structure in result/Zn107.xyz is a certified local minimum (30-digit ||g|| = 5.8e-12, exactly 6 Hessian zero modes, no negative modes) of the Cleri-Rosato zinc Gupta potential that reproduces all 123 posted Cambridge Cluster Database Zn energies to 5e-7 eV, with energy -143.291815546716 eV, 0.011973 eV below both the live CCD table N = 107 entry (-143.279843 eV, re-fetched 2026-12-06T07:08:45Z) and the polished posted N = 107 structure, and below every hosted improvement or published value my search found; it is not shown to be a global minimum.
