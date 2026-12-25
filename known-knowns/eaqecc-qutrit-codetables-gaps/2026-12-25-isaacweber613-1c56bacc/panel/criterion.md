context: subagent

# Criterion verification: eaqecc-qutrit-codetables-gaps

confirmed_scope: The claimed single cell `[[32,15,10;9]]_3` meets the full stated success criterion: an explicit 26 x 64 GF(3) EAQECC generator matrix S gives s=26 independent generators, c=9 >= 1, k=15, exact Grassl EA distance d=10, strictly above the live table's d_lower=9 and within d_upper=14.

## Criterion checks

- Live-table cell: The saved live snapshot `table/qutrit.php` matches the recorded sha256 (37bbf731030c113e2e2e75fe7b5ed0b1d11829cfc4a5f1ad948a38b1ac7c936c), is titled as the entanglement-assisted qutrit code table, and contains the single entry `[[32,15,9-14;9]]_3` (title: increasing dimension of `[[32,6,9;0]]`). The fetch record is HTTP 200 at 2026-12-23T15:42:11Z; claim artifacts are stamped 15:47:47Z. Thus d_lower=9, d_upper=14 for (n,k,c)=(32,15,9).
- Explicit matrix: `object/eaqecc_32_15_10_9.json` has S with 26 rows, 64 = 2n GF(3) columns, entries only in {0,1,2}. Independent GF(3) row reduction gives rank(S)=26 = s.
- Parameters: Direct computation of the 26 x 26 symplectic Gram matrix S J S^T gives rank 18, hence c=18/2=9, and k=n-s+c=32-26+9=15. This matches the table cell, and c != 0.
- Distance: Independent checks confirm G9 has rank 19 and D9 has rank 13 and is Hermitian-orthogonal to G9, so D9=C^perp_H. S equals the GF(3) image phi(D9) (both rank 26, combined rank 26). phi(G9) has rank 38 and is symplectically orthogonal to S, so span(S)^perp=phi(C) exactly. Therefore the criterion's minimand is phi(C \ C^perp_H), whose symplectic weight equals the GF(9) Hamming weight. The hull dimension is 4, consistent with the object.
- Exact d=10: The supplied hdep.exe was cross-validated against brute-force minimum distance on 613 random small GF(9) codes, all matching. I also reimplemented the dual-side exhaustive column-subset search independently in Rust from G9; it derives H, verifies G H^T=0, and reports no dependent set of size <=9 (d(C)>=10) with nodes=43081972, matching hdep. Explicit check gives w = G0+G3+G9+G15 = `classical_witness_weight10`, with Hamming weight 10 and phi(w) symplectic-orthogonal to S but outside rowspace(S), so phi(w) lies in span(S)^perp outside S and has symplectic weight 10. Hence the exact minimum is d=10.
- Strict improvement: 10 > 9 = d_lower and 10 <= 14 = d_upper.

No statistical null model applies; the result is an exact algebraic and exhaustive combinatorial verification.
pass: true
