# PREREG — bernstein-constant-digits

Written 2026-11-26T10:12Z (`date -u`), **before any attack output was scored**. The only code run before this
file existed is `code/dvp_check.py`, and only on the four hand-derived anchor cases in `BRIEF.md`; no Remez
search, no extrapolation and no candidate value for beta had been computed.

`null_test: not needed because the claim is a digit count of a deterministic constant, not a search or a
"beats chance" result: every E_{2n} that enters it carries its own two-sided de la Vallee Poussin certificate
checkable without reference to how the polynomial was found, and the comparison is against a table value (the term
count of OEIS A073001). There is no hypothesis space being searched and no chance baseline to beat.`

## The criterion, verbatim (from `data/criterion_verbatim.txt`)

> Success means a decimal value of beta with D decimals, D >= 60 and STRICTLY GREATER (direction: max) than the
> digit count of OEIS A073001 re-fetched live and of any published value found by a literature search re-run
> immediately before claiming. Conditions: (a) two independent determinations agree on all D decimals (for example
> Richardson or Levin-type extrapolation from two disjoint ranges of n, or two different Remez implementations);
> (b) the first 50 decimals match A073001, or any disagreement is confined to its last few decimals and is
> explained in the write-up and backed by the certified E_{2n} brackets; (c) the digits are stable when the largest
> n used is increased by at least 20%. Each E_{2n} used must be certified to the working precision by an
> equioscillation (de la Vallee Poussin) bracket.

Partial win p1, verbatim:

> A table of E_{2n}(|x|) for all n <= 200, each with a certified two-sided de la Vallee Poussin bracket of relative
> width below 10^-60, posted with the alternation points and coefficients so that every row can be rechecked
> independently.

## What will judge it

**The quantity.** beta = lim_{n->inf} 2n E_{2n}(|x|), with E_{2n}(|x|) = E_n(sqrt t) on [0,1] under t = x^2.
Indexing is fixed here and will not be reinterpreted later: the limit is taken over **even** degrees 2n in x,
equivalently degree n in t, and the factor is **2n** (the degree in x), not n. Anchor that pins it:
E_1(sqrt t) = 1/8 exactly, so 2n E_{2n} = 1/4 at n = 1.

**The checker.** `code/dvp_check.py` as it stands at this timestamp, plus the certified-extremum upper bound
described as angle 3 in `BRIEF.md` if it is implemented. Any change to the checker after results are seen is a
new timestamped file and will be reported as such.

**The certificate for each row.** For each n used, a bracket [L_n, U_n] with
L_n <= E_n(sqrt t) <= U_n, where L_n is the de la Vallee Poussin minimum over a strictly alternating point set
and U_n is a rigorous upper bound on sup |e| in Arb. A row counts only if its alternation is established strictly
(no ball containing zero).

## Thresholds, committed now

These are the bank's own requirements and nothing stricter (the operator's standing rule: fair, not strictest).

- **p1 is met** when the table covers every n <= 200 and every row has relative bracket width
  (U_n - L_n) / L_n < 1e-60.
- **Full success is met** when D >= 60 decimals of beta are produced, D strictly exceeds the A073001 term count
  re-fetched immediately before claiming (50 at this writing, `data/b073001.txt`, sha256 3743af34dd4e5dec), and:
  - (a) two determinations from **disjoint** n ranges agree on all D decimals. Disjoint is defined here, before
    seeing results, as two ranges with no shared n: a low block and a high block, each of at least 20 values.
  - (b) the first 50 decimals match A073001, or any disagreement is confined to its last few decimals, explained,
    and backed by the certified brackets.
  - (c) the digits are unchanged when the largest n used grows by at least 20%.
- **A row whose bracket does not meet 1e-60 is not used for beta**, and is reported as a row that failed to
  certify rather than quietly dropped.

## Stopping rules, committed now

- If the certified brackets cannot reach 1e-60 for n up to 200 within the budget, the honest outcome is p1
  **not met**, reported with the best width achieved and the n at which it broke down. No widening of the
  threshold, and no substituting an uncertified E_n.
- If the extrapolation cannot recover decimals 40-50 from n-ranges that exclude the information needed to fit
  them, no decimal beyond 50 will be claimed, whatever the apparent agreement. Reproducing known digits is the
  precondition for claiming new ones.
- The reverted A073001 digits a(50)-a(106) will not be used as a target, a seed or a check, and agreement with
  them will not be offered as evidence.

## Live-comparator commitment

A073001 is an actively contested comparator: someone proposed an extension in August 2026 and it was reverted. Per
the 2026-11-26 correction in `LOG.md`, the binding bar is this target's own criterion re-evaluated at review time.
So: the term count will be re-fetched immediately before any claim and recorded with its UTC time and sha256, and
if the b-file has grown, the claim is measured against the new count. Separately, and for the reason recorded in
that correction, **no extension will be submitted to OEIS while a claim of ours on this target is unresolved** —
publishing our own value into our own comparator is the mistake the 83a pull request is being held to avoid.
