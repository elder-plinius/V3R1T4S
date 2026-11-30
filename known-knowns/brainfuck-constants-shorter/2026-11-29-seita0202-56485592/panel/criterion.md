# CRITERION Skeptic Audit (`n = 183`)

context: subagent
role: CRITERION
target_id: brainfuck-constants-shorter
claim_constant: 183
category: non-wrapping
confirmed_scope: For the single constant n = 183 only, claim/object/program.bf (+[->++++[>+<<]>-]>) executes 18 Brainfuck instructions in 1083 steps across 7 cells (cells 0 through 6, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all cell values in 0 through 183), halting with the pointer on cell 5 holding 183 and a non-zero residue of 34 in cell 6 (which neither the bank criterion nor the esolangs.org page conventions prohibit), strictly beating every non-wrapping entry listed for n = 183 (smallest overall 24 (soft) at 5 cells, smallest non-soft 26 at 4 cells) in claim/table_evidence_brainfuck_constants.html fetched 2026-11-29T11:54:08Z (sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), thereby satisfying the literal full success criterion and the verbatim prose of nonwrap-2cell-improvement while using 7 cells rather than 2, with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

---

## 1. File Integrity & Independent Interpreter Verification

### 1.1 Checksums and Byte Counts

Executed `sha256sum` and `wc -c` directly on `claim/object/program.bf` and `claim/table_evidence_brainfuck_constants.html`:

```text
claim/CLAIM.md
claim/REPRODUCE.md
claim/object/metadata.json
claim/object/program.bf
claim/scout_table.md
claim/table_evidence_brainfuck_constants.html
5648559268388552985a88dac4c24f7165bfa1b3078d524a83e4f2d49ae0c37f  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136958 total
```

- `claim/object/program.bf` is exactly 18 bytes (`+[->++++[>+<<]>-]>`, no trailing newline, pure `+-<>[]`, balanced brackets, sha256 `5648559268388552985a88dac4c24f7165bfa1b3078d524a83e4f2d49ae0c37f`).
- `claim/table_evidence_brainfuck_constants.html` is exactly 136,940 bytes, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, matching `claim/CLAIM.md`, `claim/object/metadata.json`, and `claim/scout_table.md`.

### 1.2 Independent Execution & Metric Audit

Two independent Python Brainfuck interpreters (an array-based jump-table interpreter supporting `strict8`, `unbounded`, and `wrap8` modes, plus a dict-based dynamic-bracket-scan interpreter) were run on `claim/object/program.bf`:

```text
=== CLAIM PROGRAM VERIFICATION ===
Raw repr: '+[->++++[>+<<]>-]>' bytes: 18
strict8  : {'halted': True, 'len': 18, 'val': 183, 'ptr': 5, 'cells_span': 7, 'cells_len': 7, 'cells_modified': 7, 'min_ptr': 0, 'max_ptr': 6, 'min_val': 0, 'max_val': 183, 'steps': 1083, 'tape': [0, 0, 0, 0, 0, 183, 34], 'nonzero_cells': {5: 183, 6: 34}, 'residue_cells': {6: 34}, 'left_violation': False}
unbounded: {'halted': True, 'len': 18, 'val': 183, 'ptr': 5, 'cells_span': 7, 'cells_len': 7, 'cells_modified': 7, 'min_ptr': 0, 'max_ptr': 6, 'min_val': 0, 'max_val': 183, 'steps': 1083, 'tape': [0, 0, 0, 0, 0, 183, 34], 'nonzero_cells': {5: 183, 6: 34}, 'residue_cells': {6: 34}, 'left_violation': False}
wrap8    : {'halted': True, 'len': 18, 'val': 183, 'ptr': 5, 'cells_span': 7, 'cells_len': 7, 'cells_modified': 7, 'min_ptr': 0, 'max_ptr': 6, 'min_val': 0, 'max_val': 183, 'steps': 1083, 'tape': [0, 0, 0, 0, 0, 183, 34], 'nonzero_cells': {5: 183, 6: 34}, 'residue_cells': {6: 34}, 'left_violation': False}
ALL THREE MODES IDENTICAL!

DICT-INTERP: len=18 val=183 ptr=5 span=[0..6] (7 cells) val_range=[0..183] steps=1083 tape=[0, 0, 0, 0, 0, 183, 34]
```

