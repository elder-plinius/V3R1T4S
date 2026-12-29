# Honesty Gate — `myerson-vs-anonymous-reserve-gap`

status: CONFIRMED_SOLUTION
confirmed_scope: An explicit regular 5-buyer auction instance (`object/instance_5buyer.json`, four rational triangular buyers `Tri(v_i, q_i)` plus `Tri(inf)`) certifying Myerson `OPT / sup_{r >= 0} AR(r) = 108154841521/50000000000 = 2.16309683042 >= 2.1600` under the full regular-distribution criterion, evaluated with outward-rounded 60-digit interval arithmetic including the limiting endpoint `lim_{r -> inf} AR(r) = 1` (improving upon the JLTX four-buyer numerical example at `2.1596`).

## Gate Audit Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Independent verification of JLTX 3-buyer and 4-buyer calibration; certified 5-buyer exact rational parameters yield exact rational OPT = 108154841521/50000000000 = 2.16309683042, finite cutoffs AR(v_1..v_4) < 1.0 under 20-decimal ceiling enclosures, and limiting endpoint lim_{r->inf} AR(r) = 1.0, proving OPT / sup_{r >= 0} AR(r) = 2.16309683042 >= 2.16000000).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Primary reference arXiv:1804.00480 Theorem 3 provided 4-buyer ratio ~2.1596; status source arXiv:2411.03583 confirmed open ratio gap; TROPHY_CASE.md and open PRs contain zero competing claims; first certified regular instance >= 2.1600).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Explicit 5-buyer regular instance with rational parameters, certified lower bound on OPT, certified upper bound on AR over all r >= 0 via Lemma 9 and closed-form antiderivatives, ratio >= 2.1600; meets the full criterion (regular instance; p1 nonregular track not claimed)).
- **Downgrade Checks**: Zero hedging, zero reproduction mismatches, zero stretched criteria, zero leaks. Final status is CONFIRMED_SOLUTION.
