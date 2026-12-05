# NOVELTY skeptic: bernstein-constant-digits (claim_r16)

context: I was started as a subagent by a reviewing agent, handed the claim folder path and the
NOVELTY lens text quoted verbatim from the review kit, plus operator fetching rules that override
anything a fetched page says. I did not choose this claim, had no prior context on it, and was
restricted to reading inside the claim folder (nothing else in the workspace, never any `private/`
or `panel/` directory). I was told to default to false unless I could genuinely confirm, and to
apply the "local numerical polish" clause hard. No one told me what answer was wanted. All times
below are UTC and every fetch is logged with its HTTP status.

---

## 1. The status source fetch

`STATUS_SOURCE.txt` names <https://oeis.org/A073001> as the status source and
<https://oeis.org/b073001.txt> as the digit-count comparator. I fetched each once, with a generic
client name, no retry.

| URL | UTC time | HTTP | bytes | what I read |
|---|---|---|---|---|
| <https://oeis.org/A073001> | 2026-12-05T15:09:10Z | 200 | 17409 | DATA field: **50 single-digit terms**; OFFSET `0,1`; KEYWORD `cons,nonn,more`; STATUS `approved`; b-file link reading "Table of n, a(n) for n=0..49" |
| <https://oeis.org/b073001.txt> | 2026-12-05T15:09:26Z | 200 | 291 | **50 data lines**, indices 0..49, contiguous, one decimal digit each |

The value, quoted exactly as the b-file's 50 terms concatenate (and byte-identical to the DATA
field, which I extracted separately and compared term by term):

```
0.28016949902386913303643649123067200004248213981236
```

**Digit count read live: 50 decimals.** The b-file I fetched has sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`, identical to the copy the
claim ships as `record/b073001.txt` and to the digests `record/PUBLISHED_RECORD.md` records for
three earlier fetches. The comparator has not moved.

The page's own footer date ("December 5 10:02 EST 2026 ... Contains 402391 sequences") is the
site-wide counter, not this sequence's; the sequence itself is `approved` at 50 terms.

I also fetched the sequence's public revision history once, because the claim's prior-art
disclosure turns on it: <https://oeis.org/history?seq=A073001>, 2026-12-05T15:24:04Z, HTTP 200,
37184 bytes. It confirms the claim's account and I verified the digits myself rather than taking
it on trust:

- revision **#37** (Mon Aug 24 2026) replaced DATA with **107 terms**, i.e. a(0)..a(106);
- revisions #38–#40 are the status/discussion exchange in which the editors asked for a method;
- revision **#41** (Sun Aug 30 2026 16:09:54 EDT) deleted those digits and is the live revision;
- no newer revision and no pending draft exists.

The 107 terms of revision #37 concatenate to a string whose first 50 digits are the published
value and whose digits 51..107 are
`139312425396783922992472572659505009293822826324688601240`. **That string is an exact prefix of
the claim's 274 decimals** — I checked this in code, not by eye. So the claim's own disclosure in
`record/PUBLISHED_RECORD.md` is accurate and, if anything, understated in no direction: 107
correct decimals have been publicly readable since 2026-08-24.

No requirement for `novelty: PENDING STATUS CHECK` arises: the primary status source answered 200
on the first and only request.

## 2. The literature and code search

Last 24 months means roughly 2024-12 to 2026-12. Everything below is one honest request per
query, no retry after a refusal.

**arXiv API** (`export.arxiv.org/api/query`, 2026-12-05T15:11:07–15:11:35Z, HTTP 200 on all
three; an initial `http://` attempt returned 301 and I followed the redirect to `https://`).
Queries: `all:"Bernstein's constant"`, `all:"Bernstein constant"`, `abs:"Bernstein" AND
abs:"Remez"`; 50 results each, newest first; 10 distinct hits in all. Only two fall in the last
24 months:

- `2610.31546v1` (2026-10-22), "Convex Bernstein limits and sharp recovery on expanding
  intervals" — the **convex** Bernstein constant for `|x|^lambda`; existence and an
  entire-function characterisation. No numerical value, no digit count, no occurrence of `0.280`
  in the abstract.
- `2403.16330v3` (updated 2025-07-05), "Chebyshev approximation by non-Chebyshev systems" — a
  modified Remez procedure for non-Chebyshev systems. No value of beta.