Every metric in `claim/object/metadata.json` and `claim/CLAIM.md` was verified field-by-field:

```text
=== METADATA EXACT COMPARISON ===
  program                         : meta='+[->++++[>+<<]>-]>' | independent='+[->++++[>+<<]>-]>' | match=True
  length                          : meta=18 | independent=18 | match=True
  n / val                         : meta=183 | independent=183 | match=True
  cells_used                      : meta=7 | independent=7 | match=True
  final_ptr                       : meta=5 | independent=5 | match=True
  final_tape                      : meta=[0, 0, 0, 0, 0, 183, 34] | independent=[0, 0, 0, 0, 0, 183, 34] | match=True
  min_cell_value                  : meta=0 | independent=0 | match=True
  max_cell_value                  : meta=183 | independent=183 | match=True
  steps                           : meta=1083 | independent=1083 | match=True
  left_of_origin                  : meta=False | independent=False | match=True
  live_table_sha256               : meta='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4' | independent='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4' | match=True
  table_smallest_nonwrap_any      : meta=24 | independent=24 | match=True
  table_smallest_nonwrap_nonsoft  : meta=26 | independent=26 | match=True
ALL METADATA FIELDS MATCH: True
```

All 13 checked metadata fields match our independent execution with zero discrepancies.

---

## 2. Independent Audit of `claim/table_evidence_brainfuck_constants.html`

### 2.1 Page Metadata & Verbatim Page Conventions

Extracted directly from `claim/table_evidence_brainfuck_constants.html`:

```text
=== PAGE METADATA ===
<title>(.*?)</title> => Brainfuck constants - Esolang
"wgRevisionId":\s*(\d+) => 160357
"wgCurRevisionId":\s*(\d+) => 160357
id="footer-info-lastmod"[^>]*>(.*?)</li> => This page was last edited on 25 June 2025, at 15:33.
```

Verbatim conventions from the page lead paragraph:

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

No additional constraints appear in the `Editing this page` section or in inline notes within sections `0..255` (confirmed: 0 non-`<pre>` prose notes across all 256 sections `0..255`). Critically, the page conventions **do not** require zeroing auxiliary/residue cells at halt, **do not** restrict the final pointer to cell 0 or cell 1, and **do not** cap the number of cells used to the right of cell 0.

### 2.2 Verbatim Section `183` and Independent Execution of Every Listed Entry

Exact text extracted from `<h2 id="183">` in `claim/table_evidence_brainfuck_constants.html`:

```text
183
+++++[>+++++<-]>+[<+++++++>-]<+ (31, 2) non-wrapping
+++[->[->+++<]>[-<+++>]<++<]>+ (30, 3) non-wrapping
>+>++[>+++[-<+++++++>]<<]> (26, 4) non-wrapping
>-->+>+[>+[-<+++++>]<<]> (24, 5) non-wrapping (soft)
-[>-<-------]> (14, 2) wrapping
```

Independent execution of every listed entry in section `183`:

```text
=== SECTION 183 LISTED ENTRIES EXECUTION ===
Line: +++++[>+++++<-]>+[<+++++++>-]<+ (31, 2) non-wrapping
  parsed: len=31 (listed 31), cells_span=2 (listed 2), tag='non-wrapping'
  exec(strict8): val=183, ptr=0, steps=342, min_val=0, max_val=183, tape=[183, 0], residue={}
Line: +++[->[->+++<]>[-<+++>]<++<]>+ (30, 3) non-wrapping
  parsed: len=30 (listed 30), cells_span=3 (listed 3), tag='non-wrapping'
  exec(strict8): val=183, ptr=1, steps=652, min_val=0, max_val=183, tape=[0, 183, 0], residue={}
Line: >+>++[>+++[-<+++++++>]<<]> (26, 4) non-wrapping
  parsed: len=26 (listed 26), cells_span=4 (listed 4), tag='non-wrapping'
  exec(strict8): val=183, ptr=1, steps=342, min_val=0, max_val=183, tape=[0, 183, 0, 0], residue={}
Line: >-->+>+[>+[-<+++++>]<<]> (24, 5) non-wrapping (soft)
  parsed: len=24 (listed 24), cells_span=5 (listed 5), tag='non-wrapping (soft)'
  exec(unbounded): val=183, ptr=1, steps=432, min_val=-2, max_val=183, tape=[0, 183, 0, 0, 0], residue={}
  exec(strict8): halted=False, reason=underflow
Line: -[>-<-------]> (14, 2) wrapping
  parsed: len=14 (listed 14), cells_span=2 (listed 2), tag='wrapping'
  exec(wrap8): val=183, ptr=1, steps=806, min_val=0, max_val=255, tape=[0, 183], residue={}
  exec(strict8): halted=False, reason=underflow
```

Summary for `n = 183`:
- Smallest listed non-wrapping entry (any, including `(soft)`): **24** instructions (5 cells, underflows to `-2`, fails strict 8-bit). `claim/object/program.bf` beats it by **6 instructions** (18 vs 24).
- Smallest listed strict non-wrapping entry (non-soft): **26** instructions (4 cells). `claim/object/program.bf` beats it by **8 instructions** (18 vs 26).
- Smallest listed wrapping entry: **14** instructions (2 cells). Different category; `claim/object/program.bf` does **not** beat wrapping (`18 > 14`) and does **not** claim wrapping.

### 2.3 Page-Wide Audit Across `0..255` and `128..255` (Cell Counts, Pointer Positions, and Residue Cells)

All 256 sections (`0..255`) were parsed with 0 unparsed lines (1,408 total entries: 960 non-wrapping + 448 wrapping; note one `n = 255` entry `>+>++>+[->+++[-<++++>]<<]>- (27, 5) non-wrapping` hits intermediate value `256` and overflows strict 8-bit, yielding 959 strictly executing under their tagged mode + 1 mislabeled soft entry = 960 total non-wrapping entries).

