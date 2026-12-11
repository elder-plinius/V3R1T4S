# NOVELTY verdict: claim of 334 decimals of Bernstein's constant

context: subagent
target_id: bernstein-constant-digits
role: NOVELTY skeptic, fresh context. I did not read any other panel file.
written: 2026-12-06, fetches made 2026-12-06T17:56Z to 18:08Z

All file paths are relative to the claim folder. The claimed object is
`object/beta_decimals_334.txt` (337 bytes, sha256
`e4eee1b99d5168d12d91a92d77d6cc2f12a3640ae543ba6048e759146f130d82`): `0.` followed by 334 decimal
digits. I counted them, and all are digits.

## 1. Live status source

**Request:** `https://oeis.org/A073001`. **Response:** HTTP **200**, request sent
**2026-12-06T17:56:22Z**, 17,409 bytes, sha256
`6909fb7c842a862f7d9ecdccefb2cab53e9e915d2c828f1129c63041bb3a8675`.

- DATA holds **50 terms**. I counted them from the page.
- OFFSET is `0,1`, so a(0) = 2 is the first decimal, giving 0.28016949902386913303643649123067200004248213981236.
- KEYWORD is `cons,nonn,more` and STATUS is `approved`.
- The links section lists "Table of n, a(n) for n=0..49".
- The page footer reads "Last modified December 6 12:31 EST 2026. Contains 402431 sequences." That is a site-wide line, not a date for this sequence.

**Live comparator value: 50 decimals.**

I fetched two more OEIS URLs, one request each:

| URL | HTTP | UTC (sent) | bytes | sha256 | content |
|---|---|---|---|---|---|
| `https://oeis.org/b073001.txt` (redirected to `https://oeis.org/A073001/b073001.txt`) | 200 | 2026-12-06T17:56:45Z | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` | the header `# A073001 (b-file synthesized from sequence entry)` and 50 rows, indices 0..49 |
| `https://oeis.org/history?seq=A073001` | 200 | 2026-12-06T17:56:52Z | 37,193 | `d7332a86afe1296d922aee30b4bb1187571a2b366d79df79700ddb370bdeaf25` | revision history; see section 2 |

The b-file digest is byte-identical to every successful fetch recorded in `record/RECORD.md`. The
shipped `record/b073001.txt` has no OEIS header line, so its bytes differ (sha256 `82d23e82...`).
Its 50 (index, digit) pairs are identical to the live b-file, and the claim's first 50 decimals
equal them exactly.

No OEIS request was refused, and none was repeated.

## 2. The reverted a(50)-a(106) digits

The history page shows the following:

- **Revision #37 (Mon Aug 24 2026, 21:22:26 EDT)** extended DATA to 107 terms, adding a(50)-a(106).
- Editors then asked how the digits were computed. One editor's comment says the sequence needs
  specialist expertise and calls the submission's other edits untrustworthy.
- The submitter's only "explanation" was about a different sequence: an argument about factoring
  (n^k - 1)/(n - 1) with cyclotomic polynomials, which has nothing to do with this constant. The
  submitter then asked for the submission to be closed.
- **Revision #41 (Sun Aug 30 2026, 16:09:54 EDT)** reverted to 50 terms. It is the newest
  revision. No pending draft appears.

**The live sequence has 50 terms. The 107 digits exist only in the revision history, with no method.**

I extracted those 107 digits from the history page and compared them with the claim. **All 107
agree with the claim's first 107 decimals.** This matches the disclosure in `record/RECORD.md`.

**Can the claim be told apart from a restatement of those digits? Yes.**

1. **Length.** The claim has 334 decimals, 227 more than the reverted string. None of the trivial
   edits produces new decimals:
   - Deletion and restriction can only shorten a string.
   - Relabelling, symmetry and a propagation rule have no meaning for a decimal expansion.
   - A "local numerical polish" would have to be the whole Remez-and-extrapolation computation
     itself, since 227 further decimals of a limit cannot be had any other way.

   So 334 decimals cannot come from the 107 published ones by any trivial edit, alone or combined.
2. **Source of the digits.** I reran the claimant's own program on the shipped bracket extract,
   with no output-file argument so nothing was written:
   `code/extrapolate_precision_2026-12-06.py object/certs_bounds_1-486_dps600.jsonl record/b073001.txt`.
   - It finished in 4 s with `ACCEPTED`.
   - It printed a value byte-identical to `object/beta_decimals_334.txt`.
   - The six determinations agreed on 342, 351, 339, 411, 423 and 408 decimals, and D = 339 - 5 = 334.

   The digits therefore come out of the certified E_2n brackets. They are not copied from anywhere.
