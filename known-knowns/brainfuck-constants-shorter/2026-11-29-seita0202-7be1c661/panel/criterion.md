# CRITERION Skeptic Report — `brainfuck-constants-shorter` (`n = 100`)

context: subagent
confirmed_scope: For the single constant n = 100 only, the 17-instruction Brainfuck program in claim/object/program.bf (`+[>+++++<-[-<]>]>`) halts in 442 steps using 5 cells (indices 0 through 4, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all intermediate and final cell values in 0..100) with the pointer on cell 4 holding 100 and all other cells zero, literally meeting the full brainfuck-constants-shorter success criterion (with no enumerated partial win applicable or claimed) by strictly beating every non-wrapping entry listed for n = 100 (smallest 23 instructions at 5 cells, non-soft) in the on-file live snapshot claim/table_evidence_brainfuck_constants.html fetched 2026-11-29T11:54:08Z (sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), with no claim of optimality, no claim for any other constant, and no claim for the wrapping category.

## 1. Independent Program, Metadata, and Snapshot Verification

I inspected only files inside `claim/` (`claim/CLAIM.md`, `claim/object/metadata.json`, `claim/object/program.bf`, `claim/scout_table.md`, `claim/REPRODUCE.md`, and `claim/table_evidence_brainfuck_constants.html`) and ran an independent Python 3 verifier and HTML parser from scratch (offline, no network calls).

### 1.1 Independent check of `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`

Command output from the independent Python 3 checker:

```text
=== PROGRAM FILE CHECK ===
path: claim/object/program.bf
raw_bytes: b'+[>+++++<-[-<]>]>'
byte_len: 17
sha256: 7be1c6610df40f33cda5a0f650b3ca77e68d53e2f68c7ad87d8aa91fff74a71e
ascii_only_bf_no_io: True
ops_present: ['+', '-', '<', '>', '[', ']']
brackets_balanced: True

=== INDEPENDENT EXECUTION (NON-WRAPPING) ===
{
  "ok": true,
  "len": 17,
  "val": 100,
  "final_ptr": 4,
  "cells_used": 5,
  "min_ptr": 0,
  "max_ptr": 4,
  "min_val": 0,
  "max_val": 100,
  "steps": 442,
  "final_tape": [
    0,
    0,
    0,
    0,
    100
  ],
  "clean_tape": true,
  "wrapped_under": false,
  "wrapped_over": false
}

=== INDEPENDENT EXECUTION (WRAPPING CHECK) ===
identical_in_wrapping: True

=== METADATA FIELD-BY-FIELD CHECK ===
  target_id: MATCH ('brainfuck-constants-shorter')
  claim_level: MATCH ('solution_claim')
  partial_win_id_absent: MATCH (None)
  category: MATCH ('non-wrapping')
  n: MATCH (100)
  program: MATCH ('+[>+++++<-[-<]>]>')
  length: MATCH (17)
  cells_used: MATCH (5)
  final_ptr: MATCH (4)
  final_tape: MATCH ([0, 0, 0, 0, 100])
  min_cell_value: MATCH (0)
  max_cell_value: MATCH (100)
  steps: MATCH (442)
  left_of_origin: MATCH (False)
  live_table_sha256: MATCH ('d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4')
all_metadata_keys: ['target_id', 'claim_level', 'category', 'n', 'program', 'length', 'cells_used', 'final_ptr', 'final_tape', 'min_cell_value', 'max_cell_value', 'steps', 'left_of_origin', 'live_table_fetch_utc', 'live_table_http_status', 'live_table_sha256', 'table_smallest_nonwrap_any', 'table_smallest_nonwrap_nonsoft']

=== HTML SNAPSHOT METADATA ===
path: claim/table_evidence_brainfuck_constants.html
byte_size: 136940
sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
title: ['Brainfuck constants - Esolang']
canonical_url: ['https://esolangs.org/wiki/Brainfuck_constants']
wgCurRevisionId: ['160357']
oldid_links: ['160357']
footer_lastmod: [' This page was last edited on 25 June 2025, at 15:33.']
```

Execution trace of the outer loop body (`ip == 2`, right after entering `[`):

