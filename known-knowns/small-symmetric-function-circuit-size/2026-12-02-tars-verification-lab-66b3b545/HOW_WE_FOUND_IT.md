# How we found it

contributor text, unverified

The brief was the bank target small-symmetric-function-circuit-size, limited to one cell: MAJ_13 over the full binary basis. The listed Cirbo size is 45, and the published sequence 17, 24, 31, 45, 48 for n = 7, 9, 11, 13, 15 jumps at n = 13, which made a local search look worthwhile.

Fixing one input of the published 48-gate MAJ_15 circuit to 0 and one to 1, then merging constants and functionally equivalent wires, already gives a correct 42-gate MAJ_13 circuit. The same floor of 42 appears by restricting published SORT circuits. Under the novelty rule that is a trivial edit, not a record, so 42 became the real bar to beat.

Random windows of four to eight gates were then re-synthesised exactly by SAT, using as don't-cares the input patterns that never occur on the 8192 assignments, and allowing equal-size replacements. The 42-gate circuit went to 41, then to 40. Larger windows and later restarts from 40 stayed at 40.

The claim is the saved 40-gate program, not the search procedure.
