# Commands (provenance; the searches are not deterministic)
File names show the run and the script. WORKSPACE and HOME replace local paths.
1. maxsat-charlie__*.py and andy-run5__*.py: OR-Tools CP-SAT on the plain WCNF file, with the time limits and seeds in each script (three rows here: 288e384925 and 2a041153d2 by Charlie, 7ee244cc73 by Andy).
2. charlie-R2-R3-followup__xai_extract.py reads a file back into its data set and rule-set model; xai_lns.py and charlie-xai-dna__xai_widen.py solve one rule-set problem per class with
   CP-SAT and large-neighbourhood search (a123bf38e6, a5ca62b61a, baa25bdccc, e48e53446c).
3. charlie-overnight__r9_xai.py (with overnight_bank.py): per-class large-neighbourhood search and CP-SAT started from our own earlier answer (2228134d6a: 520 to 498).
4. 8fb8f6b553 (heart-h): our a123bf38e6 (hungarian) answer mapped through the renumbering of features and examples between the two files, then checked on the heart-h file.
