# NOVELTY verdict - claim_r8 (bernstein-constant-digits, 274 decimals)

context: subagent (general-purpose, Claude Code Agent tool)
skeptic: NOVELTY
started: 2026-12-03T18:41Z  finished: 2026-12-03T19:08Z

novelty: CONFIRMED - 274 decimals strictly exceeds every published or publicly visible value
of beta found: the live OEIS A073001 count (50) and the reverted, never-approved OEIS draft
extension (107). Not a tie, not obtainable from either by any trivial edit.

## 1. Status source, read live once

| UTC | HTTP | URL | what it shows |
|---|---|---|---|
| 2026-12-03T18:43:43Z | 200 | https://oeis.org/A073001 | 17409 bytes. DATA = 50 terms `2, 8, 0, 1, 6, 9, 4, 9, 9, 0, 2, 3, 8, 6, 9, 1, 3, 3, 0, 3, 6, 4, 3, 6, 4, 9, 1, 2, 3, 0, 6, 7, 2, 0, 0, 0, 0, 4, 2, 4, 8, 2, 1, 3, 9, 8, 1, 2, 3, 6`; OFFSET 0,1; KEYWORD cons,nonn,more; LINKS "Table of n, a(n) for n=0..49"; STATUS approved |
| 2026-12-03T18:44:00Z | 200 | https://oeis.org/A073001/b073001.txt | 291 bytes, 50 terms, n = 0..49, sha256 3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7 (byte-identical to record/b073001.txt) |
| 2026-12-03T18:44:41Z | 200 | https://oeis.org/history?seq=A073001 | newest revision #41 (2026-08-30, "reverting", status proposed -> approved); no newer revision, no pending draft |

Live value quoted: **0.28016949902386913303643649123067200004248213981236 - 50 decimals**, read
2026-12-03T18:43:43Z (page) and 18:44:00Z (b-file). Claimed: 274 decimals. The first 50 claimed
decimals equal the live b-file (checked digit by digit).

## 2. The reverted OEIS extension: is it published, and does it pre-empt the claim?

What the live history page shows: revision #37 (2026-08-24) changed DATA to 107 terms
(a(0)..a(106)) and the status from approved to editing; #38 and #40 moved it to proposed; editors
in #39 asked how the digits were computed and cited the OEIS AI-use policy; the submitter's only
reply described integer-sequence membership for a different sequence, i.e. no method for this
constant; the submitter asked for closure and #41 (2026-08-30) reverted. The 107-digit DATA was
therefore never part of an approved (published) version of A073001, but it has been publicly
visible in the revision history since 2026-08-24, before this run began (2026-11-26).

My judgement: treat it as a public prior disclosure for priority purposes, but not as a published
value under the criterion. The verdict is the same either way:

- All 107 reverted decimals agree with the claim (re-checked here from the live history page):
  the reverted string is a strict prefix of the claimed one. So **decimals 51-107 are not new to
  the public record**; the claim's genuinely new contribution relative to anything public is
  decimals 108-274 (167 decimals).
- 274 > 107 strictly. Deletion or restriction of the 107-digit string gives at most 107;
  relabelling and symmetry do not apply to the digits of a constant; there is no valid
  propagation rule that extends the decimals of this limit; and no local numerical polish of a
  107-decimal value yields 274 without the full computation (certified Remez errors for n up to
  400 at 450 digits plus extrapolation), which is the claim's own work.
- Seeding: PREREG.md (stated as written 2026-11-26T10:12Z) commits not to use the reverted digits
  as target, seed or check, and record/PUBLISHED_RECORD.md says no comparison against them was run
  for the 274 figure. I cannot verify that from the folder (see defect 4). It does not matter for
  novelty: even if seeded, the result beats by 167 decimals what the trivial edits of that object
  alone give (107).
- Robustness: the claim's own most conservative figure (247, the pre-registered contiguous halves,
  REPRODUCE.md section 5) would still beat 107 by 140. So novelty does not depend on the
  design-choice issue disclosed in DESIGN_PROVENANCE.md. Whether decimals 108-274 are correct is a
  question for the other two skeptics; this verdict is the standard one, conditional on the digits
  being correct.

## 3. Literature and code, last 24 months and earlier

No source anywhere was found with more than 50 decimals of beta, apart from the reverted OEIS draft
(107).

- arXiv API, two queries (Bernstein constant; best/minimax/Remez approximation of |x| or absolute
  value by polynomials), newest first: 7 and 80 hits. In the 24-month window the only related items
  are 2610.31546 (convex Bernstein constant for |x|^lambda, a different quantity, no digits) and
  2607.02669 (Bernstein-Ganzburg limit for weighted approximation, no digits of beta).