```text
=== SUMMARY STATS ===

[0-255:nonwrap_all] total=959 (+1 n=255 overflow at 5 cells -> 960 total)
  listed cell-count dist: {1: 15, 2: 241, 3: 93, 4: 252, 5: 250, 6: 93, 7: 12, 8: 3}
  ptr==0: 159, ptr>0: 800, ptr==last: 112, ptr<last: 847
  zero_residue: 959, has_residue: 0 (left: 0, right: 0)

[0-255:nonwrap_strict] total=700 (+1 n=255 overflow at 5 cells -> 701 total)
  listed cell-count dist: {1: 15, 2: 241, 3: 93, 4: 173, 5: 140, 6: 36, 7: 2}
  ptr==0: 159, ptr>0: 541, ptr==last: 112, ptr<last: 588
  zero_residue: 700, has_residue: 0 (left: 0, right: 0)

[0-255:nonwrap_soft] total=259
  listed cell-count dist: {4: 79, 5: 110, 6: 57, 7: 10, 8: 3}
  ptr==0: 0, ptr>0: 259, ptr==last: 0, ptr<last: 259
  zero_residue: 259, has_residue: 0 (left: 0, right: 0)

[0-255:wrapping] total=448
  listed cell-count dist: {1: 24, 2: 208, 3: 47, 4: 79, 5: 44, 6: 10, 7: 2, 8: 14, 9: 2, 10: 2, 12: 2, 14: 2, 15: 10, 24: 2}
  ptr==0: 26, ptr>0: 422, ptr==last: 347, ptr<last: 101
  zero_residue: 424, has_residue: 24 (left: 14, right: 12)

[128-255:nonwrap_all] total=664 (+1 n=255 overflow -> 665 total)
  listed cell-count dist: {2: 128, 3: 91, 4: 170, 5: 182, 6: 83, 7: 8, 8: 2}
  ptr==0: 127, ptr>0: 537, ptr==last: 1, ptr<last: 663
  zero_residue: 664, has_residue: 0 (left: 0, right: 0)

[128-255:nonwrap_strict] total=474 (+1 n=255 overflow -> 475 total)
  listed cell-count dist: {2: 128, 3: 91, 4: 118, 5: 101, 6: 34, 7: 2}
  ptr==0: 127, ptr>0: 347, ptr==last: 1, ptr<last: 473
  zero_residue: 474, has_residue: 0 (left: 0, right: 0)

[128-255:nonwrap_soft] total=190
  listed cell-count dist: {4: 52, 5: 81, 6: 49, 7: 6, 8: 2}
  ptr==0: 0, ptr>0: 190, ptr==last: 0, ptr<last: 190
  zero_residue: 190, has_residue: 0 (left: 0, right: 0)

=== CELL COUNT OF SHORTEST NON-WRAPPING ENTRY PER n ===
0..255 (all non-wrap):      {1: 15, 2: 48, 4: 13, 5: 111, 6: 56, 7: 10, 8: 3}
128..255 (all non-wrap):    {5: 72, 6: 48, 7: 6, 8: 2}
128..255 (strict non-soft): {4: 14, 5: 80, 6: 32, 7: 2}

=== PTR DISTRIBUTION ===
non-wrapping 0..255  : {0: 159, 1: 801}
non-wrapping 128..255: {0: 127, 1: 538}
wrapping     0..255  : {0: 26, 1: 234, 2: 57, 3: 53, 4: 38, 5: 6, 6: 4, 7: 12, 8: 2, 11: 2, 12: 6, 13: 4, 14: 2, 23: 2}
wrapping     128..255: {0: 25, 1: 126, 2: 29, 3: 26, 4: 19, 5: 3, 6: 2, 7: 6, 8: 1, 11: 1, 12: 3, 13: 2, 14: 1, 23: 1}
```

Key empirical findings from the page-wide audit:

1. **Cell counts in `128..255` non-wrapping**:
   - **Zero** of the 128 constants in `128..255` have their shortest non-wrapping entry at 2 cells (all 128 shortest non-wrapping entries use 5–8 cells; all 128 shortest strict non-soft entries use 4–7 cells).
   - Strict non-wrapping entries on the page already use up to 7 cells (`n = 202`: `(25, 7) non-wrapping`; `n = 245`: `(26, 7) non-wrapping`), and `(soft)` non-wrapping entries use up to 8 cells (`n = 127, 221, 252`). Thus, 7 cells is well within the page's own non-wrapping cell counts.