3. **No seeding.** I searched `code/` for digit strings past decimal 50 and found none. The only
   published digits the program reads are the first 50, used for condition (b), and the program
   ignores anything past them. The pre-registration (`PREREG_precision_2026-12-05.md` section 6)
   bans the reverted digits as a target, a seed or a check.

Agreement with the reverted digits is neither a strength nor a defect for novelty. Even if the
107 counted as a published value, 334 > 107 strictly.

## 3. Literature and code from the last 24 months

Each source was queried once. "200" means the response was served. GitHub was queried with the
authenticated `gh` client: exit 0 means HTTP 2xx. Where a URL contains a personal account name, I
have written that segment as `<owner>`.

| source | request | HTTP | UTC (sent) | sha256 of body | what it gives for beta |
|---|---|---|---|---|---|
| arXiv API | `https://export.arxiv.org/api/query?search_query=all:"Bernstein constant" OR all:"Bernstein's constant"` (newest first, 50) | 200 | 2026-12-06T18:01:12Z | `8981ec03af2091f25d462c18f81e772210457f76d96931695ed7658044175264` | 7 hits. One is within 24 months: arXiv 2610.31546 (2026-10-22), on convex Bernstein limits. It proves a constant exists for the convex problem and gives no digits of beta. |
| arXiv API | `abs:"best uniform approximation" AND abs:Bernstein` | 200 | 2026-12-06T18:01:24Z | `cf742c9692845ba56a6890b6b7670663c61e40a8267226801589110809e90851` | 2 hits (2024, 2016). Neither gives digits of beta. |
| Zenodo API | `https://zenodo.org/api/records?q="Bernstein constant"&size=25&sort=mostrecent` | 200 | 2026-12-06T18:00:44Z | `540a8d7ff8858c3e8de26f57d73dc1aa1101c756d55216208482ad1044000566` | 2 hits: the ten-decimal proved enclosure (section 4) and a 2026-11-16 preprint, below. |
| Zenodo file | `https://zenodo.org/records/24280406/files/bernstein_unimodality1.pdf?download=1` | 200 | 2026-12-06T18:01:46Z | `1704885b30b9d055511e625f86c066aa04a5d1cc04c3eaede5da4022260039e3` | Computer-assisted proof that a ratio of Bernstein-type constants for \|x\|^a is unimodal. It contains no decimal string of beta: I extracted the text and searched for `0.28...`. |
| Crossref | `https://api.crossref.org/works?query.bibliographic=Bernstein constant best approximation \|x\|&filter=from-pub-date:2024-12-01` | 200 | 2026-12-06T18:01:34Z | `100495b83dae1edcf7b7906a0a6431ec37e8e400cdef339537cbc1b992acc304` | Nothing on the digits of beta. |
| zbMATH Open API | `https://api.zbmath.org/v1/document/_search?search_string="Bernstein constant" py:2024-2026` | 200 | 2026-12-06T18:08:17Z | `1f6ed2e9e83f07208ca8733bf988c8d1251e8c2700baabf30a5510a10eb434b6` | 1 hit, the convex-limits paper above. |
| MathWorld | `https://mathworld.wolfram.com/BernsteinsConstant.html` | 200 | 2026-12-06T18:02:14Z | `93854283e29ebddc55f5c18e657072714f70af376be92922c47ae20ea69391cc` | `0.2801694990...` (10 decimals) |
| Wikipedia | `https://en.wikipedia.org/w/index.php?title=Bernstein%27s_constant&action=raw` | 200 | 2026-12-06T18:02:17Z | `1da6163ff7ccaa91bf7fe08ec763dc6694f13f1c30eb2ab7f5f23ce0d0392cf1` | `0.280169499023` (12 decimals) |
| fan wiki | `https://the-page-project.fandom.com/wiki/Bernstein%27s_constant` | 200 | 2026-12-06T18:04:35Z | `3cdf14da52c8f0dd55918283fc669335fde1b743e42f9cc53110fc38cd303b8c` | 20 decimals |
| Google Scholar | `https://scholar.google.com/scholar?q="Bernstein's constant"&as_ylo=2025` | 200, but the body is a JavaScript bot challenge with no results | 2026-12-06T18:04:59Z | `6d83bbec92f2278595a6597d69dcecf45f162f13a34c47fab59d4cdbabee2eec` | **Not readable.** Treated as a refusal and not retried. **Needs a human by hand.** |
| GitHub code search | the 53-decimal prefix `28016949902386913303643649123067200004248213981236139` | 2xx | 2026-12-06T18:02:28Z | (listing not hashed) | 0 hits |
| GitHub code search | the 46-decimal prefix `2801694990238691330364364912306720000424821398` | 2xx | 2026-12-06T18:02:30Z | (listing not hashed) | ~20 hits. I opened every one that is about this constant. Each carries at most 50 decimals (details below). |
| GitHub code search | `A073001` | 2xx | 2026-12-06T18:03:49Z | (listing not hashed) | No hit carries more than 50 decimals. |
| GitHub repo search | `bernstein constant`, `bernstein-constant` | 2xx | 2026-12-06T18:00:01Z | (listing not hashed) | 2 relevant repositories: the claimant's own certificate archive (created 2026-12-06) and the ten-decimal certificate repository (created 2026-08-26) |

