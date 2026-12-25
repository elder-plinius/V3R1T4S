context: subagent

# Independent reproduction: [[27,9,10;16]]_2 EAQECC

## Definition quoted from `claim/criterion.md`

> Success means, for a cell with c >= 1, an explicit stabilizer matrix S over GF(2) in symplectic form, with n-k+c rows and 2n columns (the standard EA representation), such that an independent script verifies (1) GF(2)-rank of S is n-k+c, (2) the symplectic Gram matrix S Omega S^T has GF(2)-rank exactly 2c (so exactly c ebits are needed), and (3) the EA minimum distance d, defined as in the table (minimum symplectic weight of a vector in the symplectic dual of rowspace(S) that is not in rowspace(S) ∩ its symplectic dual), is computed EXACTLY by full enumeration; and d is STRICTLY GREATER (direction: max) than d_lower for (n,k,c) in http://www.codetables.de/EAQECC/qubit.php re-fetched live immediately before claiming, with d <= d_upper.

## Independent checker

I wrote `panel/reproduce_checker.py` from the definition above before inspecting any author checker; `claim/verify_qubit_ea.py` was not read.

Conventions used by my checker: GF(4) elements are 0, 1, 2 = w, 3 = w+1 with w^2 = w+1; each symbol a = a0 + a1*w maps to phi(a) = (a0, a1). For a length-27 vector, phi(x) concatenates the 27 a0 bits followed by the 27 a1 bits, giving 54 bits. The symplectic pairing of (u|v) and (u'|v') is u.v' + v.u' over GF(2), with Omega = [[0,I_27],[I_27,0]]. This phi reproduces the saved S rowspace exactly; the alternative interleaved layout does not.

## Re-derived proof steps

1. G is 10 x 27 over GF(4). Its GF(4) rank is 10, so C0 = rowspace(G) has GF(4) dimension 10 (kappa = 10) and C0^perp_H has GF(4) dimension 17.
2. Direct intersection C0 ∩ C0^perp_H has GF(4) dimension 1, independently confirmed by nullity 1 of the 10 x 10 Hermitian Gram matrix of G. Thus the Hermitian hull dimension is 1, as claimed.
3. A GF(4) basis of C0^perp_H is conjugated from the right nullspace of G and verified Hermitian-orthogonal to every row of G. Expanding its 17 basis vectors as phi(h), phi(w h) gives 34 GF(2) generators of phi(C0^perp_H). Their GF(2) rank is 34 and their row-reduced rowspace equals that of saved S. Saved S is 34 x 54 with GF(2) rank 34, and 34 = 27 - 9 + 16 = n - k + c.
4. Direct computation of S Omega S^T over GF(2) gives rank 32. The radical of the restricted symplectic form is the actual intersection rowspace(S) ∩ symplectic_dual(rowspace(S)); I computed that intersection by solving the two-subspace intersection equations and found dimension 2 (4 vectors including 0). Thus rank = 34 - 2 = 32 = 2c, so c = 16. Then k = n - rank(S) + c = 27 - 34 + 16 = 9, matching the object.
5. The symplectic dual of rowspace(S) is the nullspace of S Omega; it has dimension 20. Its rowspace equals phi(C0) (also rank 20), as required by C0^perp_H having Hermitian orthogonal complement C0.
6. All 2^20 = 1,048,576 vectors of the symplectic dual were enumerated exactly by reflected Gray code. The actual isotropic intersection has 4 vectors (0 plus 3 nonzero); all 4 were encountered and excluded. The remaining 1,048,572 vectors have minimum symplectic weight 10, attained by exactly 9 vectors.
7. Cross-check: Gray-code enumeration of all 4^10 - 1 = 1,048,575 nonzero codewords of C0 gives minimum Hamming weight 10, attained by exactly 9 codewords. The C0 and dual-nonisotropic weight histograms differ only at weight 16 by 3, exactly the three nonzero scalar multiples of the 1-dimensional GF(4) hull generator (each weight 16). Thus the nonzero hull vectors do not affect the minimum, and the non-hull minimum is exactly 10 with 9 vectors.
8. Live table record: the saved HTML has the exact recorded SHA-256 and byte count, and contains the target cell once for (n,k,c) = (27,9,16). Its raw markup is `[[27,9,9-18;16]]<sub>2</sub>`, rendering as `[[27,9,9-18;16]]2`, so d_lower = 9 and d_upper = 18. Hence 9 < 10 <= 18, satisfying strict improvement over d_lower and the upper bound. The record reports the expected URL, HTTP status 200, and UTC fetch time.

