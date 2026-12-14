# Criterion skeptic findings (A014377(13), connected 7-regular graphs on 26 vertices)

## (a) New term at first order beyond the live b-file
- data/b014377_gate.txt: 14 lines, header "b-file synthesized from sequence entry", entries n=0..12, last line
  `12 141515621596238755266884806115631`. The .fetch_utc record says HTTP 200, utc 2026-11-27T01:58:56Z. The live copy
  (2026-11-26) has the same sha256. The entry text (A014377_gate.txt) lists 13 terms, n=0..12.
- So n=13 is the first order beyond the published data in the folder. The claimed 48422701495843457540080530417143369763 is not in it.
- Caveat: the "b-file" is synthesized from the entry's 13 data terms. This is the same information as the entry, so it does not weaken the clause.
- I did not look outside the folder (by instruction). I could not check for a newer OEIS term.

## (b) Two independent methods agreeing exactly
- methodA: histogram recurrence in C (cubic.c), driven by driver.py with CRT over word-size primes. Its C(26) in A_terms_d7.txt is
  48422701495843457540080530417143369763.
- methodD: per-cycle-type labeled counting (Dd*.py, svdp*.c), modulo 2^521-1. runDd.py does `import engine`, but only for the
  optional F_A column. The saved rows are all status `Donly` (--noA), with F_A = -1. grep finds no engine or cubic use in
  dsumcheck, crtfill or crtF. dsumcheck.py reads A only as the number to compare against, so the D value is not taken from A.
  The two methods use different algorithms and code.
- Modulus bound: Burnside weight is at most F(1^26), because fixed graphs are a subset of all labeled graphs. U*26! has log2 = 213.57, so
  F(1^26) < 2^215 < 2^521/2. Exact.
- CRT-filled types: 2^89-1, 2^107-1 and 2^127-1 multiply to about 2^323, which exceeds 2*2^215. Large enough.
- 26 types had ERR rows. dsumcheck counts only valid rows, keyed by partition. It reports types=2436 = p(26), so each ERR type has a later valid row.
- Rerun check 0 output: `N=26 types=2436 U_D=48422701495843457540123234150878434335 U_A=48422701495843457540123234150878434335 AGREE`.
- Rerun check 2 output: `C_D(N=26)=48422701495843457540080530417143369763 bfile_checked=12 MISMATCH 0`.
- Residual: the three modular lanes of crtfill share the D implementation. This is not a method-A/D dependence.
  A and D also agree on U(N) for every even N from 8 to 26, so the agreement is not a one-off.

## (c) Same code reproduces all published terms of A014377 and A165628
- Rerun check 1 (check/allterms.py) printed:
  - `all-graphs b-file b165628_gate.txt: checked=13 MISMATCH 0`
  - `connected b-file b014377_gate.txt: checked=12 (n=1..12) MISMATCH 0`
  - `beyond b-file: n=13 N=26 ... C_D=48422701495843457540080530417143369763`
- The script has no skip path. A missing N prints MISSING and counts as a mismatch. n=0..3 for A165628 come from the small-N files
  (dsum_small_d7.txt), and n=0 is checked there. For A014377 only n=0 is skipped, by explicit code. n=0 is the empty-graph convention, and
  n=1..12 are all checked, including the zero terms at n=1..3.
- The inverse Euler transform is done on the D sums, so the connected terms come from the same code that produces n=13.
- Check 3 (spot check of a single type) was not run, because it needs C binaries to be built.

## Verdict
All three clauses are met. The only limits are that I could not check for newer OEIS data, and the b-file is derived from the entry.

confirmed_scope: Two independent implementations (histogram recurrence A, per-cycle-type labeled counting D) agree exactly on U(26) = 48422701495843457540123234150878434335 and on C(26) = 48422701495843457540080530417143369763 for 7-regular graphs, which is A014377(13), the first term beyond the 13 published terms n=0..12 in the folder's snapshot. The D code reproduces A165628 n=0..12 and A014377 n=1..12 exactly.
context: subagent (fresh, Agent tool)
pass: true