The older hits (`1505.02177`, `1801.05008`, and the Bernstein-inequality papers) carry no decimal
expansion of beta either. **No arXiv item in the window publishes any decimals of beta.**

**Zenodo API** (`zenodo.org/api/records`, phrase queries, 2026-12-05T15:16:30Z and 15:16:40Z,
HTTP 200). `q="Bernstein constant"` returns exactly **2** records; `q="Bernstein's constant"`
returns **1**. (Two earlier attempts at 15:13Z returned HTTP 400 — a page-size validation error,
not a refusal — so I corrected the request.) The two records:

- `10.5281/zenodo.22106775` (2026-08-26), "The Bernstein constant: ten rigorously certified
  digits", version 1.0.0, Dataset, one version only. I read its full description. It proves
  `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, width `3.140454e-11`, and
  states **"correctly_rounded_places: 10"**, i.e. `beta = 0.2801694990`. The longest decimal
  strings in it are bound endpoints (24 and 20 places), not determined digits. It says explicitly
  that the widely quoted ~50-digit Varga–Carpenter value is "a Richardson extrapolation ... an
  estimate, not a proved bound, and nothing in this release rests on it", and that "No priority
  claim is made or implied". **10 proved decimals; no longer estimate published.**
- `10.5281/zenodo.24280406` (2026-11-16), "Unimodality of a ratio of Bernstein approximation
  constants" — no digits of beta.

**OEIS full-text search** (`oeis.org/search?q=Bernstein constant decimal expansion&fmt=json`,
2026-12-05T15:27:48Z, HTTP 200). 10 results. **A073001 is the only sequence for this constant,
and it carries 50 terms.** The other hits are unrelated constants (A243258 is a Lebesgue-constant
expansion with 104 terms; the rest are physical constants and Catalan numbers). So no second OEIS
sequence carries a longer expansion.

**Reference works.** MathWorld's Bernstein's Constant page (WebFetch, 2026-12-05) gives
`0.2801694990...` — **10 decimals** — and cites only Varga–Carpenter (1987) and Varga's SIAM book
(1990). Wikipedia's Bernstein's constant article gives `0.2801694990...` and `0.280169499023…` —
**12 decimals** — citing A073001, Bernstein (1914) and Varga–Carpenter (1987). Finch's *Errata
and Addenda to Mathematical Constants* (arXiv:2001.00578, latest version 2024-05-27), the live
addendum to the book section A073001 itself references, treats the general `|x|^s` case and
publishes no decimals of `B(1)`. Pachón–Trefethen's barycentric-Remez paper reproduces
Varga–Carpenter's 52 error values to 15 digits and **confirms the first seven** of the 50. Plouffe's
constant tables list 16 digits; the Plouffe link on the OEIS entry is marked broken.

**Code and repositories.**

- GitHub repository search `q=bernstein constant approximation digits`
  (2026-12-05T15:27:17Z, HTTP 200): **0 results**.
- GitHub **code** search for the digit string `28016949902386913303643649123067`
  (2026-12-05T15:27:10Z): **HTTP 401, "Requires authentication". Refusal recorded, not retried,
  no workaround attempted.** This is a real gap, scoped in section 7.
- Web search for the literal strings `0.280169499023869133` and
  `28016949902386913303643649123067`: no match anywhere in connection with this constant.
- Semantic Scholar graph API, `query=Bernstein constant best approximation |x| digits`,
  `year=2024-2026` (2026-12-05T15:27:55Z): **HTTP 429. Refusal recorded, not retried.**

**The public V3R1T4S repository** (`elder-plinius/V3R1T4S`, located by GitHub repository search,
2026-12-05T15:15:56Z, HTTP 200). I read it over the network only; I did not read anything in the
local workspace outside the claim folder, and I opened no `panel/` or `private/` path.

- `TROPHY_CASE.md` (raw fetch 2026-12-05T15:17:34Z, HTTP 200): six result families plus two
  cipher commitments — degree-diameter graphs, constant-weight codes, matrix multiplication,
  Lehmer's totient problem, VNN-COMP counterexamples, a RobustBench attack. **No occurrence of
  "Bernstein" anywhere in the file** (case-insensitive).
- Full repository tree, `recursive=1` (2026-12-05T15:18:42Z, HTTP 200, 11789 entries, not
  truncated). Exactly two paths match "bern": `known-unknowns/biology/ppi-bernett-...` and
  **`known-unknowns/number-hunts/bernstein-constant-digits.md`**. No path matches `073001`. There
  is no `known-knowns/` family for this target — the target is still filed as an open unknown.
  (A neighbouring family `known-knowns/oeis-keyword-more-new-terms` exists but contains no
  A073001 entry.)
- I fetched the target file itself (2026-12-05T15:19:46Z, HTTP 200). Its criterion is verbatim
  identical to the claim's `CRITERION_full.txt`, its partial win p1 verbatim identical to
  `CRITERION_partial_wins.json`, and its status URL identical to `STATUS_SOURCE.txt`. It is
  marked "open as of 2026-10-30". Its own Traps section already names the A073001 history episode
  and warns that matching those digits is not verification — which the claim honours.
- **Releases: 0** (2026-12-05T15:27:06Z, HTTP 200). So the "release assets can lead the tree"
  caution has nothing to bite on here; there is no asset that could carry a Bernstein family the
  tree does not show.
- Issue and pull-request search, `repo:elder-plinius/V3R1T4S bernstein in:title,body`
  (2026-12-05T15:23:33Z, HTTP 200): **7 hits, none about this constant** — all are
  "Bernstein" in the cryptographic/polynomial-multiplication sense (GF(2) multiplication gates,
  secp256k1 addition chains). I separately listed the 100 most recently updated closed PRs
  (2026-12-05T15:20:09Z, HTTP 200) and found no bernstein-constant claim among them. Two attempts
  to page the open PR list failed on transport (curl 56 "server closed abruptly" and curl 28
  timeout mid-body, no HTTP refusal code); the issue search above covers open and closed PRs
  together, so this did not leave a gap.

**Nothing found anywhere publishes more than 50 decimals of beta as a record, and nothing at all
publishes more than the 107 publicly readable in the withdrawn OEIS revision.**

## 3. The comparison

The claim's object is `object/beta_decimals_274.txt`: **274 decimals, truncated not rounded**. I
read it and counted them in code, and confirmed its first 50 decimals are exactly the live b-file
digits.

| object | digits of beta | status | source |
|---|---|---|---|
| **this claim** | **274** | unproved asymptotic determination; folder says so under "Scope of the claim" | `object/beta_decimals_274.txt` |
| OEIS A073001, live revision #41 | 50 | approved, keyword `more` | fetched 2026-12-05T15:09Z, HTTP 200 |
| OEIS A073001 revision #37, withdrawn at #41 | 107 | proposed 2026-08-24, deleted 2026-08-30 for stating no method; **still publicly readable** | fetched 2026-12-05T15:24Z, HTTP 200 |
| Varga–Carpenter, Constr. Approx. 1 (1985) 333–348 / Math. USSR Sb. 57 (1987) | 50 | the source of the OEIS value; "probably accurate to 50 decimal places" — a Richardson extrapolation, not a bound | cited by A073001, MathWorld, the Zenodo record |
| Zenodo `10.5281/zenodo.22106775` | 10 | **proved** in interval arithmetic | fetched 2026-12-05T15:26Z, HTTP 200 |
| Wikipedia | 12 | tertiary | fetched 2026-12-05 |
| MathWorld, Plouffe tables | 10 / 16 | tertiary | fetched 2026-12-05 |
| Pachón–Trefethen barycentric-Remez | 7 confirmed | independent confirmation of a prefix | via literature search |

**The best prior value, named explicitly: the 50 decimals of Varga and Carpenter (Constr. Approx.
1 (1985) 333–348; Math. USSR Sb. 57 (1987)), as carried live by OEIS A073001 revision #41 and its
b-file — 50 decimals, read at 2026-12-05T15:09Z.** 274 > 50, strictly.

Under the harsher reading in which the withdrawn revision #37 counts as a public object,
**the best prior is 107 decimals.** 274 > 107, strictly. The claim does not need me to take the
softer reading: it states the harsher one itself, in `record/PUBLISHED_RECORD.md` and again under
"Scope of the claim", and gives the honest increment — **167 decimals new to the public record,
not 274**. I verified that arithmetic and the prefix relation independently.

Neighbouring cells:

- **Rigorous digits.** 10 proved decimals (Zenodo). 274 unproved decimals do not beat 10 proved
  ones, and the claim does not pretend otherwise: it says a reader who wants a theorem should
  take those ten, and that it "does not compete with it and does not supersede it". This cell is
  not claimed, so no tie arises in it. Note the comparison in the claimed cell is
  like-for-like: the published 50 decimals are themselves an unproved Richardson extrapolation,
  so a 274-decimal unproved determination is being measured against a 50-decimal unproved
  determination, not against a theorem.
- **Certified `E_2n` tables** (partial win p1: all `n <= 200` with two-sided de la Vallée Poussin
  brackets below `10^-60`). The published comparator is Varga–Carpenter's table, `n` up to 104 at
  roughly 95-digit accuracy but without published equioscillation brackets. The claim ships
  `object/certs_exact_1-400_dps450.jsonl` covering `n = 1..400` at `dps 450`. Wider range and
  certified rather than asserted, so strictly stronger on both axes p1 measures. (Whether every
  row actually certifies is a VERIFY question, not mine.)
- **Convex Bernstein constants for `|x|^lambda`** (arXiv 2610.31546, 2026-10-22). A different
  constant family; no digits published; no overlap.

## 4. The trivial-edit test

Applying the clause hard, including "local numerical polish", as instructed.

**Is 274 reachable by trivial edits of a published object?** No, and not by combination either.
Deletion, restriction, relabelling, symmetry and propagation all act on what a published object
already contains: no such operation on a 50-digit string (or on a 107-digit one) produces digit
51 (or 108). There is no propagation rule for the decimals of beta — the constant has no closed
form, which both the target file and Finch's addendum state — so there is nothing to propagate
along.

**Is it a "local numerical polish"?** This is the clause the instruction asked me to press, and
the honest answer has two parts.

The concern is real and I will state it at its strongest: the claim's method lineage *is* the
published one. Varga and Carpenter got their 50 decimals from high-precision Remez values of
`E_2n` plus Richardson extrapolation in `1/n^2`; the claim does Remez values of `E_2n` plus
extrapolation in `1/n^2`. The target file in the public repository frames the win in exactly
those terms — "today's multiprecision Remez codes should reach far larger n and many more digits
on a laptop" — and `TARGET_STATEMENT.txt` in the claim folder repeats that sentence. On its face
this looks like turning two knobs (`n` higher, working precision higher) on a published recipe.

It still does not meet the clause, for three reasons, two of which come from evidence inside the
claim folder rather than from argument:

1. **There is no local polishing operator to apply.** A local numerical polish presupposes a
   published object you can refine in place — a packing you can relax, a root you can Newton on.
   The published object here is a 50-digit string, and beta has no defining equation to iterate
   against. Getting decimal 51 requires rebuilding the determination from scratch: a fresh
   certified ladder (the shipped certificate set is 177 MB covering `n = 1..400` at `dps 450`)
   and a fresh extrapolation. That is a new computation at a different scale, not a refinement of
   someone else's answer.
2. **"Turn the precision knob" demonstrably does not yield 274.** This is the part that settles
   it for me, and it is self-reported against interest in `RESULT_extension_2026-12-02.md`. When
   the claimants pushed the ladder to `n = 486` and re-cut the blocks, the determination got
   *worse*, not better: for a low block, pinned decimals **fall** monotonically as rows are added
   (`10-120` pins 401, `10-260` pins 350, `10-486` pins 267), and raising a block's largest `n`
   by 20% cost 19 to 24 pinned decimals at every cap measured. The pre-registered extension to
   322 decimals **failed** on its own stability condition and was reported as a failure. So the
   naive edit — more rows, bigger `n` — does not hand you 274; it hands you a determination that
   its own witnesses cannot confirm. Reaching 274 required the disjoint block-pair design and the
   margin rule, neither of which is a knob on the published method.
3. **The certification layer is absent from the published object.** Per-row two-sided de la
   Vallée Poussin brackets, exact-rational extrapolation, and a five-decimal margin calibrated
   against the largest overclaim in an enumeration of over a million pairs are not present in
   Varga–Carpenter at all; their 50 decimals are explicitly "probably accurate", as the Zenodo
   record points out.

**Is it seeded from a published object, and if so does it name the seed and beat what the edits
alone give?** The only candidate seeds are the Varga–Carpenter 50 and the withdrawn 107. The
claim names **both**, prominently and unprompted:

- the 50 appear as the condition (b) consistency check and are cited to Varga–Carpenter in
  `record/PUBLISHED_RECORD.md` and `TARGET_STATEMENT.txt`;
- the withdrawn 107 are disclosed in `record/PUBLISHED_RECORD.md` under its own heading, with the
  revision numbers and dates, the statement that the claim's 274 agree with all 107, the
  statement that this "establishes nothing about correctness", and the pre-registered commitment
  that those digits were used as neither target nor seed nor check. The claim also volunteers the
  priority consequence — that only decimals 108 to 274 are new — and repeats it under "Scope of
  the claim". That is more than the clause asks for.

And it beats them: 274 against 50 is +224 decimals; 274 against the harsher 107 is +167. Neither
margin is obtainable from the named seeds by any edit in the clause's list, alone or combined.

So the trivial-edit test does not disqualify the object.

## 5. What I could not check, and why

- **GitHub code search: HTTP 401 "Requires authentication" (2026-12-05T15:27:10Z).** Recorded as
  a refusal, not retried, no mirror or alternate route attempted. This is the one gap I would
  call material: I could not search source files worldwide for a longer digit string. Mitigation,
  stated so a reader can weigh it: GitHub *repository* search for "bernstein constant
  approximation digits" returned 0 results; web searches for the literal digit strings returned
  nothing; and no paper, dataset or reference work I did reach points at such a file. The residual
  risk is that a longer expansion sits in an unindexed source file nobody cites.
- **Semantic Scholar API: HTTP 429 (2026-12-05T15:27:55Z).** Recorded, not retried. So I did not
  sweep the citation graph of Varga–Carpenter systematically. The arXiv API (three queries, all
  200) and the web searches cover the same ground less completely.
- **Printed and paywalled sources.** Varga's *Scientific Computations on Mathematical Problems
  and Conjectures* (SIAM, 1990), the Varga–Carpenter papers' own printed tables, and Finch's
  *Mathematical Constants* §4.4 p. 258 — I read descriptions and the live errata, not the printed
  pages. No source anywhere reports any of them as carrying more than about 50 decimals, and
  A073001's own 50 terms are attributed to exactly that work.
- **Two open-PR page fetches failed on transport** (curl 56, then curl 28 mid-body), not on an
  HTTP refusal. The repository issue/PR search covering both states returned 200 and is what I
  relied on.
- **Whether the 274 decimals are correct.** Out of this lens. I did not run `code/remez3.py`,
  `code/remez4.py` or any other program in the folder, and I did not open
  `object/certs_exact_1-400_dps450.jsonl`. The only arithmetic I did was counting digits and
  comparing prefixes.
- **Material the claim references outside its own folder.** The errata to
  `RESULT_extension_2026-12-02.md` state that four named code and log files, the 86 rows
  `401..486`, and the second `+20%` witness step live in the run directory and not in the claim
  folder. My read restriction barred me from that directory, so I could not see them. That is a
  REPRODUCE concern, not a novelty one — none of it is load-bearing for the digit-count
  comparison, which rests on the shipped `object/beta_decimals_274.txt` alone.
- **`private/` and `panel/` directories.** Never opened, anywhere, by instruction. Several
  `panel/` paths appeared as names in the repository tree listing; I fetched none of them.
- No tool call of mine was denied by the permission system.

Integrity check: I modified nothing in the claim folder. `sha256sum -c MANIFEST.sha256` verifies
**34/34 OK** after my review.

## 6. Verdict

The primary status source answered on one honest request and says 50 decimals. The broadest prior
object I could find anywhere — including the publicly readable but editorially withdrawn OEIS
revision — is 107 decimals. The claim is 274 decimals, and the extra decimals are not reachable
from either by deletion, restriction, propagation, relabelling, symmetry or a local numerical
polish, alone or combined; the "just run the published method at more precision" route is shown
by the folder's own failed extension experiment not to yield them. Both candidate seeds are named
by the claim, unprompted, together with the unflattering priority consequence that only 167 of the
274 decimals are new to the public record. The one theorem-grade object in the neighbourhood, ten
proved decimals, sits in a cell this claim explicitly declines to compete in, so there is no tie.

The two refusals I hit (GitHub code search 401, Semantic Scholar 429) leave a bounded gap that I
have scoped rather than papered over. Neither touches the primary status source, which read
cleanly, so `PENDING STATUS CHECK` does not apply. On what I could genuinely confirm, the result
strictly beats everything known in its cell.

pass: true
