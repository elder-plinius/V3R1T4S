# How we found it

contributor text, unverified

The brief was the bank target whirlwind-linear-layer-xor-records, M1 cell: beat the 2026 XOR-count record of 169 with a two-input XOR straight-line program for the rub-hgi reference matrix. This package is that cell only; a neighbouring M0 result is not included.

The published 169-gate in-place sequence (Xu and Sun, circulant_synth results/size/Whirlwind_M1.txt; the paper states the count in Table 4 but does not print this sequence) was expanded and checked: it reproduces Whirlwind M1 exactly. A set-based local search (setopt.c) treated the circuit as a set of 169 linear forms, repeatedly removed one to three helper forms, repaired stuck targets by adding a form that is itself an XOR of two available ones, pruned, and accepted a +1-cost move with small probability. Two 600-second seeds starting from the 169-form set reached 160 and 158. A second phase from the 158-gate set did not go below 158.

What failed: randomized Paar greedy alone (five seeds, 246-254 gates); the same local search started from those Paar circuits (stalled around 235, far above the bar). A longer walk from 158 did not improve the count in the remaining budget.

The claim is the saved 158-gate program, not the search procedure.
