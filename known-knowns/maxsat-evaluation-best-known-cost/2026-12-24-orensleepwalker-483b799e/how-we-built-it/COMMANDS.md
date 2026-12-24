# Commands (provenance; the searches are not deterministic)
WORKSPACE and HOME replace local paths. The scripts read data files (pixel bits, soft-level map) extracted from the WCNF files; those data files are not included.
1. exhaust.py (with bnnmodel.py): exhaustive enumeration of pixel-change sets per level in a numpy model of the network; output exhaust_row1.txt, exhaust_row2.txt.
2. ls.py: tabu search over the binarized network, 120 s per level, seeds 11-13; output ls_row2.txt. reviewer_row*_seed*.txt: the version 2 reviewer's own runs.
3. mkpartial.py, then prop.cpp: turn a model answer into a partial assignment and complete it to all variables by unit propagation over the hard clauses; the result is checked on the original WCNF file with verify-it-yourself/verify.py.
