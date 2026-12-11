# Honesty Gate

status: CONFIRMED_SOLUTION
confirmed_scope: The 5-tier exact-rational interval certificate cert/manifest.json (sha256 654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa, 1,739,318 unique 4D cells) satisfies full criterion (V-b) for target arch-comp-ainncs-docking-full-initial-set on the unmodified Kiguli/ARCH-COMP2026 Docking benchmark (commit d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26; model.onnx sha256 cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7), proving continuous-time property (14) sqrt(vx^2 + vy^2) <= 0.2 + 2*0.001027*sqrt(sx^2 + sy^2) for every initial state in X0 = [70, 106]^2 x [-0.28, 0.28]^2 and all t in [0, 40] s under 1 s zero-order hold with exact-real / float64-bounded controller semantics.
gated_utc: 2026-12-10T03:14:34Z
target_id: arch-comp-ainncs-docking-full-initial-set

## Panel Review Summary

All three independent fresh-context skeptics (`context: subagent`) read only `claim/` (plus read-only repo/bank/live status checks permitted by role) and returned `pass: true` with zero hedging and zero discrepancies:

- **REPRODUCE (`panel/reproduce.md`):** `pass: true` — wrote an independent from-scratch verifier before reading `claim/verify_cert.py` and exhaustively verified all `1,739,318` cells (`1,730,828` non-terminal + `8,490` terminal), exact rational `X0` cover (`63,504 / 63,504` tier-0 cells, `0` gaps), `min_u_slack = +1.265901245585e-04`, global max continuous-time `g(t in [0, 40]) = -0.001930387737 <= 0` across all 8 analytically monotone slices (`13,846,624` slice checks), and all `57,750,271` child transitions (`0` uncovered) in `0.04930 CPU-hours` (<< 24 CPU-hours). Also reproduced `claim/verify_cert.py --method asymmetric` (`+1.266003e-04`, `-0.00193039`, `0.04825 CPU-hours`, `PASS`) and `--method parallel` twice identically (`+1.265901e-04`, `-0.00193039`, `PASS`).
- **NOVELTY (`panel/novelty.md`):** `pass: true` — re-fetched primary `status_source` (`https://easychair.org/publications/paper/GsKW` at `2026-12-10T02:50:21Z`, HTTP `200`, sha256 `6c42855dd27c0af6fc18b58a44428c8208bf7747ca6a63c068256786600b1382`, < 1 hour old) and `Kiguli/ARCH-COMP2026` (`d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26`, HTTP `200`), confirmed no ARCH-COMP27 report or repository exists, confirmed zero V3R1T4S `TROPHY_CASE.md` / `known-knowns/` / PR hits, and audited 2024–2026 literature through December 2026 (`arXiv:2609.16298` CLIPPER, `arXiv:2611.20781v2` ReachECO, etc.) verifying that full-`X0` continuous-time verification strictly beats all published results (best prior sound result: JuliaReach `[-0.14, 0.14]^2`, 25% of velocity area).
- **CRITERION (`panel/criterion.md`):** `pass: true` — verified character-for-character verbatim match (2,741/2,741 chars) against `repo/bank/targets.json`, audited all three unmodified benchmark files and exact 11-node ONNX graph, verified exact rational 4D partition volume `254016/625` of the `67,881` `min_k == 0` boxes, proved finite-horizon backward induction over the multi-tier `min_k` cell graph (including spatial cycles and `k = 0, 40` boundaries), confirmed full `(V-b)` compliance (not subsumed, not merely `p1` or `p2`), and set exact `confirmed_scope`.

## Honesty Gate Audit

- Hedging panelist: none (each role confirmed its full scope without caveats; complementary numerical/novelty/criterion scopes all passed cleanly).
- Reproduction mismatch: none (all independent verifiers agree to 7–12 digits).
- Live status fetch age: `< 30 minutes` (`2026-12-10T02:50:21Z` < 6 hours); single plain GETs HTTP `200`, zero evasion.
- Stretched criterion / hidden quantifier / wider scope: none (`confirmed_scope` explicitly names exact-real / float64-bounded controller semantics matching `(V-b)` verbatim).
- Null test: not required (deterministic formal interval proof certificate; frozen in `PREREG.md`).
- Packaging required next: open target (`disclosure: open`) -> build `outbox/2026-12-10-anonymous-f1a4e0d0-654100f9/` and pass `kit/check_run.py --package` and workspace `kit/check_run.py`.
