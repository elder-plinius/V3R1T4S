# TABLE.md — the object under measurement, and what it was compared against

## The snapshot (status source)

| field | value |
|---|---|
| URL | https://raw.githubusercontent.com/anadim/AdderBoard/main/verify.py |
| repository page | https://github.com/anadim/AdderBoard |
| fetched at (UTC) | 2026-12-26T03:15:39Z |
| HTTP status | 200 |
| bytes | 4,178 |
| sha256 of the fetched page | 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9 |
| independent re-fetch | 2026-12-26T05:16:11Z, HTTP 200, same sha256 (the NOVELTY skeptic's own request, recorded in `panel/novelty.md`) |

The page is not included here; only this record is. The fetched bytes are shipped in
`object/gate_verify.py` so the checker can run offline, and their sha256 is checked
against the pin above.

## The extracted cells this claim was compared against

Read out of the fetched bytes, not from memory:

* the acceptance predicate — `qualified = accuracy >= 99.0`, the ONLY predicate applied
  to the submission;
* the case list — 10 literal edge cases plus 10,000 random pairs from
  `random.Random(2025)`, i.e. 10,010 invocations over 10,009 distinct inputs;
* the metadata dict (`name`, `author`, `params`, `architecture`, `tricks`) — printed and
  never compared; no architecture check, no parameter-count check, no source inspection.

## What was compared, and what was NOT

The claim is a per-script minimum, and there is NO published table of such minima for
this gate. A fresh-context NOVELTY review (see `panel/novelty.md`) searched the last
24 months of literature and code, this repository's `TROPHY_CASE.md`, its
`known-unknowns/` pages, its open and closed pull requests, the benchmark repository's
issues, pull requests, releases, tags and root tree, and found NO published minimum
passing table size for this gate.

The figure this measurement supersedes — 9,909 distinct entries — is this workspace's
OWN earlier internal record, not a published table. It remains true as a passing table
(a table storing `(0, 0)` is QUALIFIED at 9910/10010); it is simply not minimal. The
minimum is 9,905.
