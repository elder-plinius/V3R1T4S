# COMPLEMENT_PREREG.md — verbatim copy of the applicable preregistration

Packaging note (operator): everything below the begin marker is a byte-verbatim
copy of the workspace preregistration file COMPLEMENT_PREREG.md at packaging
time (sha256 9e88398df14f2b82c752b6edbfeadf62d3b7ca48dd8a38cf0bfc28e0f4d9aec1,
recorded file modification time 2026-11-27 20:39:20). It predates the
complement-table execution per its own opening line. Nothing was edited; the
original remains in the workspace. It applies to the complement-table check
packaged here; the sibling PREREG.md covers the earlier supervised SAT push
and is not part of this package.

---
**[begin verbatim copy]** COMPLEMENT_PREREG.md (sha256 9e88398df14f2b82c752b6edbfeadf62d3b7ca48dd8a38cf0bfc28e0f4d9aec1 at packaging time)

# Complement-table operator check

Before execution: write a standalone C++ enumerator from the definition. Fix hub to zero (translation preserves distinct labels and translates edge sums by 2t bijectively). Each blade is an increasing (n-1)-subset of nonzero residues mod q=n(n-1). Require all hub-edge and internal-edge sums distinct. Enumerate ALL such blades, without blade-swap or unit symmetry reductions. Store sum-mask and label-mask. A harmonious windmill exists iff two blade sum-masks complement each other and their nonhub label-masks are disjoint. This avoids the old program's recursive second-blade completion entirely. Not a fresh-context panel or formal certificate.

Calibrate: n=4 must find a witness independently checked by literal edge-pair evaluation; n=5 and n=6 must find none. A found n=8 witness overrides prior exclusion and stops it pending investigation. Completed n=8 NONE is additional evidence only, remains PROMISING. Cap 90 seconds each case internally, one process at nice 10. q<=63; exact uint64 operations. No huge proof files. Compare complete blade counts to prior counts, but do not assume they must match without verifying the old counting definition. Log compiler/run outputs. No paid services or repo edits.

**[end verbatim copy]**
