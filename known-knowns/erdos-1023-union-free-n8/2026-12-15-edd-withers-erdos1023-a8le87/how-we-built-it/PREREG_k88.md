# PREREG — night 15, erdos-1023-union-free-n8, k=88

Frozen 2026-12-15T03:18:20Z (stamp corrected with this disclosed note from the file's mtime; the original header read 2026-12-15T03:35Z), BEFORE any solver verdict on k=88.

## Criterion (from dossier live lead #2, flagged next night step)
Run the validated SAT encoding (same gen_cnf.py as the a(8)<=88 claim, PREREG.md of runs/2026-12-14-0317 section "Encoding") on n=8, k=88.

- CaDiCaL verdict UNSAT with drat-trim literal `s VERIFIED` on the exact CNF+proof pair => a(8) <= 87 (PROMISING, single-context, unpanelled; panel needed).
- CaDiCaL verdict SAT => extract model with attempts/../extract_model.py, verify with the independent frozenset checker (runs/2026-12-11-0317/claim/verify.py) => explicit 88-family, a(8) >= 88; that would make a(8)=88 exactly when combined with our a(8) <= 88 claim.
- Timeout / no verdict => UNKNOWN; never evidence. A SAT contradiction of Loo a(8)<=89 or our UNSAT k=89 => suspect this encoding first, ours second.

## Controls (run before the real solve)
1. Encoder reproduction: regenerate n=8 k=89 CNF, byte-compare sha256 against claim/sha256.txt of the shipped package. OBSERVED: 0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c, identical. PASS.
2. SAT-side checker self-test (frozenset verify.py --self-test) before any SAT model is trusted.

## Resource envelope
- Single solver process, nice -n 10, CaDiCaL internal cap -t 7200 s (k=89 took 2,869.6 s; k=88 UNSAT expected harder, cap generous).
- Proof file up to ~5 GB; 14 GB free checked at launch; load 4.67 (<5) checked at launch.
- drat-trim check may be detached and recorded as orphan if session closes first; only literal `s VERIFIED` counts.