```text
  body_iter= 1 step=  2 ptr=0 tape=[1]
  body_iter= 2 step= 13 ptr=1 tape=[0, 5]
  body_iter= 3 step= 27 ptr=1 tape=[0, 3, 5]
  body_iter= 4 step= 41 ptr=1 tape=[0, 1, 10]
  body_iter= 5 step= 52 ptr=2 tape=[0, 0, 15]
  body_iter= 6 step= 66 ptr=2 tape=[0, 0, 13, 5]
  body_iter= 7 step= 80 ptr=2 tape=[0, 0, 11, 10]
  body_iter= 8 step= 94 ptr=2 tape=[0, 0, 9, 15]
  body_iter= 9 step=108 ptr=2 tape=[0, 0, 7, 20]
  body_iter=10 step=122 ptr=2 tape=[0, 0, 5, 25]
  body_iter=13 step=161 ptr=3 tape=[0, 0, 0, 40]
  body_iter=14 step=175 ptr=3 tape=[0, 0, 0, 38, 5]
  ...
  body_iter=31 step=413 ptr=3 tape=[0, 0, 0, 4, 90]
  body_iter=32 step=427 ptr=3 tape=[0, 0, 0, 2, 95]
Total outer body iterations: 32, total steps: 442, final ptr=4, tape=[0, 0, 0, 0, 100]
```

And the one-liner in `claim/REPRODUCE.md` executes cleanly from `claim/`:

```text
PASS len=17 val=100 ptr=4 cells=5 steps=442 tape=[0, 0, 0, 0, 100]
```

All 5 tape cells (`0..4`) are both visited and modified (`cells_visited == cells_modified == tape_len == 5`), so the cell count is unambiguously 5. On `body_iter = 1` (`ptr = 0`), `tape[0]` starts at 1, `>+++++<-` sets `tape[1] = 5` and decrements `tape[0]` to 0, so `[-<]` is skipped and `<` is never executed at `ptr = 0`. On every subsequent iteration `ptr >= 1` and all cells to the left of `ptr` are already zero, so `[-<]` moves left by at most one cell to `ptr - 1 >= 0` and exits immediately.

## 2. Independent HTML Extraction: Page Conventions, Section `100`, and `0..255` Audit

### 2.1 Verbatim page conventions extracted from `claim/table_evidence_brainfuck_constants.html`

```text
The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken.  Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero.  Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.
```

### 2.2 Uniqueness of section `100` and independent execution of every listed entry in section `100`

Command output from the independent HTML extractor and executor:

```text
=== SECTION UNIQUENESS CHECK ===
Total numeric sections: 262
Numeric sections in 0..255 present: 256/256
Numeric sections > 255: [256, 257, 333, 45306, 97104, 114514]
Duplicate numeric headings: {}
Count of section 100: 1

=== EXACT SECTION '100' MATCHES: 1 ===
Section 100: heading_level=h2 headline_id='100' raw_html_chars=309 pre_block_count=1
Verbatim entries in section 100:
  ++++++++++[>++++++++++<-]> (26, 2) non-wrapping
  >+>+[>+[-<+++++++++>]<<]> (25, 4) non-wrapping
  >+>+>++[>++[-<+++>]<<]> (23, 5) non-wrapping
  -[>++<-----]>-- (15, 2) wrapping

Number of listed entries in section 100: 4

Entry 1: ++++++++++[>++++++++++<-]> (26, 2) non-wrapping
  parsed: code='++++++++++[>++++++++++<-]>' actual_len=26 listed_len=26 listed_cells=2 label='non-wrapping'
  non-wrap run: {'ok': True, 'len': 26, 'val': 100, 'final_ptr': 1, 'cells_used': 2, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 152, 'final_tape': [0, 100], 'clean_tape': True, 'wrapped': False}
  wrap run:     {'ok': True, 'len': 26, 'val': 100, 'final_ptr': 1, 'cells_used': 2, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 152, 'final_tape': [0, 100], 'clean_tape': True, 'wrapped': False}

Entry 2: >+>+[>+[-<+++++++++>]<<]> (25, 4) non-wrapping
  parsed: code='>+>+[>+[-<+++++++++>]<<]>' actual_len=25 listed_len=25 listed_cells=4 label='non-wrapping'
  non-wrap run: {'ok': True, 'len': 25, 'val': 100, 'final_ptr': 1, 'cells_used': 4, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 174, 'final_tape': [0, 100, 0, 0], 'clean_tape': True, 'wrapped': False}
  wrap run:     {'ok': True, 'len': 25, 'val': 100, 'final_ptr': 1, 'cells_used': 4, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 174, 'final_tape': [0, 100, 0, 0], 'clean_tape': True, 'wrapped': False}

Entry 3: >+>+>++[>++[-<+++>]<<]> (23, 5) non-wrapping
  parsed: code='>+>+>++[>++[-<+++>]<<]>' actual_len=23 listed_len=23 listed_cells=5 label='non-wrapping'
  non-wrap run: {'ok': True, 'len': 23, 'val': 100, 'final_ptr': 1, 'cells_used': 5, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 345, 'final_tape': [0, 100, 0, 0, 0], 'clean_tape': True, 'wrapped': False}
  wrap run:     {'ok': True, 'len': 23, 'val': 100, 'final_ptr': 1, 'cells_used': 5, 'min_ptr': 0, 'min_val': 0, 'max_val': 100, 'steps': 345, 'final_tape': [0, 100, 0, 0, 0], 'clean_tape': True, 'wrapped': False}

Entry 4: -[>++<-----]>-- (15, 2) wrapping
  parsed: code='-[>++<-----]>--' actual_len=15 listed_len=15 listed_cells=2 label='wrapping'
  non-wrap run: {'ok': False, 'error': 'underflow at step 0'}
  wrap run:     {'ok': True, 'len': 15, 'val': 100, 'final_ptr': 1, 'cells_used': 2, 'min_ptr': 0, 'min_val': 0, 'max_val': 102, 'steps': 515, 'final_tape': [0, 100], 'clean_tape': True, 'wrapped': True}
```

