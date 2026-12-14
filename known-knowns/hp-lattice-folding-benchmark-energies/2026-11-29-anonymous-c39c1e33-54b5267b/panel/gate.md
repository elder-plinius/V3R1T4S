# gate — hp-lattice-folding-benchmark-energies, cell S1-10 (2D triangular), run 2026-11-29-0341

status: CONFIRMED_PARTIAL
confirmed_scope: The conformation object/exhibit_s1_10_v5.txt (sha256 54b5267b…) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice of the Thachuk 2007 Table 1 sequence S1-10 (verbatim, 100 residues) with 96 non-consecutive H-H contacts, energy -96, strictly below the published -87 for the same sequence in Bouroubi & Boumedine, arXiv 1907.04190 (TJEES 29(2) 2021), Table 3 row 10 (GALSTS; all other columns NA), and also strictly below the -72 of Dubey et al. 2018 (Adv. Bioinformatics, PMC6031167) Table 5 row B11 under any reading of that table.

## The gate decision (main session, 2026-11-29T04:44Z)
- Claim: runs/2026-11-29-0341/claim/ (object sha256 54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f,
  the v5 engine's checkpoint of run v5_s1_10_b at 04:17Z, re-validated by the deterministic checker in a fresh
  process: `VALID: n=100, lattice=2D-triangular, H-H contacts=96, energy=-96`). Built by
  attempts/optimizer/code/mkclaim_s1_10_v5.py from the 2026-11-28 S1-10 packet's inputs (tonight's byte-identical
  fetches of both status sources) plus inputs/published_values.md and inputs/our_previous_unpublished_s1_10_v4_minus94.txt.
- Packet defect, disclosed: CLAIM.md was NOT written into the packet before the panel (the build script composed it
  but never saved it); the three skeptics saw the one-sentence claim in REPRODUCE.md and INSTRUCTION.md, and the
  CRITERION skeptic explicitly recorded that it "judged the partial-win statement as quoted verbatim in
  INSTRUCTION.md". CLAIM.md (same one-sentence claim, the partial win and the full criterion verbatim) was added
  to claim/ at 04:44Z, after the verdicts; it changes nothing the panel judged.
- Panel: three fresh headless pi contexts (`pi -p --model zai/glm-5.4 --thinking max`, run_panel_s1_10.sh,
  launches staggered 20 s at 04:16:35Z / 04:16:55Z / 04:17:16Z; finished 04:30:46Z), each given only its own copy
  of claim/ plus its own instruction; all three wrote "context: headless pi -p" and "pass: true" (panel/):
  - REPRODUCE (panel/reproduce.md): own checker written from the definition before reading any author code;
    sequence re-derived from the fetched XML with its own expander (all 21 Table 1 rows expand to their printed
    lengths); 96 contacts by four independent counts; determinism (two runs, byte-identical output); six negative
    controls rejected; the bar -87 read from the primary HTML and reconfirmed on the paper's own decoded Fig. 9(j)
    drawing (-87 under the claim's lattice).
  - NOVELTY (panel/novelty.md): both status sources fetched once, HTTP 200 (Thachuk 04:19:15Z, ar5iv 04:19:22Z),
    byte-identical to the packet's copies; 24-month sweeps (arXiv API 8 queries, OpenAlex, GitHub code search,
    this repo's 1,233 PRs pages 1-13 and its releases: none); trivial-edit test negative (27/99 steps at best
    against the published drawing under all 12 symmetries x reversal; all 1- and 2-pivot neighbours of the
    published -87 enumerated, best -87; 40-s pivot anneals from the published drawing stay at -87); the object
    was seeded from our own unpublished -94, not from any published object; "novelty: PASS". Böckenhauer 2008:
    one honest GET bounced to Springer's IdP (HTTP 302), not retried, not worked around; tabulated NA at length
    100 by the bar paper.
  - CRITERION (panel/criterion.md): every quantifier hunted (same sequence character-for-character against the
    primary XML and the bar paper's differently notated row; the lattice verified from the object — zero
    (1,-1)/(-1,1) steps — and from the bar paper's own drawings whose PSTricks axes are 60 degrees apart; the
    energy convention identical in all three texts; "published value" read both ways; Dubey et al. 2018 excluded
    as a triangular table and above -96 in any reading; no null model needed for an explicit object);
    confirmed_scope as above.
- Downgrade checklist (kit/RUN.md step 7), each checked against the three verdicts:
  - hedging panelist: none (each states its result unconditionally).
  - reproduction mismatch: none: three independently written checkers (the run's, REPRODUCE's, NOVELTY's;
    CRITERION's a fourth) all count exactly 96 non-consecutive H-H contacts; deterministic across runs.
  - value not strictly better than the live table: -96 < -87 (GALSTS; every other column NA at length 100).
    Live re-fetches: NOVELTY 04:19Z (HTTP 200, byte-identical) and the gate's own at 04:43:41Z (Thachuk) and
    04:44:06Z (ar5iv), both HTTP 200 and byte-identical (`cmp`) to the scout's 03:48/03:49Z copies
    (data/gate_*); fresher than 6 h at gate time.
  - stretched criterion / hidden quantifier: CRITERION and NOVELTY both judged the published-table question
    from the primary texts (eight-move lattice by Dubey et al.'s own Section 3; its printed B11 is not the
    sequence; -72 above -96 in any reading) and the "really the 6-neighbour lattice" question from the exhibit
    and the bar paper's own drawings.
  - scope wider than what was reproduced: one cell (S1-10, 2D triangular); the full bank criterion is not
    asserted; no optimality claimed (the formalist lens's lattice floor for this cell is -103: progress, not
    part of this claim).
  - sample presented as complete / capped search as exclusion: n/a (explicit object).
  - table value obtained by evasion: no (one honest GET per status source per fetcher; the only 3xx/4xx
    reported by a skeptic were Springer's IdP bounce for the paywalled Böckenhauer chapter and GitHub API
    rate answers — neither retried, neither a status source).
  - several objects bundled as one claim: no (one object, one cell).
  - unresolved benchmark baseline: n/a (published table values, re-fetched live).
  - subsumption: the same cell was packaged at -94 on 2026-11-28 (outbox/2026-11-28-anonymous-c39c1e33-27e061f9,
    unsubmitted); -96 is a strictly stronger object for the same partial win; the human should submit the -96
    package in place of that one (REPORT.md "Ready for you").
- Status: CONFIRMED_PARTIAL (the enumerated partial win "fcc-or-tri-new-best", one cell: S1-10, 2D triangular,
  -96 < -87), standing only if `check_run.py` prints CHECK_RUN: PASS.
- Residual for the human: Böckenhauer et al. WABI 2008 unread (paywalled; NA at length 100 in the bar paper's
  TS column).
- Next: package per kit/SUBMIT.md; `check_run.py --package` must print PASS. The two S1-10 runs continue to their
  caps (08:58Z); if one finds a lower energy, a NEW packet and a NEW panel are needed before it replaces this one.
