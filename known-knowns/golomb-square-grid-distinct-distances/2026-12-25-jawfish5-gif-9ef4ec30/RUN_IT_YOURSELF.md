# Run it yourself

From this folder, in a fresh shell:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. Needs bash or sh, gcc (C11), python3 and sha256sum. A few seconds.

To run the verifiers directly on the witness:

    python3 verify-it-yourself/verify_py.py data/A193838_21_k35.txt 21 35 36
    gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c -o ./golomb_verify_c && ./golomb_verify_c data/A193838_21_k35.txt 21 35 36

Expected output of each (exit status 0):

    ACCEPT: A193838(21) <= 35: 21 distinct integer points in canonical position, bounding box 35 x 35 fits in a 35 x 35 grid, all 210 squared distances pairwise distinct, and k = 35 < live upper bound U = 36

Direct compilation writes a binary into this folder; delete it afterwards (run_checks.sh itself compiles into a temporary folder and removes it). Or simply use run_checks.sh, which leaves no binary behind.

object/A193838_21_k35.txt is a byte-identical copy of data/A193838_21_k35.txt (sha256 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4).
