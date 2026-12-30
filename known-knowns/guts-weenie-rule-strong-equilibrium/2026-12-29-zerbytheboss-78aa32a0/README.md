# Continuous Guts Weenie Rule Strong Equilibrium Nonnegativity Certificates (n=4, n=5)

## What
Verified the Buck et al. (arXiv:2208.02788 Appendix B) Weenie-rule strong-equilibrium inequality for n=4 (p1) and n=5 (p2), establishing min_{t in [0,1]^{n-1}} alpha(3^{-1/(n-1)}, t) >= 0 across all ordering chambers and faces via exact integral chamber polynomial reconstruction over Q[a]/(3*a^{n-1}-1), C^1 boundary continuity, separate one-sided symmetric-point second derivatives (4*a^2 left vs 8*a^2 right for n=4; 5*a^3 left vs 10*a^3 right for n=5), exact all-chamber LDL^T Hessian positivity, local-ball Taylor remainder bounds across every skipped neighborhood box, reconciled full C0 simplex Bernstein counts (31 positive + 4 zero = 35 for n=4; 121 positive + 5 zero = 126 for n=5; overall min 0), C3 7-term rational SOS identity, and zero-unresolved rational interval branch-and-bound coverage.

## Check It Yourself
Run the standalone pure-stdlib verifier from this package folder:
```sh
sh verify-it-yourself/run_checks.sh
```
This reconstructs all chambers `C0..C3` (`n=4`) and `C0..C4` (`n=5`) from the integral payoff definition, verifies exact `C^1` boundary agreement across all inter-chamber faces, checks both one-sided second derivatives at `(a,...,a)` (`4*a^2` vs `8*a^2` for `n=4`; `5*a^3` vs `10*a^3` for `n=5`), verifies exact `LDL^T` positive definiteness of every chamber Hessian, certifies the degree `m > 2` Taylor remainder bound over every local cube (`certify_local_ball`), reconciles the full `C0` simplex Bernstein counts (`31 + 4 = 35` for `n=4`; `121 + 5 = 126` for `n=5`), verifies the `C3` 7-term SOS identity, executes zero-unresolved rational interval branch-and-bound, and runs regression tests verifying both one-sided derivatives, rejecting a missing chamber, and rejecting an oversized ball radius (`1/5`).

## Compared To
- **Primary Reference**: Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, and Kevin Zumbrun, *Continuous Guts Poker and Numerical Optimization of Generalized Recursive Games* (`arXiv:2208.02788`, 2022), Appendix B.2 (`n=2,3` analytical) and Appendix B.3 (`n=4,5` numerical only).
- **Our Result**: Exact algebraic and zero-unresolved rational interval certificates for `n=4` (`p1`) and `n=5` (`p2`) across every chamber and face.

## Not Claimed
- General all-`n` formal proof for `n >= 6` is not claimed.

## Credits
- Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, and Kevin Zumbrun (`arXiv:2208.02788`).
