# Commands (provenance; the searches are not deterministic)
File names show the run and the script. WORKSPACE and HOME replace local paths.
1. andy-run5__*: the YOUTUBE answer (38a78b87e5) from SPB-MaxSAT (github.com/JHL-HUST/SPB-MaxSAT) and the AMAZON answer (55c6173815) from OR-Tools CP-SAT on the plain file, run through run_bins.py and maxsat_worker.py.
2. maxsat-charlie__*: the first DBLP answer (52750) from NuWLS.
3. charlie-R9-finish__*: DBLP (c11072a5d2) from 52750 to 52331. mids_prep.py merges vertices with identical closed neighbourhoods, small components are solved exactly with CP-SAT, mids_ls.cpp is a local search for the large component, mids_ball_lns.py is an exact local-ball search with CP-SAT, and mids_reconstruct.py writes the answer back as a full assignment of the original file.
Every answer is checked on the original file.
