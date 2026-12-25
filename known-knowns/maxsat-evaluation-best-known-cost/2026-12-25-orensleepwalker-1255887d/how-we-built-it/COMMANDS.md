# Commands (provenance; the search is not deterministic)
WORKSPACE, HOME and SCRATCH (a temporary folder) replace local paths.
1. file_anneal.py: simulated annealing over the parent sets encoded by the file; the original file, held in a SAT solver (PySAT, Glucose 4), accepts or rejects every candidate; about 300 s. It reads a pickle of the file's variable groups and weights built from the WCNF (that extraction step is not included). Starts: our own earlier answers (Loandra 50124399153 on width 2, CP-SAT 49911103569 on width 3); no published assignment or network was used as a start.
2. how-we-built-it/evidence/check_bound.py (with bnlib.py and the cert_*.json certificates): the lower bound on the cost; width_test.py: the random-network width test. Their logs are next to them.