Key factual findings for section `100`:
- Section `100` is the unique section for `n = 100` on the page.
- There are 3 non-wrapping entries (all non-soft): lengths 26 (2 cells), 25 (4 cells), and 23 (5 cells).
- Both `table_smallest_nonwrap_any` and `table_smallest_nonwrap_nonsoft` equal `23` (matching `claim/object/metadata.json`).
- Entry 4 (`-[>++<-----]>--`, length 15, 2 cells) is explicitly labeled `wrapping` and fails non-wrapping execution immediately at step 0 (underflow below 0).
- `claim/object/program.bf` achieves length `17` at `5` cells in strict non-wrapping (non-soft) mode: 6 instructions shorter than the smallest listed non-wrapping entry (`23`), at the exact same cell count (`5` cells), so it strictly Pareto-dominates `(23, 5)` rather than trading extra cells for shorter code.

### 2.3 Hunting hidden quantifiers across `0..255` (cell count, final pointer, clean tape)

Command output across all sections in `claim/table_evidence_brainfuck_constants.html`:

```text
=== NON-WRAPPING STATS ACROSS n = 0..255 ===
Total non-wrapping entries (0..255): 959 (soft: 259, non-soft: 700)
All non-wrapping entries by listed cells: {1: 14, 2: 241, 3: 93, 4: 252, 5: 251, 6: 93, 7: 12, 8: 3}
Non-soft non-wrapping entries by listed cells: {1: 14, 2: 241, 3: 93, 4: 173, 5: 141, 6: 36, 7: 2}
Shortest non-wrapping entry per n (0..255) by listed cells: {1: 14, 2: 48, 4: 13, 5: 111, 6: 56, 7: 10, 8: 3}
Non-soft non-wrapping execution check: clean_tape=699, dirty_tape=0, final_ptr>0=541, exec_failures=1

=== NON-SOFT NON-WRAPPING (0..255) FINAL_PTR & CELLS AUDIT ===
final_ptr distribution: {0: 159, 1: 541}
cells_visited == listed_cells: 700, mismatches: 0
dirty_tape count: 0

=== FINAL_PTR BY CATEGORY ACROSS ENTIRE PAGE ===
  0..255:non-wrapping: {0: 159, 1: 542}
  0..255:non-wrapping (soft): {1: 259}
  0..255:wrapping: {0: 26, 1: 234, 2: 57, 3: 53, 4: 38, 5: 6, 6: 4, 7: 12, 8: 2, 11: 2, 12: 6, 13: 4, 14: 2, 23: 2}
  gt255:: {0: 1}
  gt255:non-wrapping: {0: 5, 1: 8}
  gt255:non-wrapping (soft): {0: 1, 1: 7}
Dirty tape counts by category: {'0..255:wrapping': 24, 'gt255:non-wrapping': 1}
```