Details of the code-search hits on this constant:

| file | UTC | sha256 | decimals of beta |
|---|---|---|---|
| a 2026 AI-benchmark repository (`<owner>/HorizonMath`), `numerics/bernstein_constant.py` | 18:02:47Z | `8c660215bd4b7993455d11f56f1724f4650e57000776c79f4c2742cb4fc0eeb5` | 50 |
| the same repository, `data/problems_full.json` | 18:03:30Z | `a908e879f8a474527916ff863bb900863135972f516d8fbb6558aa394a85492a` | 50; the task there asks for a closed form, not for digits |
| the Ramanujan Machine LIReC `calculator.py` | 18:03:59Z | `1c32bf0908ab159b3daef4b760255d1fd61e0e497700061cc226c32c6b9b2e4e` | 20 |
| a numberdb agent note | 18:03:12Z | `1d158cd8942c827085890322f1677eb5d08ce851c9609db011ea4454cf9b973b` | 50, quoting OEIS |

The rest are generic constant tables, which carry at most 50 decimals.

Release assets: the ten-decimal certificate repository has **no** GitHub releases and one tag,
`v1.0.0`. Its deposit is on Zenodo (section 4). The claimant's archive repository has two
releases, `dps450-n1-400` and `dps600-n1-486`, the latter published 2026-12-06T17:24:37Z. Both
hold E_2n bracket certificates, not a decimal value of beta, and both are the claimant's own data.

**Literature result.** The longest published decimal value of beta is still Varga-Carpenter's
50 decimals. Their 1985 abstract says "approximately 50 decimal places", and the paper calls the
value probably accurate to 50 places. The value is an estimate obtained by extrapolation. I found
nothing longer in the last 24 months. The only longer public strings are the reverted 107 in the
OEIS history and the claimant's own 274 (section 5).

Not checked by me:
- The full text of Varga-Carpenter (paywalled). I relied on the abstract, OEIS, and the dataset's
  literature note, which agree on 50.
- Varga's 1990 SIAM book (not online).
- Google Scholar (bot challenge).

All secondary sources agree on 50. The book is very unlikely to hold anything near 334 decimals,
but **a human should look at Google Scholar** before this is cited as a definitive literature search.

## 4. The proved ten-decimal enclosure

Found: **Zenodo dataset, DOI 10.5281/zenodo.22106775** (version 1.0.0, concept DOI
10.5281/zenodo.22106774, published 2026-08-26, CC-BY-4.0). It has a companion GitHub repository,
`<owner>/bernstein-constant-certificate`. I fetched its README on 2026-12-06T18:00:13Z (sha256
`2f35e9954d64ba82cc7717028167997666b96afc977324dfdeb9bbc42653622e`).

