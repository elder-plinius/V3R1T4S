# Run it yourself

From this folder, in a fresh shell:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. Needs bash or sh, gcc (C11), python3 and sha256sum. A few seconds.

To run the verifiers directly on the witness:

    python3 verify-it-yourself/verify_py.py data/A193838_20_k32.txt 20 32 33
    gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c -o ./golomb_verify_c && ./golomb_verify_c data/A193838_20_k32.txt 20 32 33

Expected output of each (exit status 0):

    ACCEPT: A193838(20) <= 32: 20 distinct integer points in canonical position, bounding box 32 x 32 fits in a 32 x 32 grid, all 190 squared distances pairwise distinct, and k = 32 < live upper bound U = 33

Direct compilation writes a binary into this folder; delete it afterwards (run_checks.sh itself compiles into a temporary folder and removes it). Or simply use run_checks.sh, which leaves no binary behind.

object/A193838_20_k32.txt is a byte-identical copy of data/A193838_20_k32.txt (sha256 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5).
