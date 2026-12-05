# NOVELTY skeptic: bernstein-constant-digits (run 2026-11-26-1000)

context: subagent (Claude Code Agent tool, fresh context, saw only claim/)

Reviewer role: NOVELTY (kit/RUN.md step 6). Read: everything under `claim/` and the public kit repo
(`TROPHY_CASE.md`, `known-knowns/`, `known-unknowns/number-hunts/bernstein-constant-digits.md`,
`bank/targets.json`). Not read: `report.md`, `NOTES.md`, `scout.md`, `BRIEF.md`, `PREREG.md`, `result/`,
`attempts/`, `logs/`, `private/`. No permission prompt was denied. No outward action taken.

This verdict covers novelty only, meaning whether the claimed digit count strictly beats everything
published. It does not check whether the 247 decimals are correct. The certificate rows, the bracket
checks and the extrapolation belong to the other two panel members, and this pass does not stand in
for theirs.

## 1. Status source: fetched once each, curl with an explicit agent, no retries

| URL | UTC time | HTTP | bytes | sha256 of body |
|---|---|---|---|---|
| https://oeis.org/A073001 | 2026-12-01T00:43:01Z | 200 | 17409 | `9da6dccb8294208c18762e58655fc98b90d7e12439a359bb285d0d283d364329` |
| https://oeis.org/b073001.txt (redirected to https://oeis.org/A073001/b073001.txt) | 2026-12-01T00:43:01Z | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` |
| https://oeis.org/search?q=id:A073001&fmt=text | 2026-12-01T00:43:20Z | 200 | 2197 | `9f8a8a4a75d950cb1f233ee208b4df36db64117b40bb0f04e12e47523ce3aaa8` |
| https://oeis.org/history?seq=A073001 | 2026-12-01T00:43:19Z | 200 | 37193 | `9bab1f164ae3d10d24a87058335be5c8001c4e970b76132f5b694d85e12e3e10` |
| https://oeis.org/history?seq=A073001&start=10 | 2026-12-01T00:43:45Z | 200 | 22808 | `6f64f619775a656b888cf20d13ebc081749ccbb5e033d1348823e62ba5a7c2bd` |

**The published value and its digit count.** The live b-file has 50 terms with contiguous indices
0..49. Its header reads "b-file synthesized from sequence entry". The live b-file is byte-identical to
the claim's `record/b073001.txt`: the sha256 is the same.

- OFFSET is `0,1` (from the live `%O` line). The constant is below 1, so a(0)=2 is the first decimal
  digit.
- Published value: `0.28016949902386913303643649123067200004248213981236`.
- Digit count: **50 decimals**.
- The live HTML DATA field (`<div class=seqdata>`) also shows 50 terms. The fmt=text `%S`+`%T` lines
  show 50 terms.
- KEYWORD is `cons,nonn,more`. `%I A073001 #41 Aug 30 2026 16:09:54` (EDT), which is 20:09:54 UTC.
- Comparator: **50**.

**A small error in the claim folder, which does not change the comparator.** `STATUS_SOURCE.txt` and
`PUBLISHED_RECORD.md` say the rendered page's *DATA* literal shows only 46 decimals. That is wrong. The
live DATA field shows all 50. The 46-decimal string is the EXAMPLE line,
`0.2801694990238691330364364912306720000424821398...`. The bar is 50 either way.

## 2. History item: the proposed extension, as the live history page shows it

