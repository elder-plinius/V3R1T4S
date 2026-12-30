# Criterion Skeptic Review — `guts-weenie-rule-strong-equilibrium`

context: independent criterion verifier (fresh 2026-12-29 audit)
target_id: guts-weenie-rule-strong-equilibrium

## 1. Bank Criterion & Scope Alignment (`CONFIRMED_PARTIAL`: `p1` + `p2`)
- `panel/gate.md` sets `status: CONFIRMED_PARTIAL` and `README.md` quotes `confirmed_scope` verbatim under `## What`, explicitly disclaiming general `n >= 6`.
- Satisfies `p1` (`n=4`, `[0,1]^3`) and `p2` (`n=5`, `[0,1]^4`) exact global nonnegativity certificates over every ordering chamber and boundary.

## 2. Independent Verification of Payoff Definition, Boundaries, and Ball Coverage
- Re-derived `alpha(a, t_2, ..., t_n)` directly from event payoffs in `Q[a]/(3*a^{n-1} - 1)` and confirmed exact agreement with all `poly_sparse` and `poly_str` chamber polynomials in `certificates_n4.json` and `certificates_n5.json`.
- Verified `C^0`/`C^1` boundary agreement across every face `t_{k+2} = a`, distinct one-sided second derivatives at `(a, ..., a)` (`4*a^2` vs `8*a^2` for `n=4`; `5*a^3` vs `10*a^3` for `n=5`), exact `LDL^T` PD for all chamber Hessians, and the 7-term `C3` SOS identity.
- Verified zero-unresolved rational centered-form B&B across all chambers (`n=4`: 2,151 boxes, 23 ball-covered; `n=5`: 12,748 boxes, 69 ball-covered) paired with `certify_local_ball` remainder bounds across all 9 local cubes.
- Verified reconciled full `C0` simplex Bernstein counts (`31` positive + `4` zero = `35` for `n=4`; `121` positive + `5` zero = `126` for `n=5`; `min_overall_coefficient: 0.0`, `all_nonnegative: true`).

pass: true
