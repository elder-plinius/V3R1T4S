# Run it yourself

From this folder, in a fresh shell:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. Needs bash or sh, gcc (C11, __int128), python3 and sha256sum. A few seconds.

To run the verifiers directly on the witness:

    python3 verify-it-yourself/verify_ryser.py object/A350859_7_matrix.txt
    gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_glynn.c -o verify_glynn_A350859 && ./verify_glynn_A350859 object/A350859_7_matrix.txt

Expected output of the Python verifier (exit status 0):

    ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Ryser permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)

Expected output of the C verifier (exit status 0):

    ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Glynn permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)

Both verifiers also accept the original search output format, in which a single leading line holds the permanent; they ignore that line and recompute the permanent themselves.

Direct compilation writes a binary into this folder; delete it afterwards (run_checks.sh itself compiles into a temporary folder and removes it). Or simply use run_checks.sh, which leaves no binary behind.
