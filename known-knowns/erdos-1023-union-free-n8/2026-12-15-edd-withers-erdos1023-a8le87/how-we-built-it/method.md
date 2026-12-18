# Method & Encoding

- **Encoding:** identical generator to the 2026-12-14 `a(8) <= 88` claim — full frozen description in `PREREG.md` in this folder (privacy auxiliaries `p[S][e]` per (subset, element) pair with `p[S][e] -> not x_T` for nonempty proper subsets `T` of `S` containing `e`, plus `x_S -> OR p[S][e]`, plus Sinz (2005) sequential counter enforcing at least `k` chosen among all 255 nonempty subset variables of `{1..8}`). Full CNF: 30,003 vars, 74,096 clauses.
- **Reproduction control:** before the solve, the regenerated n=8 k=89 CNF was verified byte-identical to the shipped 2026-12-14 artifact (sha256 `0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c`). PASS.
- **Solve:** CaDiCaL 3.0.1, `s UNSATISFIABLE`, exit 20, 1,724.52 s, 225.88 MB peak RSS (no timeout; 7,200 s cap).
- **Proof check:** drat-trim (Wetzler, Heule & Hunt; kit-pinned) on the exact CNF+proof pair: literal `s VERIFIED`, 1,751.166 s, 0 RAT lemmas in core, exit 0. DRAT/drat-trim (not LRAT) is the certificate form, disclosed in README; an LRAT re-issue is planned.