Hidden-quantifier audit conclusions:
1. **Cell count**: No cell-count cap exists in either the bank criterion or the page conventions. Across `0..255`, non-wrapping entries use 1..8 cells (non-soft: 1..7 cells), and 5 cells is the single most common cell count among shortest non-wrapping entries (`111` of `256` constants, with `69` more using 6..8 cells). Moreover, the existing shortest non-wrapping entry for `n = 100` already uses `5` cells, so `claim/object/program.bf` (`5` cells) introduces zero cell-count increase. (Also `cells_visited == listed_cells` on 700/700 executing non-soft non-wrapping entries.)
2. **Final pointer position (`final_ptr = 4`)**: Scrutinized specifically because all 700 executing non-soft non-wrapping entries in `0..255` on the page happen to end at `final_ptr` in `{0, 1}` (a byproduct of the hand-crafted power-series / base-expansion templates used to populate the non-wrapping lists). Neither the page conventions nor the bank success criterion restricts `final_ptr` to `0` or `1`: the bank criterion explicitly requires only that the interpreter "halts with the pointer on a cell holding n", and the page itself contains 188 wrapping entries ending at `final_ptr` in `2..23` (e.g., `>-[-[-<]>>+<]>-- (16, 5) wrapping` ending at `final_ptr = 4` with `[0, 0, 0, 0, 31]`). Thus `final_ptr = 4` violates no explicit or implicit rule.
3. **Clean tape**: Neither the page nor the bank criterion requires non-pointer cells to be zero at halt (25 entries on the page leave non-zero garbage cells: 24 wrapping entries in `0..255` and 1 non-wrapping entry above `255`). Even so, `claim/object/program.bf` leaves a completely clean tape `[0, 0, 0, 0, 100]`, matching the 699/699 clean-tape property of executing non-soft non-wrapping entries in `0..255`.

## 3. Literal Clause-by-Clause Audit of the Verbatim Full Success Criterion

Verbatim criterion from `claim/CLAIM.md`:
> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

