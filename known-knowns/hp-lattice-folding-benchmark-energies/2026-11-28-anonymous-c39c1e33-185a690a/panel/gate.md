# gate — hp-lattice-folding-benchmark-energies, cell S1-6 (2D triangular), run 2026-11-28-0341

status: CONFIRMED_PARTIAL
confirmed_scope: The conformation object/exhibit_s1_6_v4.txt (sha256 185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c), carrying the Thachuk 2007 Table 1 sequence S1-6 verbatim (50 residues), is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 42 non-consecutive H-H contacts, energy -42, strictly below the published -41 (Bouroubi-Boumedine 2021 Table 5 E*, arXiv 1907.04190; Fefelova, Lytvynenko & Fefelov 2021 Table 4 CLONALG+DE best, DOI 10.23939/ujit2021.02.027) and below the -40 of Bouroubi-Boumedine's own GALSTS.

## The gate decision (main session, 2026-11-28T10:3xZ; resume session after the 04:45Z interruption)
- Claim: runs/2026-11-28-0341/claim-s1_6/ (object sha256 185a690a...), built 2026-11-28T09:3xZ by
  the resume session from the wave-2 run v4_s1_6_a (PID 151397, launched 04:42:58Z, inside the
  frozen PREREG.md's cell list and threshold "S1-6 <= -42").
- Panel: three fresh headless pi contexts started 09:42Z (`pi -p --model zai/glm-5.4 --thinking max`,
  panel-s1_6/repanel via repanel_run.sh), each given only its own copy of claim-s1_6/ plus its own
  instruction; all three wrote "context: headless pi -p" and "pass: true" (panel-s1_6/).
- Downgrade checklist (kit/RUN.md step 7), each checked against the three verdicts:
  - hedging panelist: none. REPRODUCE: "Everything the instruction asks me to check holds" (its one
    defect note, a dangling reference to the decoded Fig. 9(f) file, concerns side evidence it
    re-derived itself with the same result, -40; the file has since been added to the packet).
    NOVELTY: "novelty: PASS ... No tie, nothing lower anywhere". CRITERION: "a genuine, non-subsumed
    win", every quantifier "(i)-(iv) met".
  - reproduction mismatch: none: three independently written checkers (the run's, REPRODUCE's,
    CRITERION's) all count exactly 42 non-consecutive H-H contacts; deterministic across runs; the
    author's checker command in REPRODUCE.md now runs as written (inputs/seqs/s1_6.txt shipped).
  - value not strictly better than the live table: -42 < -41 (Bouroubi-Boumedine Table 5 E* =
    best-known column; Fefelova et al. 2021 Table 4 CLONALG+DE best) and < -40 (GALSTS). NOVELTY
    re-fetched Thachuk (HTTP 200, 2026-11-28T09:47:40Z, byte-identical) and Bouroubi-Boumedine
    (HTTP 200, 2026-11-28T09:49:10Z, byte-identical) live; the resume session's own gate re-fetch
    (09:10Z) was byte-identical too; fresher than 6 h at gate time. No 401/403/429/503 on any
    status source by this panel.
  - stretched criterion / hidden quantifier: CRITERION judged the partial-win statement literally:
    same sequence character-for-character (three spellings expanded independently: Thachuk,
    Fefelova, Dubey et al.); lattice verified as 6-neighbour from the exhibit (8-neighbour-only diagonal
    pairs present but correctly not counted) and from both bar papers' own definitions/figures;
    "published value" read both ways (-41 E* / -40 own best) and beaten under both; Dubey, Balaji, Kini & Sathish Kumar
    2018 Table 5 (eight-move lattice by its own Section 3) excluded as a triangular table, and in
    any case its B6 values (-41, -41, -38) are above -42.
  - scope wider than what was reproduced: one cell (S1-6, 2D triangular); the full bank criterion
    is not asserted; the CRITERION sentence names exactly the two published -41 values and -40.
  - sample presented as complete / capped search as exclusion: n/a (explicit object).
  - table value obtained by evasion: no (one honest GET per source per fetcher, UA naming
    V3R1T4S; the only 429 reported by a skeptic was Semantic Scholar, not retried, not a status
    source).
  - several objects bundled as one claim: no. One object; the second run's different -42
    conformation is labelled corroboration only in the packet and was treated as such.
  - unresolved benchmark baseline: n/a (published table values, re-fetched live).
- Status: CONFIRMED_PARTIAL (the enumerated partial win "fcc-or-tri-new-best", one cell: S1-6,
  2D triangular, -42 < -41).
- Residuals for the human (REPORT.md "Needs you"): Bockenhauer et al. WABI 2008 unread (both
  secondary tables list no value for this cell in it); Islam & Chetty 2013 and Su & Tsay 2014
  unread (their values as tabulated by Dubey et al. 2018 are -41, above -42).
- Next: package per kit/SUBMIT.md; `check_run.py --package` must print PASS.
