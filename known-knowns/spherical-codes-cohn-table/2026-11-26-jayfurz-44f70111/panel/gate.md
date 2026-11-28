# Honesty gate, row (3,98), partial win p3 (written 2026-11-26T14:25:35Z by the run's main session after reading the three panel files and the three break verdicts)

status: CONFIRMED_PARTIAL
confirmed_scope: For row (3,98) of the table at spherical-codes.org (cosine 0.931239991046, no star and no polynomial in the files saved on 2026-11-26 and in my own fetch of /plain on the same day), the 98 points of result/config.txt (the posted code refined to 6500 decimals) have their largest inner product on exactly the 204 pairs of result/contacts.txt, equal to the number c* of result/cosine.txt to 10^-6500.6 and 4.3089e-13 below the table value, the Jacobian of the contact system of the 96 points in those pairs has rank 286 of 286 at that numerical point (the other 2 points are rattlers and are outside this statement), and the integer polynomial of degree 86 in result/polynomial.txt (sha256 44f70111dfdd297e80b527aceabbf3a7760af1971394460663604188cf7d21d3), primitive and with no proper factor over Q, has a root within 10^-6500.6 of c* and comes back from a lattice search of my own that saw only the first 2600 decimals of c*; NOT shown: that an exact code with these contact pairs exists, that this polynomial is the minimal polynomial of its cosine (the agreement is numerical), anything about optimality, and that the criterion's parenthesis is met to the letter (the search was LLL on thousands of decimals, not mpmath findpoly at 60 digits).

## What the gate read
- Break attempt (one fresh context, three rounds; break/verdict_3_98_p3.md, _r2.md, _r3.md of the run folder):
  FLAWED on two cosmetic points (the list of "prime factors in Z[x]" left out the integer content, in CLAIM.md
  item 7 and in two places of code/algdep.py), then SURVIVES after repair round 1 (texts reworded, folder rebuilt
  from step 0, the four result files byte-identical), then SURVIVES again after repair round 2 (one sentence of
  CLAIM.md item 12, documents only). Its own refinement reaches 13045 decimals and its own lattice search returns
  the same polynomial.
- reproduce.md: pass: true. Own checker before reading the code; own refinement by another method to 10020
  decimals, equal to all 6500 saved decimals, the polynomial still vanishing there; the polynomial recovered by
  its own lattice searches (variable c on 3500 decimals, and y on 5000 decimals); steps A to D of REPRODUCE.md
  rerun in private copies with the four result files rebuilt byte for byte. One difference that it reports and
  does not count: the diagnostic "double_sv_min" in four saved output files differs from its reruns in the last
  digits and follows the number of numerical threads.
- novelty.md: pass: true. Table read at 2026-11-26T13:46:48Z (HTTP 200 for /plain and for the index): the row
  lists no polynomial and no star. No public source with a polynomial for the row; the credited repository
  records "no polynomial of degree <= 30". Limits it names: no general web search, Kottwitz 1991 answered HTTP 403
  (not retried), the MIT archive files were not downloaded.
- criterion.md: pass: true, with the sentence above as its scope.

## Downgrades considered
- Stretched criterion. The parenthesis of p3 names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits".
  The skeptic reads it as the standard of evidence for "shown" (a search on some digits, a confirmation on digits
  the search did not see) and says that, read as a recipe, the clause is not met. The scope sentence says so in
  its last clause. The gate keeps the status and reports the reading to the human; the same reading was taken
  for rows (3,36) and (3,33).
- "Contact structure verified rigid" with rattlers. The rank statement covers the 96 points that are in contact
  pairs; the 2 rattlers are named and are outside the statement. The skeptic took this reading with reasons; the
  plan froze it before the build. Kept, and reported to the human as a reading.
- Reproduction mismatch. The one difference found by REPRODUCE is in the last digits of a float64 diagnostic that
  no document cites; it depends on the thread setting of the numerical library, is repeatable for a fixed
  setting, and no result file changes. The gate does not count it as a mismatch of the claim and reports it.
- Hedging panelist: none; each file ends with a decided pass and lists what it did not check.
- Table. The gate's own read: https://spherical-codes.org/plain at 2026-11-26T14:25:12Z and the index at
  14:25:13Z (HTTP 200 each; data/fetch_record_gate.txt): line "3,98,0.931239991046" with no polynomial; the index
  row has no star and no polynomial. Four other rows differ from the copy saved at 11:25Z.
- The panel that judged. A first panel of three fresh contexts was started at 13:29Z and stopped by the main
  session about nine minutes later, before any of the three had written a verdict (the panel folder was empty),
  because the REPRODUCE skeptic of the other claim of today had just failed that claim on a sentence that this
  claim's item 12 shared ("held three more files": the repository lists eight paths for the row). The sentence
  was corrected (repair round 2), the break referee judged the corrected folder (round 3), and three new fresh
  contexts judged it. No skeptic who passed this claim saw another text than the final one. The stopped
  sessions' scratch folders are kept in break/stopped_first_panel. Reported to the human.
- Credit. The NOVELTY skeptic lists three further files of the credited repository about this row, its verdict
  table and a preprint; CLAIM.md says that its list may be incomplete. The package's credits name them.
- Disclosures: each fresh context says that an index of the operator's workflow notes was present in its
  start-up context and that it was not opened or used.
- One object, one row; no sample presented as complete; no capped search used as an exclusion.
- Known outside this claim (not part of it, not panelled): the formalist lens of the other run folder of today
  holds an exact certificate that a code with these contact pairs exists whose cosine is a root of this
  polynomial. The scope above says "NOT shown" for exactly that, which is true of this claim folder.