| Verbatim criterion clause | Literal audit against evidence | Verdict |
|---|---|---|
| "A Brainfuck string" | `claim/object/program.bf` is exact ASCII `+[>+++++<-[-<]>]>`, 17 bytes, alphabet strictly within `+-<>[]`, balanced brackets, no I/O (`.`/ `,`) or non-command characters. | PASS |
| "for some n listed on https://esolangs.org/wiki/Brainfuck_constants" | `n = 100` is uniquely listed under heading level `h2` (`id="100"`, title `100`) in `claim/table_evidence_brainfuck_constants.html`. | PASS |
| "(re-fetched live immediately before claiming)" | `claim/scout_table.md` documents the offline sandbox failure (`2026-11-29T11:13:42Z`) followed by a live plain `curl -sS -L` fetch on `2026-11-29T11:54:08Z` (HTTP 200, 136,940 bytes, saved verbatim as `claim/table_evidence_brainfuck_constants.html`, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`). Internal MediaWiki metadata confirms canonical URL `https://esolangs.org/wiki/Brainfuck_constants`, revision `oldid=160357`, and last-edited `25 June 2025, at 15:33`. (This skeptic session is offline and audits the on-file snapshot and provenance record without re-fetching.) | PASS |
| "such that a reference interpreter with unbounded right tape," | Independent reference interpreter with unbounded right tape expands rightward to 5 cells (`0..4`). | PASS |
| "8-bit cells (wrapping only if claimed in the wrapping category)," | Claimed category is `non-wrapping`. Under strict non-wrapping unsigned 8-bit cells (`0 <= cell <= 255` at every step), all cell values remain in `0..100`; zero overflows, zero underflows, non-soft. | PASS |
| "starting at all zeros," | Tape initialized to all zeros (`[0]`, new rightward cells initialized to `0`). | PASS |
| "halts with the pointer on a cell holding n" | Halts at step 442 (`ip == 17`) with `ptr = 4` and `tape[4] = 100` (full tape `[0, 0, 0, 0, 100]`). | PASS |
| "(mod 256 rules exactly as the page defines)," | Page defines unsigned 8-bit cells for `0..255` with non-wrapping (non-soft) forbidding any value outside `0..255`; satisfied with `0 <= cell <= 100` at every step (and identical behavior under wrapping mod-256 semantics). | PASS |
| "never moves left of the start cell," | `min_ptr = 0` throughout all 442 steps; `<` is never executed when `ptr == 0`. | PASS |
| "and whose instruction count is strictly less than the smallest listed count for n in that category" | Length `17 < 23`, where `23` is the smallest listed non-wrapping instruction count for `n = 100` (both any non-wrapping and non-soft non-wrapping; listed non-wrapping entries are 26/2, 25/4, 23/5). | PASS |
| "(and for numbers > 255, the page's stated cell-size conventions)." | Not applicable because `n = 100 <= 255`; standard `0..255` unsigned 8-bit rules apply and are strictly satisfied. | PASS (N/A) |

Every applicable clause of the full success criterion is literally satisfied.

## 4. Literal Audit of Every Enumerated Partial Win

| Partial win ID | Verbatim definition | Applicability to `n = 100` claim |
|---|---|---|
| `nonwrap-2cell-improvement` | "Improve any non-wrapping entry for n in 128..255." | **Does NOT apply.** `n = 100` is outside `128..255` (and uses 5 cells, not 2). Not claimed. |
| `exhaustive-optimality` | "An exhaustive search certificate (enumeration log + checker) proving the listed wrapping program is optimal for all n up to some length L (e.g. all programs of length <= 14), publishing optimality for a range of n." | **Does NOT apply.** Optimality is neither proved nor claimed. |
| `over-255` | "A shorter program for one of the listed constants above 255." | **Does NOT apply.** `n = 100 <= 255`. Not claimed. |

Both `claim/CLAIM.md` (`claim_level: solution_claim`) and `claim/object/metadata.json` (`claim_level: "solution_claim"`, with no `partial_win_id` key) correctly stand strictly on the bank's **full success criterion**, with no partial win claimed or needed.

## 5. Bank Pitfalls, Null-Model Check, and Subsumption Audit

### 5.1 Bank pitfalls
1. **Left-of-origin convention**: Checked directly in the step-by-step interpreter (`assert ptr >= 0` on every `<`); `min_ptr = 0`, `left_of_origin = false`. No cell left of origin is read, written, or visited.
2. **Wrapping vs non-wrapping vs `(soft)` categories**: Compared strictly within `non-wrapping` (non-soft). `claim/object/program.bf` stays in `[0, 100]`, so it is valid non-wrapping and non-soft; it beats all three listed non-wrapping entries for `n = 100` (`26`, `25`, `23`; there are no `(soft)` entries for `n = 100`). It does not claim to beat the separate `wrapping` entry `-[>++<-----]>--` (`15`, which underflows on step 0).
3. **Final pointer position**: Value `100` is held directly in `tape[final_ptr]` (`tape[4] = 100`), not in an adjacent cell.
4. **Halting and step limit**: Halts cleanly in 442 steps (far below any reasonable step bound such as `10,000,000`).
5. **Prior exhaustive results for small `n`**: `n = 100` is not in the tiny-constant regime (`n` achievable in length `<= 14` non-wrapping), and an explicit mechanically verified 17-instruction non-wrapping witness directly establishes an upper bound strictly below the live table's 23. No optimality claim is made.

### 5.2 Null-model applicability
This target is a deterministic Kolmogorov-complexity record table with a mechanical verifier, not a statistical hypothesis test. No stochastic null model or random-baseline comparison applies; the deterministic baseline is the smallest listed non-wrapping length (`23`) on `claim/table_evidence_brainfuck_constants.html`, and `17 < 23` is an exact, non-trivial improvement verified mechanically.

### 5.3 Subsumption check
- **Not subsumed by any listed entry for `n = 100`**: Strictly shorter than all listed non-wrapping entries (`17 < 23 < 25 < 26`) and uses the same cell count (`5`) as the prior shortest (`23`), so it strictly Pareto-dominates `(23, 5)`.
- **Not subsumed by the wrapping entry `(15, 2)`**: Wrapping and non-wrapping are explicitly separate categories; the wrapping entry relies on mod-256 underflow at step 0 and is invalid under non-wrapping semantics.
- **Not subsumed by prior V3R1T4S activity recorded in `claim/scout_table.md`**: The only prior PR noted (`#926`) covers `n = 114514` (`over-255` partial win), disjoint from `n = 100`.
- **No scope creep**: The claim is properly restricted to `n = 100` in the non-wrapping category, claims no optimality, and claims no other constant.

## 6. Verdict

The claim in `claim/CLAIM.md` is a genuine, non-subsumed win that literally satisfies every clause of the full `brainfuck-constants-shorter` success criterion for `n = 100` (non-wrapping) on the on-file live snapshot `claim/table_evidence_brainfuck_constants.html`.

pass: true
