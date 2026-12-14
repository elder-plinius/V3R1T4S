# REPRODUCE skeptic verdict

context: subagent (fresh, Agent tool)

Definition used (quoted from REPRODUCE.md): U(N) = (1/N!) sum_g Fix(g) = sum_lambda F(lambda)/z_lambda, z = prod k^{c_k} c_k!; connected counts by inverse Euler transform 1 + sum U(n) x^n = prod (1-x^n)^(-C(n)).

Own checker (written before reading package code, scratch copy only), reading only results/Dd4_N{5..52}_lane*.txt:
- N=5..52: enumerated all p(N) partitions myself; the set of valid rows (status Donly/ok) equals the partition set exactly, with no missing, extra or conflicting duplicate rows (N=52: 281589 rows, all Donly).
- Exact Fraction sum of F/z is an integer for every N (asserted).
- U(52) = 5196603294723246515129910651274054651669374769111116758, equal to the claim and to methodA/A_terms_d4.txt line 52.
- My own inverse Euler transform (log-derivative recurrence, divisibility asserted): C(52) = 5196603151293430456260161479548121569691903395186738555, equal to the claim.
- Against data/b033301.txt: 29/29 equal. Against data/b006820.txt: all n=1..28 equal. Against data/cx_table_U4.txt and data/cx_table_C4.txt: 22/22 and 22/22 equal (N=29..50).

Package checks rerun:
- Check 0: `N=52 types=281589 U_D=5196603294723246515129910651274054651669374769111116758 U_A=...same... AGREE`
- Check 2: `U_D vs CX Table 4 ... MISMATCH 0`, `C from U_D ... CX Table 5 ... MISMATCH 0`, same for U_A.
- Check 3: `b033301.txt: checked=29 MISMATCH 0`; `b006820.txt: checked=28 (n=1..28) MISMATCH 0`; last line n=52 U_D and C_D equal the claim.
- Check 4 spot recomputations (compiled svdp.c, ran in methodD scratch copy): F_D(2^16 1^18) = 10422622897928329195570205540102481474954032334149688161566546236 and F_D(2^17 1^17) = 62582271756253883780609259087813550438051752699397777509813878148, both identical to the documented values and saved rows.
- Method A was not rerun (instructed); its saved U(52) equals method D's.

Limits: my checker verifies the Burnside aggregation and inverse Euler transform from the saved per-type F values, not the per-type F values themselves. Those are supported by the independent method A total agreeing at every N=5..52, by matching the published tables and b-files to N=50, and by the two recomputed types. No mismatch, missing object or non-determinism was found.

pass: true
