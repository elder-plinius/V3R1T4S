# Commands (provenance; the search uses random seeds)
WORKSPACE, HOME and SCRATCH replace local paths.
0. SPB-MaxSAT INSTANCE -seed 9332, 1500 s      our earlier answer, cost 731619153339515
1. dna_extract_older.py decodes the file into its noisy mutation matrix, and that answer into a starting tree
2. dna_phylo_v4.cpp (g++ -O3) searches over mutation trees: six runs of 540 s (0 to 3 continued from that tree, 4 and 5 from fresh trees), then six runs from the best of them; logs in evidence/starts/
3. dna_bank_older.py writes the tree back as a full assignment of the file
4. python3 evidence/px_table.py MSE_RESULTS_DIR evidence/px META_DB INSTANCE      the table of public runs; MSE_RESULTS_DIR is results/ and META_DB is meta.db of github.com/maxsat-evaluations/data
