Frozen at 2026-12-02 12:26:04 UTC, read from clock tool output before evaluation.

Target: graph-design-spectra-possible-exceptions, n6/G189 at order 16.

Binding partial criterion p2, copied verbatim: A machine-checked non-existence proof for K_16 into n3, n6 or n10, or for K_21 into 7 icosahedra, with a DRAT/LRAT certificate from an audited encoding.

This attempt first builds and audits an exhaustive finite H-role projection. It does not claim the binding criterion merely by enumerating projections or by exhausting a search without a checked certificate.

null_test: not needed because the intended evidence is an exact finite enumeration and a deterministic coverage/certificate check, not a statistical or beats-chance claim.

Coverage plan (SKETCH, before evaluation)

Write each n6 block as an unordered high pair {p,q}, third A host r, and unordered B triple S. Edges are pq and {p,q,r} cross S. Host degree equation 4h+3l=15 gives host types (h,l)=(3,1) or (0,5). Total high occurrences gives eight hosts H of the first type and eight L of the second. The twelve high-pair edges form a simple cubic graph F on H; pair edges are distinct because the host-edge cover is exact.

For every F edge e={p,q}, its H projection has R empty or one host in H\{p,q}, and a set B_H in H\({p,q} union R), of size at most three. The covered residual H edges are ({p,q} union R) cross B_H. Require those edges to avoid F and one another. Require every H host to occur in exactly one low slot (R or B_H), every H non-F edge to be covered exactly once, and exactly one projection per F edge. Every design has precisely this projection. Conversely every accepted projection is only an H skeleton, with L completion still required; no converse to a full design is claimed.

If t counts nonempty R and y_e=|B_H|, low occurrence count is sum y_e=8-t. Residual H edges total sixteen, giving sum (2+|R_e|)y_e=16, hence sum |R_e|y_e=2t. The left side is at most sum y_e=8-t, so t is at most two. This bound is an optional independently checked consequence, never a replacement for exact coverage.

First three decisive tests

1. Enumerate every cubic F with vertex 0 adjacent to 1,2,3, then canonicalize by every root and every order of its neighbors/nonneighbors. Save all distinct representatives and labeled-coverage counts. This normalization loses no cubic F because any root neighborhood can be relabeled to {1,2,3}. The canonicalization explicitly visits every relabeling with this root-neighborhood form.
2. Enumerate all local projections from the definition; independently reconstruct each projection's edges and low slots. Solve the exact-cover columns (twelve F-edge groups, eight H low slots, sixteen residual H edges), without restricting R to empty. Record skeletons by t and check the edge-count identity above.
3. Build the L-completion representation for each accepted skeleton: each block needs third A in L iff R empty and exactly 3-|B_H| B hosts in L. Cover H-L and L-L edges exactly using L role counts five per host. Preserve the complete semantic tree for certificate translation; do not advertise a bank win until audited CNF and checked DRAT/LRAT exist.

Checkpoint design

Every job uses scripts/limit_job.py with at most 600 seconds and 512 MiB. One parent-granted compute slot only. Internal wall budget at most 540 seconds; full checkpoints at most sixty seconds. Save atomic JSON containing format/version, immutable input and script SHA256, phase, cubic graph generator stack and output graphs or fixed representative list, active F index, all exact-cover DFS frames (chosen column, ordered candidate ids, next position), selected row ids, used-column bit mask, complete counters, current output-file byte offsets and rolling hashes, and complete pending tree/proof-frontier state. A receipt is not a search checkpoint. Resume validates hashes and truncates output only to the checkpoint's recorded safe offsets. Completed enumeration has an empty frontier plus explicit complete=true; never restart an empty completed frontier.

Certificate route

The H and L row variables can feed a semantic finite-state tree whose leaves record a literal contradiction. An audited row-to-CNF encoding must show all original designs induce a satisfying assignment. Each closed branch can produce an LRAT derivation of its blocking clause, and parent clauses follow by resolution across exhaustive candidate choices. F isomorphism and H/L normalization must either be encoded/certified or treated in a separately audited finite coverage theorem. This note is a proposed route only.

No substantive computation had been run in this fresh context when this plan was written. Frozen prior normalized search frontiers are not restarted; no prior n10 artifacts are modified.
