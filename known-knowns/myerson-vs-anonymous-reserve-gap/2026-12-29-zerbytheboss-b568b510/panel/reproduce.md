# Reproduce Skeptic Report — `myerson-vs-anonymous-reserve-gap`

context: independent reproduction verifier (fresh 2026-12-29 audit)
target_id: myerson-vs-anonymous-reserve-gap

## Independent Verification Summary

Independently verified `object/instance_5buyer.json` from first principles using `fractions.Fraction` and 60-digit outward-rounded `decimal.Decimal` intervals (with `exp()` monotonicity checks on logarithms), and executed `sh verify-it-yourself/run_checks.sh`.

### 1. Instance Parameters and Regularity
- `buyer_0`: `Tri(inf)` with $F_0(x) = \frac{x}{x + 1}$ on $[0, \infty)$ ($c_0 = 1$).
- Finite triangular buyers `Tri(v_i, q_i)` ($i = 1,\dots,4$):
  - `buyer_1`: $v_1 = 19309/10000 = 1.9309$, $q_1 = 2682/10000 = 1341/5000 = 0.2682$, $c_1 = 25893369/36590000$.
  - `buyer_2`: $v_2 = 10153/10000 = 1.0153$, $q_2 = 5344/10000 = 334/625 = 0.5344$, $c_2 = 1695551/1455000$.
  - `buyer_3`: $v_3 = 7575/10000 = 303/400 = 0.7575$, $q_3 = 7410/10000 = 741/1000 = 0.741$, $c_3 = 224523/103600$.
  - `buyer_4`: $v_4 = 6450/10000 = 129/200 = 0.645$, $q_4 = 1/1 = 1.0$ (point mass at $v_4$).
- Ordering and support checks pass: $v_1 > v_2 > v_3 > v_4 > 0$, $q_1, q_2, q_3 \in (0, 1)$, $q_4 = 1$, and $c_0, c_1, c_2, c_3$ are distinct. Every buyer's quantile-space revenue curve is piecewise linear and concave, so all five distributions are regular.

### 2. Exact Myerson Optimal Revenue (JLTX Lemma 1)
From $\text{OPT} = 1 + \sum_{i=1}^4 v_i q_i \prod_{j=1}^{i-1}(1 - q_j)$:
- Exact rational value: `108154841521/50000000000`
- Exact terminating decimal: `2.16309683042`
- Matches `opt_exact_rational`, `opt_lower_bound`, and `opt_upper_bound` in `object/instance_5buyer.json`.

### 3. Anonymous Reserve Revenue Bounds (60-Digit Outward Intervals)
- On each open interval $(0, v_4)$, $(v_{m+1}, v_m)$ for $m \in \{1, 2, 3\}$, and $(v_1, \infty)$, $\frac{d}{dr}\text{AR}(r) > 0$, with left-continuity at each $v_k$ and non-positive jumps across $v_k^+$, so $\sup_{r \ge 0} \text{AR}(r) = \max\{\text{AR}(v_1), \text{AR}(v_2), \text{AR}(v_3), \text{AR}(v_4), \lim_{r \to \infty} \text{AR}(r)\}$.
- Independent 60-digit outward-rounded enclosures and 20-decimal ceiling upper bounds:
  - `AR(v_1)` $\le 0.99998298271588931728$ (`ar_v1_upper`, $< 1$)
  - `AR(v_2)` $\le 0.99998379663268585791$ (`ar_v2_upper`, $< 1$)
  - `AR(v_3)` $\le 0.99999527041084986052$ (`ar_v3_upper`, $< 1$)
  - `AR(v_4)` $\le 0.99985982829526882354$ (`ar_v4_upper`, $< 1$)
- `Tri(inf)` tail check at $r = 1{,}000{,}000 > v_1$:
  - $\text{AR}(10^6) = 1000000/1000001 > 0.99999527041095892521$, confirming $\lim_{r \to \infty} \text{AR}(r) = 1$ dominates all finite cutoffs and rejecting the earlier finite-only max (`2.163107` ratio).
- Certified ratio:
  - $\text{OPT} / \sup_{r \ge 0} \text{AR}(r) = 108154841521 / 50000000000 = 2.16309683042 \ge 2.1600$ (margin `+0.00309683042`).

### 4. Package Verifier and Regression Rejection
- `sh verify-it-yourself/run_checks.sh` exited with code `0` and printed `PASS`.
- Both independent verification and `verify-it-yourself/verify_certificate.py` reject all four prior truncated 20-decimal values (`0.99998298271588931727`, `0.99998379663268585790`, `0.99999527041084986051`, `0.99985982829526882353`).

pass: true