## Exact command

Run from the run root directory:

```text
python panel/reproduce_checker.py claim/object.json claim/table/eaqecc_qubit.html claim/table_record.md claim/README.md
```

## Exact output

```text
REPRODUCE CHECKER: independent check from criterion definition
object_metadata: target_id=codetables-eaqecc-qubit-gaps q=2 n=27 k=9 c=16 d=10 kappa=10 hull_dim=1
G_shape: 10x27
G_GF4_rank: 10
Hermitian_hull_dim_direct_intersection: 1
Hermitian_hull_dim_gram_nullity: 1
H_basis_dim_GF4: 17
phi_H_GF2_rank: 34
S_shape: 34x54
S_GF2_rank: 34
S_rowspace_matches_phi_C0perp_H: True
row_count_equals_n_minus_k_plus_c: True (34)
symplectic_gram_rank: 32
c_from_gram_rank: 16 (matches object c=16)
k_from_ranks: 9 (matches object k=9)
symplectic_dual_dim: 20
symplectic_dual_equals_phi_C0: True
isotropic_intersection_dim: 2
isotropic_intersection_vectors: 4
isotropic_vectors_in_span_S_and_dual: True
dual_enumeration: total=1048576 excluded_isotropic=4 nonisotropic=1048572 min_weight=10 min_count=9
dual_weight_histogram_0_to_27: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 144, 540, 1959, 5298, 14775, 32766, 63699, 105060, 150087, 179892, 181413, 147390, 95421, 48270, 17409, 4035, 405]
C0_enumeration: total_nonzero=1048575 min_weight=10 min_count=9
C0_weight_histogram_0_to_27: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 144, 540, 1959, 5298, 14775, 32769, 63699, 105060, 150087, 179892, 181413, 147390, 95421, 48270, 17409, 4035, 405]
hull_nonzero_GF4_weights: [16, 16, 16]
C0_minus_dual_histogram_matches_nonzero_hull: True
cross_check_dual_minus_hull_equals_C0_nonzero_min: True
table_sha256: c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a
table_sha256_matches_record: True
table_record_http_status: 200
table_record_fetch_time_utc: 2026-12-23T15:28:29Z
table_bytes: 1194336
table_cell: [[27,9,9-18;16]]2
table_cell_n_k_c: (27,9,16)
d_lower: 9
d_upper: 18
d_strictly_greater_than_d_lower: True
d_at_most_d_upper: True
ALL_CHECKS_PASSED: True
```

## Determinism check

Command:

```text
python -c "import subprocess,hashlib; cmd=['python','panel/reproduce_checker.py','claim/object.json','claim/table/eaqecc_qubit.html','claim/table_record.md','claim/README.md']; runs=[subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for _ in range(2)]; outs=[r.stdout for r in runs]; print('run1_returncode:', runs[0].returncode); print('run2_returncode:', runs[1].returncode); print('run1_sha256:', hashlib.sha256(outs[0]).hexdigest()); print('run2_sha256:', hashlib.sha256(outs[1]).hexdigest()); print('stdout_bytes_identical:', outs[0]==outs[1]); print('stderr_empty:', not runs[0].stderr and not runs[1].stderr)"
```

Output:

```text
run1_returncode: 0
run2_returncode: 0
run1_sha256: 29da86164992e72a2e1dcba8d13d7e62b95141b6ef58a6d3143e842f71de8b93
run2_sha256: 29da86164992e72a2e1dcba8d13d7e62b95141b6ef58a6d3143e842f71de8b93
stdout_bytes_identical: True
stderr_empty: True
```

## Mismatches

None. All criterion properties, claimed values, table record checks, full enumerations, and determinism checks reproduced.

pass: true
