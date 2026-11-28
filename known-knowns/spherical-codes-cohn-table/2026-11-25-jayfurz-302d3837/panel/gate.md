# Honesty gate, row (3,33), partial win p3 (written 2026-11-25T12:37:42Z by the run's main session after reading the three panel files and the break verdict in full)

status: CONFIRMED_PARTIAL
confirmed_scope: For row (3,33) of the table at https://spherical-codes.org/ (cosine 0.806397613648, with no star, no label and no polynomial both in the saved files and in my own fetch at 12:16 to 12:17 UTC on 2026-11-25), the integer polynomial p of degree 97 in result/polynomial.txt (sha256 302d38379ec9c2222e3164996875a41ce0f5cfb42f99b5a42744531a4888d921), which is primitive and has no proper factor over Q, satisfies |p(c*)| / |p'(c*)| = 10^-7000.7 at the 7000-decimal number c* of result/cosine.txt, where c* is, to 10^-7000, the largest inner product of the 33 vectors of result/config.txt, which are unit to 10^-7014.9, have the Gram matrix of the posted code to 3.2064e-16, have exactly 66 contact pairs, no rattler and every other pair at least 0.0021 lower, give a contact system whose Jacobian has rank 97 at that numerical point, and give t - c* = 4.3721e-13 for the table value t, and p is returned unchanged by a lattice search that saw only the first 2800 decimals of c* (the folder's tool, variable y = 2c/(1+c), degree bound 104) and by my own lattice search that saw only the first 4200 decimals (variable c, degree bound 97), while control numbers give no agreement beyond the decimals fed; it is NOT shown that the cosine of an exact code is exactly a root of p (the agreement is numerical, to about 7000 decimals), the folder holds no proof that an exact code with these contact pairs exists, the search was LLL with python-flint on 2800 decimals and not mpmath findpoly/PSLQ at 60 digits, and nothing is shown about optimality of the code or about the literature beyond the table and one public repository.

## What the gate read
- Break attempt (one fresh context, one round): verdict SURVIVES, no flaw; its own refinement to 20000 decimals and
  three lattice searches of its own return the same polynomial (break/verdict_3_33_p3.md of the run folder).
- reproduce.md: pass: true. Own checker before reading the code; own refinement to 12100 decimals equal to all 7000
  saved decimals; the polynomial recovered by three searches of its own; steps A to D of REPRODUCE.md rerun with
  equal bytes apart from timing fields. No mismatch, no missing object.
- novelty.md: pass: true. Table read at 2026-11-25T12:09:36Z and 12:09:37Z (HTTP 200 each): the row lists no
  polynomial and no star. No public source with the polynomial; two public sources say none was known to them.
- criterion.md: pass: true, with the sentence above as its scope.

## Downgrades considered
- Stretched criterion. The parenthesis of p3 names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits".
  The skeptic decided, with reasons, to read it as the standard of evidence it describes (a search on some digits,
  a confirmation on digits the search did not see) and says that under the reading as worded the clause is not
  met. The scope sentence states the departure in so many words. The gate keeps the status and reports the
  reading to the human; the same reading was taken for row (3,36) on 2026-11-24.
- Hedging panelist: none; each file ends with a decided pass and lists what it did not check.
- Table: the panel's read is less than 6 hours old at the time of this gate; the table changed in other rows
  between 11:24 and 12:09 UTC, not in dimension 3.
- Credit: the NOVELTY skeptic found that the repository credited in CLAIM.md item 12 holds further files on this
  row (all negative: no polynomial). The claim folder is left as the panel saw it; the package's credits name those
  files, which the main session opened after the panel.
- Disclosure by the CRITERION skeptic: its start-up context carried an automatic index of the operator's workflow
  notes (nothing about this row; not opened, not used, by its own statement). Reported to the human.
- One object, one row; no sample presented as complete; no capped search used as an exclusion.