2. **Residue cells and final pointer position (CRITICAL AUDIT)**:
   - `claim/object/program.bf` halts at `ptr = 5` with `tape = [0, 0, 0, 0, 0, 183, 34]`, leaving non-zero residue `cell 6 = 34` to the right of `ptr`.
   - **Rule check**: Neither the bank success criterion nor the esolangs.org page conventions prohibit non-zero residue cells at halt or require halting on cell 0 or cell 1. The bank criterion explicitly states *"halts with the pointer on a cell holding n"* ("a cell", not cell 0) and imposes only the left-of-start constraint (*"never moves left of the start cell"*). The esolangs.org page explicitly states only *"none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location"*.
   - **Page precedent**: **24 listed entries** on `Brainfuck_constants` (in `0..255` wrapping) leave non-zero residue cells at halt — 14 with residue left of `ptr`, 12 with residue right of `ptr` — and wrapping `ptr` ranges from `0` to `23`. Concrete page entries exhibiting the exact same right-of-pointer residue pattern as `program.bf` include:
     * `n = 115`: `+[->->-[<]>--]> (15, 5) wrapping` -> `ptr = 3`, `tape = [0, 0, 0, 115, 200]`, `residue = {4: 200}`
     * `n = 116`: `+[->->-[-<]>-]> (15, 5) wrapping` -> `ptr = 3`, `tape = [0, 0, 0, 116, 30]`, `residue = {4: 30}`
     * `n = 140`: `-[+>+>+[+<]>+]> (15, 5) wrapping` -> `ptr = 3`, `tape = [0, 0, 0, 140, 226]`, `residue = {4: 226}`
     * `n = 141`: `-[+>+>+[<]>++]> (15, 5) wrapping` -> `ptr = 3`, `tape = [0, 0, 0, 141, 56]`, `residue = {4: 56}`
     * `n = 135`: `>-[>-[<]>+>-]< (14, 15) wrapping` -> `ptr = 12`, `tape = [0, ..., 135, 0, 145]`, `residue = {14: 145}`
   - **Skeptical caveat transparently noted**: Across the 960 currently listed `non-wrapping` entries in `0..255` (and all listed `Over 255` entries), **0 of 960** leave non-zero residue cells and all 960 halt at `ptr in {0, 1}` (because existing non-wrapping entries were constructed from Horner/factoring/power-series loop templates that drain every scratch cell to 0). By contrast, automated search on the wrapping side already introduced residue-leaving and `ptr > 1` records, and the wiki accepted them under the page's single shared convention. Because neither the wiki rules nor the bank criterion distinguishes residue rules between wrapping and non-wrapping, `cell 6 = 34` and `ptr = 5` do **not** violate any stated criterion or page convention; however, this empirical contrast is recorded explicitly in `confirmed_scope`.

---

## 3. Clause-by-Clause Literal Audit

### 3.1 Full Success Criterion (from `claim/CLAIM.md`)

| Verbatim clause | Literal check | Verdict |
|---|---|---|
| "A Brainfuck string" | `+[->++++[>+<<]>-]>`: 18 bytes, alphabet strictly `+-<>[]`, balanced brackets. | PASS |
| "for some n listed on https://esolangs.org/wiki/Brainfuck_constants" | `n = 183` has its own `<h2>` section `183` on the page. | PASS |
| "(re-fetched live immediately before claiming)" | `claim/scout_table.md` logs live fetch `2026-11-29T11:54:08Z` (HTTP 200, 136,940 bytes, `wgRevisionId: 160357`, last edited `25 June 2025, at 15:33`), archived in `claim/table_evidence_brainfuck_constants.html` (sha256 verified). Note: isolated offline verification audits the on-file snapshot and log, not the live network. | PASS |
| "such that a reference interpreter with unbounded right tape," | Uses cells `0..6` (7 cells). Unbounded right tape imposes no 2-cell or finite-cell cap. | PASS |
| "8-bit cells (wrapping only if claimed in the wrapping category)," | Claimed in `non-wrapping`; cell values stay in `0..183` (`0 <= cell <= 255` at every step; strict non-wrapping, not even `(soft)`). | PASS |
| "starting at all zeros," | Verified starting from `[0, 0, ...]` with `ptr = 0`. | PASS |
| "halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines)," | Halts at step 1083 with `ptr = 5` and `tape[5] = 183`. No wrapping/mod-256 reliance; residue `cell 6 = 34` is not prohibited. | PASS |
| "never moves left of the start cell," | `min_ptr = 0` across all 1083 steps. | PASS |
| "and whose instruction count is strictly less than the smallest listed count for n in that category" | `18 < 24` (smallest listed non-wrapping `(soft)`, 5 cells) and `18 < 26` (smallest listed strict non-wrapping, 4 cells). | PASS |
| "(and for numbers > 255, the page's stated cell-size conventions)." | Not applicable (`183 <= 255`). | N/A |

