# Provenance (not evidence)
Version 3 answers (2026-12-24). 7228cf74c3 cost 3: found first by the NOVELTY reviewer of version 2 with his own tabu search over the binarized network (reviewer_row1_seed1.txt);
found independently by exhaust.py (exhaustive enumeration of pixel-change sets per level in the numpy model bnnmodel.py; exhaust_row1.txt), whose first cost-3 hit is the object.
e8d9dce1cd cost 14: ls.py (the reviewer's tabu search, copied and run by the claim author with seeds 11-13, 120 s per level 14..5; ls_row2.txt; the reviewer had found 15,
reviewer_row2_seed2.txt); exhaust_row2.txt shows no cost of 4 or less exists in the model. Each model answer was turned into a partial assignment (mkpartial.py: pixel, class and
soft variables) and completed to all variables by repeated unit propagation over the hard clauses (prop.cpp), then checked against the original WCNF file (cost 3 and 14, no hard
clause broken). The scripts read files (pixel bits, soft-level map) extracted from the WCNF files by the reviewer; those data files are not included. No published assignment was used.

Version 2 answers (5 and 42, replaced here):
Both answers were found by Charlie (Antigravity) on 2026-12-20 (run 21:00-22:15 UTC). His C++ tool (bnn_collapse) read each WCNF file back into the binarized network it encodes:
about 580 linear threshold neurons plus about 1,100 clauses kept verbatim, with no clause dropped (his report). OR-Tools CP-SAT (6 threads) searched that model: 7228cf74c3 cost 5 after
900 s, e8d9dce1cd cost 42 after 1,200 s, both stopped by the time limit with a lower bound of 2. Each answer was expanded back to a full assignment of all 1.8 million variables
(bnn_collapse reconstruct) and checked against the original file. No published assignment was used as a start; published costs were used only as numbers to beat. The search was
exploratory and not preregistered. Tools: scans/2026-12-20-charlie-bnn-uxl4/tools in the contributor's workspace (not part of this claim).
