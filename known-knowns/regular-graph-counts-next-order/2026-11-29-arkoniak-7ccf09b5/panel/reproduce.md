# REPRODUCE skeptic verdict: U_4(53), C_4(53)
context: subagent (fresh, Agent tool, Sonnet)
Own checker written from the definition (U(N) = sum_lambda F(lambda)/z_lambda, z = prod k^c_k c_k!; 1+sum U x^n = prod (1-x^n)^-C(n)), reading only results/Dd4_N{5..53}_lane{0,1}.txt.
- For every N=5..53: valid rows (status Donly/ok), one per type, equal exactly the set of all partitions of N (own enumerator); N=53 has 329931 = p(53) types, 329931 Donly rows in 2 files (164966+164965 lines), no conflicting duplicates. No assertion failed.
- Exact Fraction sum of F/z is an integer for every N=5..53 (U(0)=1, U(1..4)=0 taken from the definition).
- U(53) = 180472263629548585699711137793190087403761801481786681750: equals CLAIM.md, and equals methodA/A_terms_d4.txt for all N=5..53 (U match True).
- Own inverse Euler (via n U_n = sum b_k U_{n-k}, b_k = sum_{d|k} d C(d), divisibility asserted): C(53) = 180472259129079049139370289591000557879478875780231874092 = claim; method A's C column matches mine for N=5..53.
- Overlap with data: b033301.txt (n=0..28) 0 mismatches; b006820.txt (n=0..28) 1 "mismatch" which is only my script lacking C(0) (file says "0 1"), n=1..28 all match; cx_table_U4.txt and cx_table_C4.txt (N=29..50) 0 mismatches each.
- Package's own run_checks.sh (run from a copy of claim/ in scratch): ends "run_checks: PASS"; dsumcheck N=53 AGREE, cxcheck 4 lines checked=22 MISMATCH 0, allterms b033301 checked=29 and b006820 checked=28 MISMATCH 0, n=53 line with the claimed U_D and C_D.
- Method-D spot recomputation (compiled svdp.c in scratch, Ddsym2.F_D of type 2^17 1^19, 14 s): 3210112749687765456100063718278329471020462034666078215915940587513943, identical to its saved row in results/Dd4_N53_lane*.txt.
- Deterministic: checker run twice (a first run died on a parse of a header line in A_terms, fixed) gave the same values.
Limits: I did not re-derive F per type for all 329931 types (only one), and did not read the author's code beyond running it; the independence of method A is taken from the saved A file, which agrees exactly at every N=5..53.
pass: true