**What it proves.**
- `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, a width of 3.14e-11. That fixes
  **ten correctly rounded decimals, beta = 0.2801694990**.
- The upper endpoint comes from the classical inequality beta <= 2 mu_m at m = 64000. It is
  certified by branch-and-bound in Arb ball arithmetic: 436,201,931 cells, with every bound an
  exact rational.
- The lower endpoint is certified separately, also in Arb.
- Its own baseline is Varga-Carpenter's rigorous enclosure (their eq. 1.16), which fixes 5 decimals.
- It makes no priority claim, and it calls the 50-digit Varga-Carpenter value an estimate.

**Relation to this claim.** It is **a different kind of result**, and the two do not compete:

- That dataset *proves* 10 decimals of beta.
- This claim proves **no** decimal of beta. Its certificates bound each E_2n. The step from those
  rows to beta is an asymptotic extrapolation with no bound on the truncation error, as the
  package itself says.
- In the "proved decimals of beta" cell the record stays at 10, and this claim does not touch it.
- In the cell the target defines, "a decimal value of beta with D decimals" meeting conditions
  (a)-(c), with extrapolation explicitly allowed, the comparator is the 50 at OEIS. There 334
  beats it.
- The two results are consistent. I checked in exact rational arithmetic that the claimed value
  lies inside the proved enclosure: 7.27e-12 above the lower end and 2.41e-11 below the upper end.

## 5. This repository: trophy case, known-knowns/, and pull requests in every state

The local clone is at a detached commit from 2026-11-29, 50 commits behind `main`. I did not rely
on it. Everything below was read live from `main` through the GitHub API.

| item | UTC | result |
|---|---|---|
| repo head | 2026-12-06T17:57:35Z | `main` at `a28423a5b62a5197a5b639ece3680f60f16a7825`, committed 2026-12-06T14:14:59Z |
| `TROPHY_CASE.md` on `main` | 2026-12-06T17:57:51Z | 31,306 bytes, sha256 `83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113`. **No** mention of Bernstein, A073001 or `2801694`. |
| tree of `main`, recursive, not truncated | 2026-12-06T17:57:54Z | The only path matching `bernstein` or `A073001` is `known-unknowns/number-hunts/bernstein-constant-digits.md`. **There is no `known-knowns/bernstein-constant-digits/`.** |
| target page on `main` | same | sha256 `c054652664efe37b87584f9f99f0b3493b4f1f6d9815c6090fe60a5ff4f53e5d`. Unchanged since its only commit (2026-10-30). Still says "open as of 2026-10-30". |
| pull requests, `--state all`, searches `bernstein`, `bernstein-constant-digits`, `A073001` | 2026-12-06T17:58:22Z | The only claim on this target is **#1354**. The other `bernstein` hits are unrelated: polynomial gates, addition chains, guts-weenie, least QNR, Rupert. |
| all pull requests by the claimant's account, `--state all` | 2026-12-06T17:58:35Z | 40 pull requests. Only #1354 is about this target. None about this target is closed or merged. |
| issues | 2026-12-06T17:58:35Z | No issue mentions Bernstein. |
| #1354 | 2026-12-06T17:58:50Z | Details below. |
| #1354 `object/beta_decimals_274.txt` at the PR head `2389ec56d7c5` | 2026-12-06T17:59:18Z | sha256 `e778440313ff8b0581f154c96a5bde2068a814d638861f998986685ca6d9921d`. 274 decimals, an **exact prefix** of the 334 claimed here (274 of 274). |

Pull request #1354 in detail:

- Title: "[claim] bernstein-constant-digits: 274 decimals of beta as the agreed prefix of three
  disjoint-range pairs and three +20% witnesses".
- It is a draft, **still OPEN**, created 2026-12-05T18:12:21Z.
- It has no labels, no reviews and no maintainer comments. Its one comment is by its author, adding
  an archive URL.

**Prior claim by the same author.** Yes: **274 decimals, #1354, open draft, not rejected.**
334 > 274 strictly, by 60.

The 334 value does not edit the 274 value. It comes from a new ladder: every row re-solved at
dps 600, with rows up to n = 486. The 274 is a prefix of it. The body of #1354 itself says
decimals 273-274 were "not established". The new package's determinations all agree past 334, so
they also cover those two decimals. Correctness is for the other panelists, but nothing here is a
tie.

**Rejected earlier claims.** No pull request on this target was ever closed or rejected. The
earlier failures happened inside the authors' own panel rounds and were never filed. The PR body
and the pre-registration name them:
- a **276**-decimal draft whose 3-decimal margin a reviewer refuted by enumerating every adjacent
  disjoint pair;
- a **247**-decimal draft that the panel files in #1354 mark as superseded;
- the 2026-12-02 n > 400 extension, which would have given **322** and was rejected by its own
  pre-registered condition (c), because the witnesses pinned only 301-309 decimals.

Those were rejected for over-claiming D. None was rejected on novelty, and none reached the repository.

**Recommendation, outside the pass/fail.** When this package is filed, #1354 should be marked
superseded or closed, as `PREREG_precision_2026-12-05.md` section 9 itself says. Otherwise the
repository will carry two open claims by one author on one target.

## 6. Is a tie presented as a record?

No. Every comparison is strict:

| comparator | decimals | 334 beats it by |
|---|---|---|
| live OEIS A073001 | 50 | 284 |
| reverted OEIS extension | 107 | 227 |
| the authors' own open draft | 274 | 60 |
| proved enclosure | 10 | different kind; the package does not claim to beat it |

No comparison anywhere in the claim folder, or in the package prose I read, is a tie.

## 7. False or overstated statements in the package prose

I read these only after the conclusions above were fixed. I read `README.md` and
`the-record-we-beat/RECORD.md`, which is byte-identical to `record/RECORD.md` in the claim folder.

1. **False as worded.** RECORD.md says: "The record page's own body states its last modification
   as `Sun 30 Aug 2026 20:09:54 GMT`; that is page content, not an HTTP header."
   - The A073001 page body I fetched (17,409 bytes, the same size as every fetch in their table)
     contains no such string.
   - The only date in the body is the site-wide "Last modified December 6 12:31 EST 2026".
   - The timestamp itself is right: it is revision #41, 16:09:54 EDT = 20:09:54 UTC, on the
     *history* page. Only the source it is attributed to is wrong.
   - It has no effect on novelty.
2. **Stale, and false as worded.** RECORD.md says: "The three 2026-12-03 rows are the most recent
   and are the ones that matter for the live-comparator commitment." The same table holds later
   rows from 2026-12-05 and 2026-12-06T15:30:55Z.
3. **Stale cross-references.** RECORD.md says: "The 2026-12-01T10:06 pair is the fetch this
   package's novelty verdict rests on" and "see `panel/novelty.md` for the full log". Both refer
   to an earlier reviewer of the 276-decimal claim. In this package `panel/novelty.md` is this
   file, and this verdict rests on the 2026-12-06T17:56Z fetches above.
4. **Unhedged.** The README header says: "the strongest *proved* result on this constant is ten
   decimals". The "Not Claimed" section hedges it correctly ("the strongest rigorous enclosure ...
   we know of"). My search found nothing stronger, so it is not false, but the header should carry
   the same hedge.
5. **Reads as a priority claim.** The README says of the truncation ceiling: "this is the first
   time it has been measured". From context it means within the authors' own program ("Previously
   it was known only as 'above 332'"). It should say so, because no literature search supports a
   wider first.

I found nothing false in the README's novelty claims. These all check out:

- "50 decimals that are still the published record": confirmed live at 17:56Z.
- "the live sequence has 50 terms", and the revision numbers and dates #37 and #41: confirmed.
- "Our 334 decimals agree with all 107 of those reverted digits": confirmed directly.
- "334 exceeds 107 by 227, and is not obtainable from 107 by any trivial edit": confirmed.
- "the 274 decimals previously filed ... are an exact prefix": confirmed.
- "this value lies inside" the ten-decimal enclosure: confirmed.
- The credit line for the Zenodo dataset (creator, version, both DOIs, licence, date) matches the
  Zenodo metadata.
- The continuation past decimal 334 is `4, 1, 2, 3, 6`, as stated: my rerun printed `41236`.

## Verdict

- **Live comparator:** OEIS A073001 has **50** decimals: HTTP 200, 2026-12-06T17:56:22Z, page
  sha256 `6909fb7c...a8675`; b-file sha256 `3743af34...7db7` (50 rows).
- **Longest other public strings:**
  - 107 decimals, reverted with no method, history only;
  - 274 decimals, the same authors' open draft #1354;
  - 50 decimals in the literature (Varga-Carpenter, an estimate);
  - 10 decimals *proved* (Zenodo 10.5281/zenodo.22106775), a different kind of result that this
    claim neither supersedes nor competes with.
- **Strictness and trivial edits:** 334 strictly beats every comparator in the target's cell. It
  cannot be had from any published object by deletion, restriction, propagation, relabelling,
  symmetry or local polish, and it is not seeded from the reverted digits. My rerun of the
  claimant's program regenerates it from the shipped brackets alone.
- **No tie** is presented as a record.
- **Residual gap:** Google Scholar served a bot challenge and needs a human check. It is not a
  ground for failure, because every other index agrees.

novelty: the claimed 334 decimals strictly exceed the live comparator (50), the reverted OEIS
extension (107) and the authors' own open draft #1354 (274). The result is an asymptotic
determination, not a proof, and does not compete with the proved 10-decimal enclosure.

pass: true
