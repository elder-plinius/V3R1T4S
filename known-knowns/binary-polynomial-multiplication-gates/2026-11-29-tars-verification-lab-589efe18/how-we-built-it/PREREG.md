<!-- Copy of the run's PREREG.md (original sha256 0d23c1788b149fdb30b7bca44e26591a71be4bd36aa81ad7604dde174ca6eb8b, unchanged in the run folder). Only change in this copy: the usage tokens 'angle-bracket file, angle-bracket n' on the Statistic line are written FILE N, because the package checker reads them as unfilled placeholders. -->
# PREREG — binary-polynomial-multiplication-gates (frozen 2026-11-29T10:40:39Z, before any attack output was scored)

Criterion (verbatim from the bank, see target.md): an explicit straight-line program over GF(2) for some 2 <= n <= 100,
inputs f0..f(n-1), g0..g(n-1), each line a two-input AND or XOR of earlier values (no constants, no other gate types),
outputs h0..h(2n-2), confirmed by a symbolic checker to compute every h_k = sum_{i+j=k} f_i g_j exactly, with gate
count STRICTLY LESS than the minimum for that n over all listed sources.

Statistic: gate count printed by tools/check_polymult.py FILE N (AND + XOR lines; aliases free), which must print OK
and exit 0. Calibrated: 99/99 FP circuits and 7/7 NIST circuits recount to their published numbers.
Threshold: count <= bar(n) - 1, bar(n) = last column of data/bars.json (min of Bernstein m.html, NIST list, FP Table 5 /
BinPolMult recount), plus DPVR 2020 which is PENDING TABLE CHECK (any win stays PROMISING / pending until a human or
panel member reads DPVR's table for that n).
Composition note: the bank bar "includes the best valid composition of published circuits for the same n"; a candidate
derived from an FP circuit is stated as such (component = FP s_n file, rule = XOR-layer re-synthesis).
One object per claim: if several n improve, the claim package holds one n (the cleanest / largest margin); others are
listed as leads.
null_test: not needed because the claim is an explicit object checked by a deterministic exact checker against a table value.
Baseline (step 3c): not an empirical benchmark; the FP/NIST circuits are recounted in baseline/fp_recount.txt.
Lenses: L1 xor-layer-resynthesis (angles 1, 2, 6), L2 recompose/peephole (angles 4, 5) if time allows.