The live revision history (https://oeis.org/history?seq=A073001) shows the following:

- **#37** by Ankith Burki, Mon Aug 24 2026 21:22:26 EDT. It inserts (`<ins>`) DATA terms a(50)..a(106),
  making 107 digits in all. It adds the EXTENSIONS line "a(50)-a(106) from Ankith Burki, Aug 24 2026"
  and changes STATUS from approved to editing.
  - #38 (Aug 24) moves it to proposed.
  - #39: Andrew Howroyd sends it back to editing with the comment "I don't think so. How were these
    numbers calculated?" He also calls it a "rogue AI that is just making up numbers" and points to
    the OEIS AI policy.
  - Joerg Arndt, Aug 25: "How did you compute this constant to such a great precision?"
  - The submitter's reply is about an unrelated cyclotomic sequence and gives no method.
- **#40** by Ankith Burki, Aug 30 2026 14:55:41 EDT, sets STATUS to proposed. The discussion reads
  "Ankith Burki: Please close this" (16:01) and "Michel Marcus: reverting" (16:09).
- **#41** by Michel Marcus, Sun Aug 30 2026 16:09:54 EDT. It deletes (`<del>`) a(50)..a(106), the
  `changed` keyword and the EXTENSIONS line. STATUS goes from proposed to approved.

Current state: **reverted.** The live entry is #41 with 50 terms. No newer revision or pending draft
(#42 or later) exists. The older-changes page (#22 to #31, 2021 to 2024) shows no DATA change at all.
The only DATA edits in the entry's history are #37 and its revert, #41.

I compared that history with the claim by computer, reading the claimed value from
`object/beta_decimals_247.txt` (sha256 `67eae417...eeb2`, matching `certificates.sha256`):

- The claim's first 50 decimals equal the live b-file.
- All 107 decimals of the reverted #37 extension equal the claim's first 107 decimals.

Under the kit's rule, this agreement is **not** evidence that the claim is correct. Those digits were
unexplained and the editors reverted them. It does matter for priority:

- Decimals 51 to 107 were publicly visible in the OEIS history from 2026-08-24, before this run began
  on 2026-11-26. The claim cannot be first to show those digits. It discloses the extension in
  `PUBLISHED_RECORD.md` and states the digits were not used as a target, seed or check. I found nothing
  that contradicts that statement. I cannot test it from `claim/` alone.
- The reverted string has **107** decimals. The claim's **247** strictly exceeds it, so even if the
  reverted proposal were counted as published, the claim still beats it, by 140 decimals.

## 3. Literature and code search, last 24 months (2024-12-01 to 2026-12-01)

The table lists each source and the most decimals of beta it gives. Fetches 2026-12-01 00:47Z to
00:55Z, UTC.

| Source | Result |
|---|---|
| arXiv API: `all:"Bernstein's constant"`, `all:"Bernstein constant"`, `abs:Bernstein AND abs:"best approximation" AND abs:"\|x\|"`, `all:Varga AND all:Carpenter`, `abs:"best uniform approximation" AND abs:"absolute value"`. All HTTP 200, 00:47:21Z to 00:47:37Z. (My first attempt used http:// without -L and got 301 redirects with no body. I re-issued to https; this was a redirect, not a refusal.) | In-window hits: 2610.31546 (convex Bernstein constant for \|x\|^lambda, a different quantity, no digits), 2607.02669 (Gorbachev, weighted limit theorem, no value of beta), 2607.22664 (equiripple sqrt(1+t^2), not beta), 2603.15617 (HorizonMath paper, see below). None gives beta beyond 50 decimals. |
| HorizonMath benchmark, GitHub `ewang26/HorizonMath`: `numerics/bernstein_constant.py` (one commit, 2026-03-11) and `data/problems_full.json`. The repo has no releases. | Exactly 50 decimals, copied from Varga-Carpenter / A073001. |
| Zenodo API: `"Bernstein's constant"`, `"Bernstein constant"`, `A073001`, `"0.2801694990"`. All HTTP 200, 00:49:59Z to 00:50:08Z. (A first batch returned 400 because I sent an invalid page size of 50; I re-sent with 25. That was my own malformed request, not a refusal.) | Record 22106775 (H. Yang, 2026-08-26), "ten rigorously certified digits": an enclosure that certifies 10 places, with endpoints printed to 24 decimals. Record 24280406 (H. Wu, 2026-11-16): the PDF was fetched once (HTTP 200, 278759 bytes, sha256 `1704885b...39e3`) and contains no value of beta. |
| GitHub `SeverinVisionary/bernstein-constant-certificate` (no releases). `LITERATURE.md` and `NOTE.md` checked. | At most 39 decimals, all inside rigorous-enclosure discussion. Nothing beyond 50. |
| numberdb.org/T503 (HTTP 200, 2026-12-01T00:54:20Z, 33742 bytes, sha256 `ede206bf...5e52`) and numberdb-data issue #207 (closed). | 50 decimals, a transcription of Varga-Carpenter. |
| MathWorld BernsteinsConstant (HTTP 200, 00:54:31Z) and Wikipedia (HTTP 200, 00:54:33Z). | 10 and 12 decimals. |
| Finch, "Errata and Addenda" arXiv 2001.00578v4 (2024-05-27, outside the window but checked). | No digits for beta. |
| GitHub code search: the 26-digit prefix, the 22-digit prefix, `0.28016949902386`, `bernstein_constant`. Hits include chebfun/ATAP chap25.m, JclMath.pas, natural_constants, Zeta numbers.h, mXparser, Computator.NET, SciNim, HorizonMath. | All 20 to 50 decimals; ATAP has 26. |
| GitHub code search plus web search for digit strings past decimal 50. Reverted-extension digits: `13931242539678392299`, `393124253967...`, and the 53-digit prefix. The claim's own decimals 101-130, 108-135 and 151-180. | No hits anywhere. |
| Web search, eight queries: digit strings, "hundreds of digits", "decimal places" 2025/2026, A073001 extension, MathOverflow, HorizonMath, the extension's submitter. | Nothing beyond 50 decimals except the reverted OEIS history item in section 2. |
| GitHub repo search: "bernstein constant", "bernstein-constant", "bernstein's constant", "A073001". | Only SeverinVisionary/bernstein-constant-certificate, which certifies 10 places. |

The **convex** Bernstein constant (arXiv 2610.31546, 1505.02177) is a different quantity and was not
counted.

## 4. This repo (elder-plinius/V3R1T4S)

- Upstream `main` is at `a5bee793` (2026-11-29T20:08:31Z), the same commit as the local kit checkout.
- `TROPHY_CASE.md` on upstream main (100 lines) has no Bernstein or A073001 entry.
- `known-knowns/` has 74 folders upstream and none is about this target. Locally, a grep for
  Bernstein/A073001 finds only unrelated D. J. Bernstein and digit-coincidence hits in `object/` files.
- Pull requests, all states (`gh pr list --state all`, 1250 PRs: 572 open, 401 closed, 277 merged). I
  searched for "bernstein", "A073001", "073001", "bernstein-constant-digits", "Varga Carpenter",
  "2801694990", "Bernstein's constant" and "Remez", and grepped every PR title and head branch. The
  only hits are #1292, #825, #1265, #874, #664, #658, #1071 and #597. Their bodies mention
  D. J. Bernstein, Bernstein simplex expansions or a "Bernstein lemma", or the number 0.073001. None
  concerns this constant.
- Issues, all states (`gh issue list --state all`, 57 issues): no hit.
- None of the 1823 upstream refs (`git ls-remote`) has "bernstein" or "073001" in its name.
- The repo has no releases.
- No one else has filed a claim, or had one closed, on `bernstein-constant-digits`.

## 5. Trivial-edit test

These are the published objects in this cell:

- the Varga-Carpenter value (50 decimals; OEIS, numberdb, HorizonMath)
- the reverted OEIS proposal (107 decimals)
- the rigorous enclosure (10 places)
- shorter copies of the same value elsewhere

Whether the claimed 247-decimal value could come from one of them by a trivial edit:

- **Deletion or restriction** of any of these yields at most 107 decimals.
- **Relabelling or symmetry** has no meaning for a decimal expansion. A change of offset shifts digits
  but adds none, and the claim uses the correct offset 0 convention.
- **Propagation rule** does not apply: no published closed form or recurrence produces further digits.
  "No closed form is known."
- **Local numerical polish** does not apply either. There is no published equation whose root is beta
  to refine. Decimals 108 to 247 require new best-approximation computations and extrapolation, and
  the claim supplies 400 new bracket rows for that.

The claim does not present itself as seeded from a published object. It names the one object it could
be suspected of drawing on, the reverted extension, and disclaims using it. Even if it had been seeded
from that extension, trivial edits of it reach only 107 decimals, and 247 is more.

**Not a trivial edit of any published object.**

## 6. Comparison and verdict

- Live published bar (OEIS A073001, re-fetched 2026-12-01T00:43:01Z): **50** decimals.
- Best other value found by the literature, code and repo search: **50** decimals (HorizonMath,
  numberdb T503).
- Publicly visible but reverted and unexplained: **107** decimals (OEIS history #37, reverted in #41).
- Claimed: **247** decimals.
  - The first 50 match the live b-file.
  - The claim's D is at least 60 and strictly greater than 50, and also strictly greater than 107.
  - This is not a tie.

On novelty the claim strictly beats everything I could find. Two limits on that finding:

1. Decimals 51 to 107 have prior public appearance in the reverted OEIS proposal. That is a priority
   footnote the write-up should keep. It is not a bar the claim fails.
2. This pass says nothing about whether the 247 decimals are correct. The extra 140 decimals count as a
   record only if the correctness skeptics confirm them.

pass: true
