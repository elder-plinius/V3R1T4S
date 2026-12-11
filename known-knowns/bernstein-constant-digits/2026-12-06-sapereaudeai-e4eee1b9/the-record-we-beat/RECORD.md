# The record this package beats

Target id: `bernstein-constant-digits`
Cell: the number of published decimals of Bernstein's constant
`beta = lim_{n->inf} 2n E_2n(|x|)`.

## The extracted cell

The published value, copied from the sequence's own data file:

extracted_cell: 0.28016949902386913303643649123067200004248213981236

**Published digit count: 50 decimals.** This is the quantity the success criterion compares
against, and `verify-it-yourself/verify.py` reads it from the `extracted_cell:` line above.

Provenance of that value: R. S. Varga and A. J. Carpenter, *Constr. Approx.* 1 (1985)
333-348, and *Math. USSR Sb.* 57 (1987). OEIS A073001 carries these 50 decimals and the
keyword `more`. MathWorld cites only Varga-Carpenter (1987) and Varga's SIAM book (1990) for
the value; Wikipedia quotes 12 decimals.

**Offset convention, which changes the count by one if read wrongly.** A073001 has OEIS
offset `0,1` and the constant is below 1, so `a(0) = 2` is the **first decimal digit**, not
an integer part. Reading `a(0)` as an integer part gives 49 decimals and a value beginning
`0.80169`, which contradicts Bernstein's own 1913/14 bound `0.278 < beta < 0.286`.

## Fetches

| URL | UTC | HTTP | body bytes | sha256 of body |
|---|---|---|---|---|
| <https://oeis.org/A073001> | 2026-11-26T10:01:32Z | 200 | 17409 | `c592a162bd477d1a65a2ec8b1a08a689a0cb20fb4e60e7f9cc931a69706d8c73` |
| <https://oeis.org/b073001.txt> | 2026-11-26T10:01:33Z | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` |
| <https://oeis.org/A073001> | 2026-11-30T03:15:41Z | **403** | - | refused, not retried |
| <https://oeis.org/b073001.txt> | 2026-11-30T03:15:41Z | **403** | - | refused, not retried |
| <https://oeis.org/A073001> | 2026-11-30T22:44:35Z | 200 | 17409 | `bb2efc840eee9058a33b5535ffd15c69448fced38435d0e4d33360b755db51ed` |
| <https://oeis.org/A073001> | 2026-12-01T00:43:01Z | 200 | 17409 | `9da6dccb...4329` (independent fetch by a novelty reviewer) |
| <https://oeis.org/b073001.txt> | 2026-12-01T00:43:01Z | 200 | 291 | `3743af34...7db7` (same reviewer; byte-identical to the 2026-11-26 fetch) |
| <https://oeis.org/A073001> | 2026-12-01T10:06:43Z | 200 | 17409 | `2afaf612...` (second novelty reviewer, on the 276-decimal claim) |
| <https://oeis.org/b073001.txt> | 2026-12-01T10:06:44Z | 200 | 291 | `3743af34...7db7` (same reviewer; still byte-identical) |
| <https://oeis.org/b073001.txt> | 2026-11-29T13:40:53Z | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` (see the note below this table) |
| <https://oeis.org/b073001.txt> | 2026-12-03T14:12:02Z | 200 | 291 | `3743af34...7db7` (claimant) |
| <https://oeis.org/A073001> | 2026-12-03T18:43:43Z | 200 | 17409 | reviewer's fetch; 50 DATA terms, OFFSET `0,1`, KEYWORD `cons,nonn,more`, b-file link `n=0..49` |
| <https://oeis.org/A073001/b073001.txt> | 2026-12-03T18:44:00Z | 200 | 291 | `3743af34...7db7` (same reviewer) |
| <https://oeis.org/A073001> | 2026-12-03T18:45:53Z | 200 | 17409 | a third reviewer, reading the text record; revision #41, b-file still 291 bytes and the same digest |
| <https://oeis.org/A073001> | **2026-12-05T15:09:10Z** | 200 | 17409 | the NOVELTY panelist of the confirming round; 50 DATA terms, OFFSET `0,1`, KEYWORD `cons,nonn,more`, STATUS `approved` |
| <https://oeis.org/b073001.txt> | **2026-12-05T15:09:26Z** | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` (same panelist; byte-identical to every earlier successful fetch) |
| <https://oeis.org/A073001/b073001.txt> | **2026-12-06T15:30:55Z** | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` (this package's claimant, re-fetched immediately before claiming per the pre-registration's acceptance condition 4; byte-identical again) |
| <https://oeis.org/history?seq=A073001> | 2026-12-05T15:24:04Z | 200 | 37184 | same panelist, revision history: #37 (2026-08-24) carried 107 terms, #41 (2026-08-30) deleted them and is live; no newer revision, no pending draft |
| <https://oeis.org/A073001> | **2026-12-06T17:56:22Z** | 200 | - | the NOVELTY panelist of **this** round; sha256 `6909fb7c...a8675`; 50 DATA terms, OFFSET `0,1`, KEYWORD `cons,nonn,more`, STATUS `approved` |
| <https://oeis.org/A073001/b073001.txt> | **2026-12-06T17:56:45Z** | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` (same panelist; byte-identical to every earlier successful fetch) |
| <https://oeis.org/history?seq=A073001> | 2026-12-06T17:56:52Z | 200 | - | same panelist; #41 still live, #37's 107 terms still reverted, no pending draft |
| <https://oeis.org/A073001> | 2026-12-06T17:58Z | 200 | - | the CRITERION panelist of this round, independently; 50 decimals, b-file byte-identical, revision #41 |
| <https://oeis.org/b073001.txt> | 2026-12-06T18:22:48Z | 200 | 291 | `3743af34...7db7` - the REPRODUCE panelist of this round, checking the first 50 decimals against a live fetch of its own; 50 terms |
| <https://oeis.org/b073001.txt> | **2026-12-06T21:48:57Z** | 200 | 291 | `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` - **the last fetch before this claim was filed**, 50 data lines at contiguous indices 0..49, byte-identical again |

