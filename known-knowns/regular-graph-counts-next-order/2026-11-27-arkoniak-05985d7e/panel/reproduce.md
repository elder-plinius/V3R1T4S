# REPRODUCE skeptic report

context: subagent (fresh, Agent tool)

Definition used (REPRODUCE.md): U_7(N) = sum over partitions lambda of N of F(lambda)/z_lambda, z = prod k^{c_k} c_k!;
inverse Euler: 1 + sum U(2n) x^n = prod (1-x^n)^(-C(2n)).

1. Own checker (written before reading author code; scratch script, not part of claim/). Reads results/Dd7_N*_lane*.txt, last
   valid (non ERR/TIMEOUT, F != -1) row per type, asserts the set of types equals exactly all partitions of N (my own
   generator) for every even N=0..26, asserts each sum is an integer, then inverse Euler (own recurrence).
   Output: all-graph U(2n) for n=0..12 vs data/b165628_gate.txt and connected C(2n) n=1..12 vs data/b014377_gate.txt:
   "allb n 12 conb 12 mismatches 0". U(26)=48422701495843457540123234150878434335,
   C(26)=48422701495843457540080530417143369763, equals claimed value: True. C(8..16) = 1, 5, 1547, 21609301 ... as expected.
2. Author checks 0-2 rerun: dsumcheck "N=26 types=2436 ... AGREE"; allterms "checked=13 MISMATCH 0", "checked=12 (n=1..12) MISMATCH 0",
   beyond b-file C_D=48422701495843457540080530417143369763; dbfcheck "bfile_checked=12 MISMATCH 0".
   Caveat: dsumcheck compares against the stored methodA/A_terms_d7.txt, hence step 3.
3. Method A independent rerun: built methodA/cubic.c, ran driver.py --deg 7 --nmax 26 --nprimes 8 --pivot max --dumpU in a
   scratch dir. The first attempt with the suggested 1500 s timeout (niced, and sharing CPU with other jobs) produced no output
   and was killed by the timeout; the second attempt without the nice and with a 5400 s limit finished in about 51 min. Output (tail):
   `26 48422701495843457540123234150878434335 48422701495843457540080530417143369763`
   (also N=16..24 lines; connected 20: ...132578 etc.; "FAIL" is only "no --checkbfile"). U_A(26) = U_D(26) and C_A(26) = claimed value.
4. Method D recompute in a scratch copy (built the four C binaries per REPRODUCE.md): Ddsym2.F_D for N=26 types
   (3^6 2^4)=3363347745602100, (5^2 4^4)=91852226, (4^5 3^2)=123488436220, (6^3 4 2^2)=1357536068, (13^2)=117598,
   (2^7 1^12)=2784954674811412431777920618715074364, (2^13)=6996636231854890985306606625873560. All equal the stored rows
   (including the fixed-point type, which exercises the C parts). I did not recompute a CRT-filled (ERR/TIMEOUT) type.
5. Brute force N=10 (7-regular = complement of 2-regular): enumerated all 286884 labeled 2-regular graphs (matches A001205(10)),
   counted fixed ones for 7 cycle types (10; 5^2; 2^5; 3^3 1; 4^2 2; 3 2^2 1^3; 1^10): "bad 0" vs stored rows. (My first
   brute-force version had a duplicate-enumeration bug, giving 3198976 graphs; fixed by deduplicating, and the unit check
   F(1^10)=286884 then agreed.) Only 7 of 42 types were brute-forced; N=8 trivially K_8 (C(8)=1 above).

Result: the claimed value C_7(26) = 48422701495843457540080530417143369763 was reproduced by my own Burnside/inverse-Euler
checker from the saved rows (every type present, all published terms matched) and independently by the freshly rerun method A.
Limits: the saved N=26 rows from method D for the long, heavy types (ERR/CRT-filled ones) were not recomputed; the match
between method D's total and the rerun method A total is exact over all 2436 types, which covers them in aggregate.

pass: true
