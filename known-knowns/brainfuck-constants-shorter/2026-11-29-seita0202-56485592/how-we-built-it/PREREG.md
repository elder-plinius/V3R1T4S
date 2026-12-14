# Pre-Registration (`PREREG.md`)

Frozen UTC: 2026-11-29T11:14:49Z
Target id: `brainfuck-constants-shorter`

## Verbatim success criterion (from bank/targets.json)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

Verbatim partial wins:
- `nonwrap-2cell-improvement`: Improve any non-wrapping entry for n in 128..255.
- `exhaustive-optimality`: An exhaustive search certificate (enumeration log + checker) proving the listed wrapping program is optimal for all n up to some length L (e.g. all programs of length <= 14), publishing optimality for a range of n.
- `over-255`: A shorter program for one of the listed constants above 255.

## Exact checker and measurement protocol

- Reference checker: `runs/2026-11-29-1112/checker.py` (sha256 `22383630556e84f71c919d50b377bc282c548c8859dc61e64c36647ab7bddba0`), self-tested `SELF_TEST: PASS`.
- Instruction count = `len(code)` over alphabet `+-<>[]` only (no I/O, no comments).
- Every candidate program emitted by any lens must pass `checker.py` independently with `step_limit = 10_000_000` (and for unbounded `over-255` candidates, an explicit unbounded-cell non-wrapping checker enforcing `tape[i] >= 0` and `ptr >= 0` at every step).
- For any exhaustive optimality certificate up to length `L`:
  1. The canonical pruning rules must first pass an exact differential test against an unpruned $6^L$ brute-force enumerator for `L = 1..9` with 0 discrepancies across all `n in 0..255` in both wrapping and non-wrapping modes.
  2. Every loop execution that hits the fast step limit (`1,000,000` steps) must be re-audited with cycle detection and a `10,000,000`-step cap, and the exact count of unresolved step-cap aborts must be logged. An exhaustive claim is unconditional only if unresolved aborts = 0 (otherwise the exact conditional step bound `<= S` is stated explicitly).

## Live-table gate (PENDING TABLE CHECK)

- Because the live `https://esolangs.org/wiki/Brainfuck_constants` page could not be fetched in the sandbox (`HTTP_CODE:000` at `2026-11-29T11:13:42Z`), live-table comparison is `PENDING TABLE CHECK`.
- Therefore, no claim comparing against the esolangs.org table may be promoted to `CONFIRMED_SOLUTION` or `CONFIRMED_PARTIAL` in this run; at most `PROMISING` (or `progress` / `negative`) may be recorded until a live fetch completes.

## Null test

null_test: not needed because every candidate program is an explicit Brainfuck string verified deterministically by the reference interpreter for exact halting output, no left-of-origin move, and instruction count, and exhaustive optimality certificates are deterministic enumerations rather than statistical or search-over-noise claims.