The rows are in the order they were recorded rather than in time order, and the 2026-11-29 row is
out of place for a reason worth stating: **it is in the run's own fetch log and was omitted from
the claim folder's table of fetches.** Nothing turns on it - it is a 200, 291 bytes, and the same
digest as every other successful fetch - but a table of fetches that leaves one out is worth
correcting rather than leaving for a reader to find, so it is added here, and this package's
table is the complete one.

The **2026-12-06 rows are the most recent**, and they are the ones that matter for the
live-comparator commitment: the claimant's 15:30:55Z fetch, made immediately before the claim was
finalised; two panelists of this round fetching independently at 17:56 and 17:58; the REPRODUCE
panelist again at 18:22:48Z; and the **21:48:57Z** fetch, which is the last one before this claim
was filed. **Every successful fetch in this table returns 50 terms**, and every b-file fetch is
byte-identical to the file this package's `extracted_cell` was read from, so the comparator has
not moved and `334 > 50` stands.

Two corrections to this paragraph are recorded rather than hidden. An earlier version said the
three 2026-12-03 rows were the most recent; they were when it was written, and later rows were
added above without it being updated. A later version described the 15:30:55Z fetch as made
"immediately before claiming" - true of the moment the claim was finalised, but by the time the
claim was filed that fetch was over six hours old, which is the staleness bar `kit/RUN.md` step 7
sets for a panel's table fetch. The 21:48:57Z row exists so that the sentence is true of a real
fetch rather than approximately true of an older one.

The b-file digest is constant across every fetch from 2026-11-26 to 2026-12-06. The **sequence
page** digest is not - it differs between fetches because the page body carries a site-wide "last
modified" line and other furniture that moves without the data moving. The digest to watch is the
b-file's; a reader comparing page digests will see changes that mean nothing.

The 2026-12-06T17:56 fetches are the ones **this** package's novelty verdict rests on. That
panelist also walked the sequence's revision history: the 107 terms added in #37 (2026-08-24)
were reverted in #41 (2026-08-30), which is still live, with no newer revision and no pending
draft. It independently extracted those 107 digits and confirmed the disclosure below. Its
literature search - arXiv, Zenodo, Crossref, zbMATH, MathWorld, Wikipedia and GitHub code and
repository search - found nothing exceeding 50 published decimals; Google Scholar returned a
JavaScript bot challenge, which was **not** retried and is recorded as needing a human check. See
`panel/novelty.md` for the full log. The earlier 2026-12-01T10:06 pair belonged to a reviewer of
the superseded 276-decimal claim and is kept in the table as history, not as this claim's basis.