- OpenAlex ("Bernstein constant", from 2024-12-01, 60 works) and Crossref (100 rows) surfaced two
  relevant Zenodo records, both read:
  - "The Bernstein constant: ten rigorously certified digits", Zenodo, version 1.0.0, published
    2026-08-26, resource type Dataset. Its version DOI is 10.5281/zenodo.22106775, and the concept
    (all-versions) DOI is 10.5281/zenodo.22106774. It gives a rigorous interval-arithmetic enclosure 0.280169499016595460711186 <= beta <=
    0.28016949904799999998, i.e. ten correctly rounded places. It explicitly rests on nothing
    beyond the ~50-digit Varga-Carpenter estimate and publishes no longer estimate. One version
    only; its GitHub companion has no releases and its tree holds only the certificate. The
    claimed value lies inside this enclosure (checked in exact rationals). This is the
    neighbouring cell "rigorous digits"; the claim does not compete there and says so.
  - 10.5281/zenodo.24280405 (2026-11-16), unimodality of a ratio of Bernstein-type constants for
    |x|^alpha: PDF read in full text, no digits of beta.
- Zenodo search ("Bernstein constant" OR "Bernstein's constant"): exactly those two records.
- Web search (7 queries, including exact-string searches for claimed decimals 41-80, 107-146 and
  the reverted 51-90 segment): nothing beyond 50 decimals; the longer strings are not indexed
  anywhere public. MathWorld (updated 2026-12-02) shows 10 digits, Wikipedia 12, both citing
  Varga-Carpenter / A073001.
- GitHub code search for the 46-decimal prefix: 20 hits, all <= 50 decimals (the HorizonMath
  benchmark's reference value is the OEIS 50 digits; a numberdb proposal dated 2026-09-23 quotes the
  same 50; constant libraries). Code search for the 55-decimal prefix and for decimals 51-70: zero
  hits. HorizonMath has no releases. OEIS search "Bernstein constant": A073001 is the only entry for
  this constant.
- Neighbouring cells checked: the convex Bernstein constant, the |x|^alpha and weighted
  Bernstein-type constants, and the rigorous-enclosure cell above. None gives more than 50 decimals
  of beta, and none yields beta to more digits by a trivial edit.

## 4. Kit repository

- TROPHY_CASE.md: no Bernstein / A073001 / Varga entry. The local checkout and remote main are
  byte-identical (31306 bytes).
- known-knowns/: no Bernstein entry. The local checkout lags (74 directories) and remote main has
  80; none of the 80 matches. A recursive remote tree (11217 entries, not truncated) has exactly
  one matching path, the open target under known-unknowns/.
- Pull requests and issues in **every state**: a full listing of 1340 items (numbers 1..1340
  contiguous; 1283 PRs, 57 issues; 637 open, 703 closed). None mentions Bernstein's constant,
  A073001, 2801694990, Varga or the target id. Separate PR search "bernstein": 7 hits, all other
  targets. No releases.
- So no earlier filing, by this run or anyone else, exists in the kit.

## 5. Defects, worst first (none changes the verdict)

1. **Decimals 51-107 have prior public disclosure.** They appear in OEIS A073001 revision #37
   (2026-08-24; never approved; reverted 2026-08-30) and agree with the claim. The claim discloses
   this honestly in record/PUBLISHED_RECORD.md. Any write-up or OEIS submission should state that
   decimals 51-107 were publicly visible before this run, and should not present them as first
   computed here. The new part is decimals 108-274.
2. **The claim's recorded literature search is stale and narrow.** record/PUBLISHED_RECORD.md
   records arXiv-only queries at 2026-11-26T10:05Z, and the criterion asks for a search re-run
   immediately before claiming. It also does not cite the 2026-08-26 Zenodo ten-digit rigorous
   enclosure (version DOI 10.5281/zenodo.22106775; concept DOI 10.5281/zenodo.22106774), although CLAIM.md (line 281) and REPRODUCE.md (lines 395
   and 434) rely on "the strongest rigorous enclosure known" without a citation. This panel's
   re-run closes the gap and finds nothing that changes the count.
3. **No status re-fetch immediately before the claim.** The last fetch the folder records is
   2026-11-30T22:44:35Z (page only, with the b-file "read by hand"), against PREREG.md's own
   live-comparator commitment. This panel's fetch at 2026-12-03T18:43-18:44Z closes it: still 50.
4. **The non-use of the reverted digits is self-attested.** PREREG.md carries an in-file
   timestamp only, and nothing external in the folder (commit hash, third-party log) fixes when it
   was written. Not verdict-relevant, for the reason in section 2.
5. **PREREG.md cites material not shipped in the claim folder.** It refers to code/dvp_check.py,
   BRIEF.md, data/criterion_verbatim.txt, LOG.md and an "83a pull request", none of which is in the
   folder. On those points the folder does not describe itself.
