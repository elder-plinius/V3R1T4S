# Reproduce Skeptic Report — `guts-weenie-rule-strong-equilibrium`

context: independent reproduction verifier (fresh 2026-12-29 audit)
target_id: guts-weenie-rule-strong-equilibrium

## Independent Python Verification (`Q[a]/(3*a^{n-1}-1)` + Exact `Fraction` Intervals)

An independent pure-stdlib Python script reconstructed every chamber polynomial `C0..C_{n-1}` directly from the piecewise 1D integral definition of `alpha(a, t)` over `Q[a]/(3*a^{n-1}-1)` using exact `Fraction` interval enclosures `a4 in [693361/10^6, 693362/10^6]` and `a5 in [759835/10^6, 759836/10^6]`:

1. **One-sided second derivatives at `(a, ..., a)` along `t2 = a + h`**:
   - `n=4`: `f(a) = 0`, `f'(a) = 0`; left (`h < 0`, `C1`): `d^2/dt_2^2 = 4*a^2`; right (`h > 0`, `C0`): `d^2/dt_2^2 = 8*a^2`.
   - `n=5`: `f(a) = 0`, `f'(a) = 0`; left (`h < 0`, `C1`): `d^2/dt_2^2 = 5*a^3`; right (`h > 0`, `C0`): `d^2/dt_2^2 = 10*a^3`.

2. **Local-ball Taylor remainder bounds around `t = a + h` (all 9 local cubes)**:
   After verifying vanishing degree `<= 1` terms, exact degree-2 coefficients across every chamber, and splitting off the nonnegative rank-one form `(3/2)*a^{n-2}*(sum h_i)^2` with weighted AM-GM allocation `|h^e| <= r^{m-2} sum_i (e_i/m) h_i^2`:
   - `n=4` at `r = 1/50`:
     - `C0`: min margin `1.113248`
     - `C1`: min margin `0.207885`
     - `C2`: min margin `0.198573`
     - `C3`: min margin `0.189128`
     - Overall min margin: `0.189128 > 0`
     - Oversized radius `r = 1/5` fails (`C1: -0.096528`, `C2: -0.195642`, `C3: -0.308091`).
   - `n=5` at `r = [1/45, 1/70, 1/75, 1/75, 1/75]`:
     - `C0` (`r=1/45`): min margin `1.365508`
     - `C1` (`r=1/70`): min margin `0.393016`
     - `C2` (`r=1/75`): min margin `0.389609`
     - `C3` (`r=1/75`): min margin `0.383081`
     - `C4` (`r=1/75`): min margin `0.376496`
     - Overall min margin: `0.376496 > 0`
     - Oversized radius `r = 1/5` fails across all 5 chambers (`-0.232442` to `-0.629842`).

3. **Full `C0` simplex Bernstein counts**:
   - `n=4`: `31` positive + `4` zero = `35` total (`0` negative), overall min `0.0` (min positive lower bound `0.030135`).
   - `n=5`: `121` positive + `5` zero = `126` total (`0` negative), overall min `0.0` (min positive lower bound `0.012651`).

## Package Verification Script

Executed `sh verify-it-yourself/run_checks.sh`: exited with code `0`, printed `PASS` (`n=4` B&B `boxes=2151, pos=950, taylor=23, unresolved=0`; `n=5` B&B `boxes=12748, pos=5337, taylor=69, unresolved=0`; regression tests passed).

pass: true
