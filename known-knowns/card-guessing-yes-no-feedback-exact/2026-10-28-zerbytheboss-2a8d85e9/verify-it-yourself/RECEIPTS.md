# Verification Receipts

## Target
`card-guessing-yes-no-feedback-exact` ($m = 2$ copies, $n$ labels, yes/no feedback).

## Independent Verification Suite
- **Entrypoint**: `sh verify-it-yourself/run_checks.sh` (invokes `verify-it-yourself/check_values.py`, which compiles `verify-it-yourself/bellman_verify.c` into a temporary directory with zero external library dependencies and zero hardcoded exact answers).
- **Stored Chunked Certificates Verified Row by Row**:
  - `object/n11.tsv.gz.part00` .. `part07` (8 chunks): 356,369 / 356,369 reachable canonical $(L, s)$ states covered across $L = 1..22$; 1,694,421 transitions checked for count conservation, terminal values ($L = 1$), exact Bellman recurrence against stored $L - 1$ rows, optimal action attainment, and root `137912544707079557/45735706696680000`.
  - `object/n12.tsv.gz.part00` .. `part18` (19 chunks): 783,817 / 783,817 reachable canonical $(L, s)$ states covered across $L = 1..24$; 3,913,024 transitions checked for count conservation, terminal values ($L = 1$), exact Bellman recurrence against stored $L - 1$ rows, optimal action attainment, and root `228254911260131056513/75738330289702080000`.
  - Removing any of the 27 chunks or altering a single non-root entry in a stored chunk fails `run_checks.sh` with exit code 1 and final line `FAIL`, even when `object/values.txt` stays unchanged.

## Exact Bellman DP Table Coverage and Root Receipts ($n = 2..16$)

All tables for $n = 2..16$ are reproducibly generated from Luo's Appendix A recurrence and independently verified layer by layer (5,752,897 unique active canonical states, 13,656,143 reachable $(L, s)$ states for $n = 16$, 79,783,590 verified transitions):

1. **Calibration against Published Diaconis-Graham-Spiro Table 3 ($n = 2..10$)**:
   - $n = 2$ (15 states): $17 / 6 = 2.8333333333333335$ (published: $2.8333$, diff: $0.000033$)
   - $n = 3$ (79 states): $271 / 90 = 3.0111111111111111$ (published: $3.0111$, diff: $0.000011$)
   - $n = 4$ (322 states): $1279 / 420 = 3.0452380952380951$ (published: $3.0452$, diff: $0.000038$)
   - $n = 5$ (1,120 states): $57583 / 18900 = 3.0467195767195769$ (published: $3.0467$, diff: $0.000020$)
   - $n = 6$ (3,473 states): $1136743 / 374220 = 3.0376329431884987$ (published: $3.0376$, diff: $0.000033$)
   - $n = 7$ (9,879 states): $206528731 / 68108040 = 3.0323693208613842$ (published: $3.0323$, diff: $0.000069$)
   - $n = 8$ (26,194 states): $61829276953 / 20432412000 = 3.0260390673895965$ (published: $3.0260$, diff: $0.000039$)
   - $n = 9$ (65,544 states): $6298009733989 / 2084106024000 = 3.0219238663785948$ (published: $3.0219$, diff: $0.000024$)
   - $n = 10$ (156,114 states): $170757866939041 / 56568592080000 = 3.0185984953903948$ (published: $3.0186$, diff: $0.000002$)

2. **Claimed Exact Reduced Rationals ($n = 11..16$)**:
   - $n = 11$ (356,369 states): $137912544707079557 / 45735706696680000 = 3.0154239360882285$
   - $n = 12$ (783,817 states): $228254911260131056513 / 75738330289702080000 = 3.0137304372442206$
   - $n = 13$ (1,668,350 states): $3901622163101296907981 / 1295524070744904000000 = 3.0116168824697573$
   - $n = 14$ (3,448,751 states): $28008675189200821587458897 / 9304453876089900528000000 = 3.0102438640892242$
   - $n = 15$ (6,944,541 states): $811893265752470943966781067 / 269829162406607115312000000 = 3.0089159322557744$
   - $n = 16$ (13,656,143 states): $287519620950287971428538054033 / 95596617538340806567680000000 = 3.0076338300878991$

## Optional Table Export
Any Bellman certificate table for $n \in [2, 16]$ can be reproducibly written to disk in the same TSV format as the stored $n = 11, 12$ certificates:
```bash
python3 verify-it-yourself/check_values.py --dump-table 16 n16.tsv
```
