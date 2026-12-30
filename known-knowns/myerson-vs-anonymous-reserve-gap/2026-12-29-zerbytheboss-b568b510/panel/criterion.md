# Criterion Review — `myerson-vs-anonymous-reserve-gap`

context: independent criterion verifier (fresh 2026-12-29 audit)
target_id: myerson-vs-anonymous-reserve-gap

## Summary
The package (`README.md`, `object/instance_5buyer.json`, `verify-it-yourself/verify_certificate.py`, `panel/gate.md`) satisfies every clause of the full regular-distribution success criterion in `bank/targets.json` for `myerson-vs-anonymous-reserve-gap`. Partial win `p1` (nonregular quasi-regular buyer track) is explicitly disclaimed and not claimed.

## Criterion Checklist

1. **Instance Type, Count, and Regularity (`n >= 2` regular buyers, rational `Tri(v_i, q_i)` with `Tri(inf)` allowed)**
   - `object/instance_5buyer.json` defines `num_buyers: 5` independent buyers: `buyer_0` (`Tri(inf)`, $F_0(x) = x / (x + 1)$) and `buyer_1..4` (`Tri(v_i, q_i)` with exact rational parameters $v_1 > v_2 > v_3 > v_4 > 0$, $q_1, q_2, q_3 \in (0, 1)$, $q_4 = 1$). Every buyer has a piecewise linear concave revenue curve, hence all five distributions are regular. Only one `Tri(inf)` buyer is present.

2. **Part (a): Certified Lower Bound on Myerson `OPT`**
   - Using exact rational arithmetic (`fractions.Fraction`) and JLTX Lemma 1 with `Tri(inf)` contributing its exact limiting revenue `1`:
     `OPT = 108154841521/50000000000 = 2.16309683042`.

3. **Part (b): Certified Upper Bound on `AR = sup_{r >= 0} AR(r)` Over All Reserves**
   - Every region of $r \ge 0$ is bounded: `[0, v_4)`, `(v_{m+1}, v_m)` for $m \in \{1, 2, 3\}$ via JLTX Lemma 9 (`AR'(r) > 0`), and `(v_1, inf)` where `AR(r) = r / (r + 1) -> 1` as `r -> inf` (witnessed at `r = 1,000,000` with `AR(10^6) = 1000000/1000001`).
   - 60-digit outward-rounded `Decimal` intervals rounded upward toward `+inf` at 20 decimal places (`ROUND_CEILING`):
     - `ar_v1_upper = 0.99998298271588931728 < 1.0`
     - `ar_v2_upper = 0.99998379663268585791 < 1.0`
     - `ar_v3_upper = 0.99999527041084986052 < 1.0`
     - `ar_v4_upper = 0.99985982829526882354 < 1.0`
     - `ar_inf_limit = 1`, `max_ar_upper = 1`.
   - `verify_certificate.py` validates every saved inequality against the enclosure and rejects each of the four prior truncated bounds.

4. **Part (c): Ratio Threshold `OPT/AR >= 2.1600` and Track Purity**
   - `certified_ratio_lower_bound = 2.16309683042 >= 2.1600` (margin `+0.00309683042`).
   - `criterion_track: "full_criterion_regular"`, `README.md` disclaims `p1`, and `panel/gate.md` states `confirmed_scope` strictly under the full regular-distribution criterion without any `"1.0 < 1.0"` defect.

pass: true
