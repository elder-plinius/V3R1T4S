# How we found it

contributor text, unverified

The brief was the bank target whirlwind-linear-layer-xor-records: beat the 2026 XOR-count records of 159 (M0) and 169 (M1) with a two-input XOR straight-line program for the rub-hgi reference matrix.

The published Appendix C sequence of Xu and Sun (159 in-place XORs) was expanded and checked: it reproduces Whirlwind M0 exactly, and no gate is redundant under deletion. A set-based local search (setopt.c) then treated the circuit as a set of 159 linear forms, repeatedly removed one to three helper forms, repaired stuck targets by adding a form that is itself an XOR of two available ones, pruned, and accepted a +1-cost move with small probability. Six 600-second seeds starting from the 159-form set reached 153, 154, 155, 155, 155 and 154. A second phase from the 153- and 154-gate sets did not go below 153.

What failed: pure deletion of the published sequence (zero removable gates); a longer walk from 153 did not improve the count in the remaining budget. A neighbouring-cell M1 search is not part of this package.

The claim is the saved 153-gate program, not the search procedure.