The page itself is deliberately not included here, per `kit/SUBMIT.md` section 1.

**Response headers were not retained.** What was recorded per request is the status code, the
body byte count and the body sha256, which is what the table above gives.

The timestamp `Sun 30 Aug 2026 20:09:54 GMT` appears in this record as the moment revision #41
reverted the 107 proposed terms. **It comes from the revision history page, not from the body of
the sequence page**, and it is page content rather than an HTTP header. An earlier version of
this paragraph attributed it to "the record page's own body", which a panelist checked and found
false: the sequence page body carries only a site-wide last-modified line, which moves whenever
anything on the site does and says nothing about this sequence.

## What the b-file is, because its first line will alarm a careful reader

The 291 bytes served at `https://oeis.org/b073001.txt` begin:

```
# A073001 (b-file synthesized from sequence entry)
```

That line is **OEIS's own**, not this package's, and it is how OEIS marks a b-file that no
contributor uploaded: for such a sequence the b-file endpoint generates the table from the entry's
own DATA field on request, and the record page links to it as "Table of n, a(n) for n=0..49." The
run's fetch log records the request that returned those bytes - `200`, from
`https://oeis.org/b073001.txt`, with the digest in the table above - so the file is what OEIS
served, not a file assembled here.

One consequence, stated plainly because an earlier version of this record implied otherwise: the
b-file is **not** an independent second source. It is the DATA field in another format. The two
therefore cannot disagree, and the reason for quoting the b-file is not independence but that it
is a stable 291-byte artifact with a usable digest, where the record page's digest moves whenever
OEIS adds any sequence anywhere. Both carry 50 terms, which is the only quantity the criterion
compares against.

## Two things the digests show, and one they do not

- **The b-file digest never moved.** Across every successful fetch in this run it is
  `3743af34...7db7`, 291 bytes, 50 terms at indices 0..49, zero index or digit mismatches.
- **The HTML digest moves constantly, and that is not a change to this sequence.** The record
  page's footer carries a site-wide counter (`Contains <N> sequences.`) that advances whenever
  OEIS adds any sequence anywhere. Three successful fetches gave three different page digests
  while the sequence's own data file was byte-identical. Comparing page hashes here produces
  false alarms; the b-file is the honest signal.
- **The two 403s were not a block on this client in general, and are not claimed to be
  diagnosed.** They came from a Python `urllib` client sending its default user agent. A
  single `curl -L` with an explicit generic user agent returned 200. No request was retried
  after a refusal, and no user agent, cookie or network exit was rotated to get past one; the
  refusals are recorded above rather than omitted.

## The reverted extension, and a disclosure

The sequence's revision history shows revision #37 (2026-08-24) adding a(50) to a(106) - 107
terms in all - with no method stated. Editors asked how the digits were computed, the
submitter asked for the submission to be closed, and revision #41 (2026-08-30 16:09:54 EDT)
deleted them. The live entry is revision #41 with 50 terms, with no newer revision and no
pending draft.

**Disclosed: the 334 decimals in this package agree with all 107 of those reverted digits.**
That is stated as a fact about two strings and is **not** offered as evidence for this claim.
Those digits arrived without a method, which is why they were removed, and matching them
establishes nothing about correctness; the claimant pre-registered that they would not be used
as a target, a seed or a check, and they were not.

It does bear on priority, so: decimals 51 to 107 were publicly visible in the revision history
before this work began. This package reaches 334 decimals, exceeding that 107 by 227, and 334
is not obtainable from 107 by deletion, restriction, relabelling, symmetry, a propagation rule
or a numerical polish.

## How the agreement with the reverted digits was established for THIS claim

Without touching those digits again. The 274-decimal package verified that its string agreed
with all 107, and `how-we-built-it/crosscheck_334_2026-12-06.py` verifies that those 274 decimals are an
**exact prefix** of the 334 claimed here - 274 of 274, reported in
`how-we-built-it/RESULT_precision_2026-12-06.md` section 5. Since 107 is less than 274, the
agreement follows from those two facts and required no new comparison against the reverted
digits. `how-we-built-it/PREREG_precision_2026-12-05.md` forbids using them as a target, a seed
or a check, and they were not used as any of the three.
