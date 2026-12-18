# Commands (provenance; the searches are not deterministic)
File names show the run and the script. WORKSPACE and HOME replace local paths.
1. `python3 *dna_extract*.py`: reads an instance back into its noisy mutation matrix (cells by mutations, two costs per entry) and the variable map.
2. `g++ -O3 -march=native -std=c++17 -o dna_phylo_v3 <file>.cpp`, then `./dna_phylo_v3 <matrix.txt> <out.txt> <seconds> <seed> <scratch>`: local search over mutation
   trees. dna_phylo_v4 takes `<matrix.txt> <out.txt> <seconds> <seed> <mode> [start tree]`. run_dna_bin.py and run_older_dna.py hold the settings used.
3. `python3 *dna_bank*.py <row> <out.txt>`: writes the tree back as a full assignment of the instance and checks it.
4. `python3 andy-claims5__polish_own.py`: the final clean-up of our own answers (needs numpy); it lowered five rows.
