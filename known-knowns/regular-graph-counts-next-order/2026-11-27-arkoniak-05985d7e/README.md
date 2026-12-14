# Connected 7-regular graphs on 26 vertices: A014377(13), the first term beyond the OEIS b-file (n <= 12)

## What
Two independent implementations (histogram recurrence A, per-cycle-type labeled counting D) agree exactly on U(26) = 48422701495843457540123234150878434335 and on C(26) = 48422701495843457540080530417143369763 for 7-regular graphs, which is A014377(13), the first term beyond the 13 published terms n=0..12 in the folder's snapshot. The D code reproduces A165628 n=0..12 and A014377 n=1..12 exactly.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` from this folder (Python 3 standard library and gcc). Expected last line: `PASS`. Check (4) recomputes method A to N=20 (a few minutes on one core); check (5) compares U(26) with method A's stored U_A(26); recomputing method A to N=26 (`--nmax 26`) takes longer.

## Compared to
OEIS A014377 (https://oeis.org/A014377), b-file https://oeis.org/A014377/b014377.txt fetched 2026-11-27T01:58:56Z, HTTP 200: it ends at n=12 (24 vertices). No published value for 26 vertices was found (panel/novelty.md). Details: the-record-we-beat/RECORD.md.

## Not claimed
- Only n=13 (26 vertices), one cell. The 28-vertex value computed by the same code (A014377(14)) is not claimed here.
- Per-type agreement F_D(lambda) == F_A(lambda) was not computed at N=26; the two methods agree on the total U_7(26), from which C_7(26) follows by the inverse Euler transform with U_7(0..24).
- 14 of the 2436 cycle types of N=26 first hit a memory or time cap (26 capped rows in the lane files); 12 were recomputed by the same code at a higher memory cap, and the last 2 (3 2 1^21, 3 2 2 1^19) by the same method-D formulas modulo three Mersenne primes with CRT (how-we-built-it/methodD/crtF.py, crtfill.py). The per-type values used are in object/F_N26.txt.

## Credits
- The OEIS Foundation and the contributors credited on OEIS A014377 (https://oeis.org/A014377) and A165628 (https://oeis.org/A165628), including Andrew Howroyd for the b-file terms and his PARI programs that count regular graphs over cycle types (and the degree-sequence DP of OEIS A295193, used by method D's side-0 table).
- M. Meringer, Tables of Regular Graphs (http://www.mathe2.uni-bayreuth.de/markus/reggraphs.html), and GENREG.