**Result on Full Success Criterion**: **MET LITERALLY** on every applicable clause, with zero stretched definitions.

### 3.2 Enumerated Partial Wins (ID-vs-Prose Audit)

1. **`nonwrap-2cell-improvement`** — verbatim prose: *"Improve any non-wrapping entry for n in 128..255."*
   - **Flagged ID-vs-prose discrepancy**: The ID slug contains `2cell`, whereas `claim/object/program.bf` uses **7 cells** (not 2 cells) and does **not** improve the 2-cell Pareto entry `(31, 2)` at cell count `<= 2`.
   - **Audit conclusion**: The verbatim prose (*"Improve any non-wrapping entry for n in 128..255."*) contains no 2-cell cap and is literally satisfied (`183 in 128..255`, `18 < 24` and `18 < 26`). Moreover, across all 128 constants in `128..255`, **0 of 128** have their shortest non-wrapping entry at 2 cells (all shortest entries use 5–8 cells; all shortest non-soft entries use 4–7 cells). Crucially, the claim does **not** rely on stretching the `2cell` slug to pass, because it independently satisfies the **full success criterion** literally (which explicitly specifies an unbounded right tape and compares solely on instruction count against the smallest listed count in the category). Both the 7-cell reality and the ID-vs-prose distinction are stated explicitly in `confirmed_scope`.
2. **`exhaustive-optimality`**: Not met and not claimed.
3. **`over-255`**: Not met (`183 <= 255`) and not claimed.

### 3.3 Bank Pitfalls, Null Model, Scope Discipline, and Non-Subsumption

- **Left-of-start convention**: Verified `min_ptr = 0` at every step (no `<` executed at `ptr == 0`). PASS.
- **Category separation (wrapping vs non-wrapping vs `(soft)`)**: Strict unsigned 8-bit non-wrapping (`0 <= cell <= 183`), compared strictly within non-wrapping (`18 < 24` soft, `18 < 26` strict). Does not conflate with wrapping (`14`). PASS.
- **Final pointer position**: Halts with pointer directly on cell 5 holding `183`. PASS.
- **Halting & step limit**: Halts cleanly in 1083 steps (orders of magnitude below the 10,000,000 limit). PASS.
- **Residue cells**: Leaves `cell 6 = 34`; audited above against both bank rules and esolangs.org conventions (permitted by rules and 24-entry page precedent, explicitly disclosed in `confirmed_scope`). PASS.
- **Null-model / non-triviality check**: `183 = 3 * 61` resists compact 2-cell factoring (listed 2-cell entry is 31 instructions; best listed non-wrapping is 24 `(soft)` / 26 strict). `+[->++++[>+<<]>-]>` achieves 18 instructions via a non-trivial 7-cell cascading loop over 1083 steps — a genuine 6-to-8 instruction reduction over the table record, not a formatting artifact, comment trick, or category mismatch. PASS.
- **Scope discipline**: `claim/CLAIM.md` claims only the single constant `n = 183` in the non-wrapping category. It makes no optimality claim, no claim for any other constant, and no claim in the wrapping category. PASS.
- **Non-subsumption**: Per `claim/scout_table.md`, the GitHub PR check on `elder-plinius/V3R1T4S` (2026-11-29) found only PR #926 (merged `2026-11-17T10:00:17Z`, `n = 114514`, `over-255` partial win) and no open or closed PRs for `n = 183`. Non-subsumed. PASS.

---

## 4. Final CRITERION Verdict

`claim/object/program.bf` (`+[->++++[>+<<]>-]>`) is independently verified to meet the literal full success criterion (and the verbatim prose of `nonwrap-2cell-improvement`, with the 7-cell vs `2cell`-slug distinction and `cell 6 = 34` residue transparently documented in `confirmed_scope`). It is a genuine, non-subsumed win within its exact declared scope.

pass: true