6. **WITHDRAWN - my error, not a defect of the claim.** An earlier version of this file reported
   five files appearing under record/ at 18:41Z and gone by 18:42Z. That was wrong. My first
   command chained a recursive listing of the claim folder with a header-less `ls` of the panel
   directory piped to `head -5`. The panel directory's first five names printed directly under the
   record/ block, and I misread them as record/ contents. Nothing in the claim folder was created
   or deleted. record/ held only PUBLISHED_RECORD.md and b073001.txt throughout, and
   MANIFEST.sha256 verifies (30 of 30 OK at 19:05Z).

## 6. Limits of this search (refusals and failures recorded, none retried)

- 2026-12-03T19:02:22Z HTTP 429 Semantic Scholar API: refused, not retried.
- 2026-12-03T18:57:42Z zbMATH Open API: connection reset, no HTTP status. Not retried.
- 2026-12-03T18:46:38Z and 18:46:49Z: two GitHub issue-search queries got a TLS handshake timeout
  with no HTTP status. Not retried. They are covered by the full issue and PR listing in section 4.
- 2026-12-03T18:59:18Z HTTP 400 Zenodo search: my own malformed request (page size 100 is above
  the anonymous limit of 25). The corrected request (size 25) at 19:01:03Z returned 200. This was a
  different, corrected request, not a retry after a refusal.
- Not searched: Google Scholar, MathSciNet and paywalled journal full texts. Web search uses a
  US-only index, and every index lags. A source with 274 or more decimals that escaped arXiv,
  OpenAlex, Crossref, Zenodo, GitHub code search, OEIS and web search is unlikely but not excluded.
- No permission prompt blocked anything. No .p file was opened, and none exists in the claim folder.

## scope

Claim folder files opened: CLAIM.md, STATUS_SOURCE.txt, TARGET_STATEMENT.txt,
record/PUBLISHED_RECORD.md, record/b073001.txt, CRITERION_full.txt, CRITERION_partial_wins.json,
MANIFEST.sha256, VERIFICATION_METHOD.txt, object/beta_decimals_274.txt, object/certificates.sha256,
PREREG.md (whole), DESIGN_PROVENANCE.md (lines 1-60), REPRODUCE.md (lines 380-449). I also grepped
the folder's *.md, *.txt and *.json for revert / seed / priority / rigorous-enclosure terms, and ran
`sha256sum -c MANIFEST.sha256`, which reads every file's bytes, including the certificate file, but
parses none of them. Because of the misreading withdrawn in defect 6, I also tried to open
record/novelty.md, which has never existed, and got "file does not exist". Panel directory: my
first command ran `ls` on it piped to `head -5` (to confirm it existed before writing this file).
That printed five file names and no content. No file under panel/ other than this verdict was
opened. Not
opened: code/, data/, PREREG_extension_2026-12-01.md, RESULT_extension_2026-12-02.md, the rest of
REPRODUCE.md and DESIGN_PROVENANCE.md.

Kit checkout: TROPHY_CASE.md (byte-compared with remote and grepped), the known-knowns/ listing,
`git rev-parse HEAD`, `git log -5`, `git remote -v`. One scope excursion is disclosed here: a grep
for "bernstein|A073001|2801694990" over the whole checkout printed matching lines from
bank/targets.json and known-unknowns/ in passing. Those lines were not used for this verdict.
Outside the claim folder and the kit, I opened only my own verdict file and scratch downloads.

Fetch log. UTC time, HTTP status, URL. GitHub reads went through `gh api`. Account-name path
segments are written as <owner> to meet the publication rule; the full URLs went to the caller.

