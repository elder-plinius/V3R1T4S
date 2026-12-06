# gate — hp-lattice-folding-benchmark-energies, cell S1-9 (2D triangular), run 2026-11-28-0341

status: CONFIRMED_PARTIAL
confirmed_scope: The conformation `object/exhibit_s1_9_v4.txt` (sha256 105841ad…a768d17; seq = Thachuk 2007 Table 1 S1-9 verbatim, 85 residues) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 101 non-consecutive H-H contacts, energy -101, strictly below the only published 6-neighbour 2D-triangular value for S1-9, -98 (Bouroubi & Boumedine 2021, arXiv 1907.04190 / TJEES 29(2), Table 3 row 9, GALSTS; all other columns NA).

## The gate decision (main session, 2026-11-28T11:0xZ; resume session after the 04:45Z interruption)
- Claim: runs/2026-11-28-0341/claim/ (object sha256 105841ad...), the v2 packet: same object and same
  one-sentence claim as the 04:44Z packet (claim_v1/), plus inputs/published_values.md and
  inputs/thukral_2018/ (now known to be Dubey, Balaji, Kini & Sathish Kumar 2018; see
  claim/AUTHOR_ATTRIBUTION_CORRECTION.md) so the skeptics could judge a published table that names
  this sequence under a "2D triangular lattice" caption. The 08:21Z fresh panel of the v1 packet
  (panel_v1/: 3x pass: true) had not seen that table and was therefore not used for gating.
- Panel: three fresh headless pi contexts (`pi -p --model zai/glm-5.4 --thinking max`), each given
  only its own copy of claim/ plus its own instruction; all three wrote "context: headless pi -p"
  and "pass: true":
  - REPRODUCE (panel/reproduce_ctx, started 09:39:11Z): own checker from the definition; 101
    contacts; deterministic; the eight-move table judged from its own Section 3 ("eight moves ...
    not the six-neighbour triangular lattice of this claim") and its 84-residue printed row.
  - CRITERION (panel/criterion_ctx, started 09:39:51Z): every quantifier hunted; "Thukral et al.
    2018 does NOT count" (eight-move lattice definition; printed B9 is 84 residues; -115 exceeds
    the combinatorial maximum of 101 contacts for 59 H on this lattice); confirmed_scope as above.
  - NOVELTY, attempt 2 (panel/novelty2_ctx, started 10:30:06Z): both status sources fetched once,
    HTTP 200 (Thachuk 2026-11-28T10:38:46Z, ar5iv 2026-11-28T10:39:18Z), byte-identical to the
    packet's copies; last-24-month literature/code sweep (arXiv, OpenAlex, Crossref, GitHub, Zenodo,
    repo PRs) nothing for this cell; trivial-edit test negative (23/101 shared contacts with the
    published object; a 2 x 60 s local polish of the published -98 never leaves -98);
    "Novelty: PASS".
  - NOVELTY, attempt 1 (panel/novelty_attempt1_pending_status_check.md, panel/novelty_ctx/, started
    09:39:31Z): its single honest fetch of the Thachuk status source returned HTTP 500 (EMBL-EBI
    "service ... currently unavailable", 09:54:19Z-09:55:26Z); it wrote "novelty: PENDING STATUS
    CHECK", pass: false, and said so. Not retried inside that context. The same endpoint answered
    HTTP 200 byte-identically to the resume session at 09:10:44Z, to the S1-6 NOVELTY skeptic at
    09:47:40Z and to the attempt-2 skeptic at 10:38:46Z, so a second fresh NOVELTY context was run
    (a new panel run, not a retry in the old one); its verdict is panel/novelty.md. Both verdicts
    are kept.
- Downgrade checklist (kit/RUN.md step 7), checked against the three gating verdicts:
  - hedging panelist: none (each states its result unconditionally; attempt 1 is a documented
    infrastructure failure, not a hedge about the claim, and is not a gating verdict).
  - reproduction mismatch: none: four independently written checkers (the run's, REPRODUCE's,
    CRITERION's, NOVELTY's) all count exactly 101 non-consecutive H-H contacts; deterministic.
  - value not strictly better than the live table: -101 < -98; the table re-fetched live at
    10:39:18Z (HTTP 200, byte-identical); fresher than 6 h at gate time.
  - stretched criterion / hidden quantifier: CRITERION and NOVELTY both judged the published
    table question explicitly from the primary text (eight-move lattice by the paper's own
    definition; printed row is not the sequence; -115 unreachable on this lattice) and the
    "really the 6-neighbour lattice" question from the exhibit and the bar paper's own drawings.
  - scope wider than what was reproduced: one cell (S1-9, 2D triangular); no optimality claimed
    in the scope (two skeptics observed that -101 attains the 150-edge bound for 59 H sites and
    may be the optimum — a side observation, not part of the confirmed scope; dossier lead 2).
  - sample presented as complete / capped search as exclusion: n/a (explicit object).
  - table value obtained by evasion: no (one honest GET per status source per fetcher; the 500 of
    attempt 1 was not retried there; the 403/429 hits reported by skeptics were GitHub/Semantic
    Scholar/OpenAlex search endpoints, not status sources, and were not retried).
  - several objects bundled as one claim: no (one object, one cell).
  - unresolved benchmark baseline: n/a.
  - subsumption: the same cell was packaged at -99 on 2026-11-27 (unsubmitted); -101 is a strictly
    stronger object for the same partial win; the human should submit this package in place of
    that one (REPORT.md "Ready for you").
- Status: CONFIRMED_PARTIAL (the enumerated partial win "fcc-or-tri-new-best", one cell: S1-9,
  2D triangular, -101 < -98).
- Residual for the human: Bockenhauer et al. WABI 2008 unread (paywalled; NA at length 85 in
  Bouroubi-Boumedine's Table 3).
- Next: package per kit/SUBMIT.md; `check_run.py --package` must print PASS.