- 18:43:43Z 200 https://oeis.org/A073001
- 18:44:00Z 200 https://oeis.org/A073001/b073001.txt
- 18:44:41Z 200 https://oeis.org/history?seq=A073001
- 18:46:06Z 200 gh api repos/<owner>/V3R1T4S
- 18:46:14Z 200 gh api search/issues?q=repo:<owner>/V3R1T4S+is:pr+bernstein
- 18:46:38Z none (TLS timeout) gh api search/issues?q=repo:<owner>/V3R1T4S+A073001
- 18:46:49Z none (TLS timeout) gh api search/issues?q=repo:<owner>/V3R1T4S+bernstein-constant-digits
- 18:46:59Z 200 gh api search/issues?q=repo:<owner>/V3R1T4S+2801694990
- 18:47:05Z 200 gh api search/issues?q=repo:<owner>/V3R1T4S+Varga+Carpenter
- 18:47:26Z to 18:49:31Z 200 x16 gh api repos/<owner>/V3R1T4S/issues?state=all&per_page=100&page=1..16 (pages 15-16 empty)
- 18:49:57Z 200 gh api repos/<owner>/V3R1T4S/commits/main
- 18:50:05Z 200 gh api repos/<owner>/V3R1T4S/contents/known-knowns?ref=main
- 18:50:28Z 200 gh api repos/<owner>/V3R1T4S/contents/TROPHY_CASE.md?ref=main
- 18:50:39Z 200 gh api repos/<owner>/V3R1T4S/git/trees/main?recursive=1
- 18:51:03Z 200 gh api repos/<owner>/V3R1T4S/releases
- 18:51:29Z 200 http://export.arxiv.org/api/query?search_query=all:"Bernstein constant" OR all:"Bernstein's constant" OR (all:Bernstein AND abs:"best uniform approximation" AND abs:"|x|")&sortBy=submittedDate&sortOrder=descending&max_results=100
- 18:51:59Z 200 http://export.arxiv.org/api/query?search_query=(abs:"absolute value" OR abs:"|x|") AND (abs:"best approximation" OR abs:"best uniform" OR abs:Remez OR abs:"minimax") AND abs:polynomial&sortBy=submittedDate&sortOrder=descending&max_results=100
- about 18:52Z to 18:54Z: WebSearch x5. The tool exposes no status; results came back for each.
- 18:54:07Z 200 gh api search/code?q=2801694990238691330364364912306720000424821398
- 18:54:14Z 200 gh api search/code?q="Bernstein constant" 0.2801694990
- 18:54:20Z 200 gh api search/repositories?q=bernstein constant in:name,description,readme
- 18:54:54Z 200 gh api repos/<owner>/HorizonMath/contents/numerics/bernstein_constant.py
- 18:55:01Z 200 gh api repos/<owner>/numberdb-website/contents/agents/lessons/proposals/20260923T160954Z-ideas.md
- 18:55:08Z 200 gh api repos/<owner>/agent-swarm-research/contents/minlp-notes/research-20260929/reviews/consistency-review.md
- 18:55:24Z 200 gh api repos/<owner>/agent-swarm-research/contents/minlp-notes/research-20260929/reviews/consistency-review-checks/r3_kink_rates.py
- 18:55:59Z 200 gh api repos/<owner>/HorizonMath/contents/data/problems_full.json
- 18:56:09Z 200 gh api repos/<owner>/HorizonMath/releases
- about 18:56:40Z: WebFetch https://mathworld.wolfram.com/BernsteinsConstant.html. Content returned; the tool exposes no status.
- about 18:57:05Z: WebFetch https://en.wikipedia.org/wiki/Bernstein%27s_constant. Content returned; the tool exposes no status.
- 18:57:21Z 200 https://api.openalex.org/works?search="Bernstein constant"&filter=from_publication_date:2024-12-01&per-page=100
- 18:57:27Z 200 https://api.crossref.org/works?query.bibliographic=Bernstein+constant+best+approximation+absolute+value&filter=from-pub-date:2024-12-01&rows=100&select=DOI,title,issued,container-title
- 18:57:42Z none (connection reset) https://api.zbmath.org/v1/document/_search?search_string="Bernstein constant"&page=0&results_per_page=100
- 18:58:19Z 200 https://zenodo.org/api/records/22106774
- 18:58:40Z 200 https://zenodo.org/api/records/24280405
- 18:59:18Z 400 https://zenodo.org/api/records?q="Bernstein constant" OR "Bernstein's constant"&sort=mostrecent&size=100 (my malformed request)
- 19:00:06Z 200 https://zenodo.org/api/records/22106775/versions
- 19:00:33Z 200 https://zenodo.org/api/records/24280406/files/bernstein_unimodality1.pdf/content
- 19:01:03Z 200 https://zenodo.org/api/records?q="Bernstein constant" OR "Bernstein's constant"&sort=mostrecent&size=25
- 19:01:41Z 200 gh api repos/<owner>/bernstein-constant-certificate/releases
- 19:01:44Z 200 gh api repos/<owner>/bernstein-constant-certificate/git/trees/HEAD?recursive=1
- 19:01:58Z 200 gh api users/<owner>/repos (the certificate author's repository list)
- 19:02:22Z 429 https://api.semanticscholar.org/graph/v1/paper/search?query=Bernstein+constant+best+uniform+approximation+absolute+value&year=2024-2026&fields=title,year,externalIds,publicationDate&limit=100 (refused, not retried)
- 19:02:57Z 200 https://oeis.org/search?q=Bernstein+constant&fmt=data
- 19:03:47Z 200 gh api search/code?q=13931242539678392299
- 19:03:53Z 200 gh api search/code?q=2801694990238691330364364912306720000424821398123613931
- 19:03:58Z 200 gh api search/users (the August 2026 OEIS submitter's surname)
- 19:04:12Z 200 gh api users/<owner>/repos (one candidate account; nothing related to this constant)
- about 19:04Z: WebSearch x2. The tool exposes no status; results came back.
- 19:04:58Z 200 https://oeis.org/A264806 (an OEIS index row pointed here; it is an unrelated constant)

pass: true
