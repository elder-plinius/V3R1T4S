# CRITERION Skeptic Audit

context: subagent
role: CRITERION skeptic (independent session)
target_id: brainfuck-constants-shorter
claimed_partial_win_id: nonwrap-2cell-improvement
confirmed_scope: The 19-instruction Brainfuck program in `claim/object/program.bf` (`+[->++++++[+<]>--]>`) halts in 906 steps using 5 cells (cells 0 through 4, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (cell values within 0 through 238) with the pointer on cell 4 holding 238 and all other cells zero, literally meeting the full `brainfuck-constants-shorter` success criterion (and the verbatim prose of `nonwrap-2cell-improvement`, while using 5 cells rather than 2) by strictly beating every non-wrapping entry listed for n = 238 (smallest overall 25 `(soft)` at 5 cells, smallest non-soft 26 at 6 cells, and 5-cell non-soft 27) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched 2026-11-29T11:54:08Z (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), without establishing optimality or claims for any other constant or for the wrapping category.

## 1. Independent Execution & Integrity Verification

All checks were executed independently from scratch using inline Python 3 and `sha256sum`/`wc` on `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`. No files were modified in `claim/` and no auxiliary scripts were left behind.

### Real command output: hashes and sizes

```text
7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
    19 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136959 total
```

### Real command output: independent interpreter and HTML integrity check

```text
=== PROGRAM INDEPENDENT CHECK ===
file: claim/object/program.bf
raw_bytes_len: 19
code_repr: '+[->++++++[+<]>--]>'
sha256: 7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6
bad_ops: []
brackets_balanced: True
halted: True
steps: 906
underflow: False, overflow: False, left_of_start: False
min_ptr: 0, max_ptr: 4, distinct_cells_touched: 5, modified_cells: [0, 1, 2, 3, 4]
min_cell_val: 0, max_cell_val: 238
final_ptr: 4, final_val: 238
final_tape: [0, 0, 0, 0, 238]
metadata_match: {'program': True, 'length': True, 'cells_used': True, 'final_ptr': True, 'final_tape': True, 'min_cell_value': True, 'max_cell_value': True, 'steps': True, 'left_of_origin': True}

=== HTML EVIDENCE INTEGRITY ===
file: claim/table_evidence_brainfuck_constants.html
byte_size: 136940
sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
matches_metadata_sha256: True
title: Brainfuck constants - Esolang
last_modified: This page was last edited on 25 June 2025, at 15:33.
oldid: 160357
canonical: https://esolangs.org/wiki/Brainfuck_constants
```

## 2. Independent Extraction of Page Conventions, Section 238, and Cell-Count Distribution

### Verbatim conventions extracted directly from `claim/table_evidence_brainfuck_constants.html`

- Cells and initialization: *"Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero."*
- Wrapping vs non-wrapping vs `(soft)`: *"Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells)."*
- Cell count convention: *"The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken."*
- Left-of-start convention: *"By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location."*
- No 2-cell restriction and no requirement that the final pointer sit on cell 0 or cell 1 appear anywhere in the page's conventions. Independent execution of all entries in `0..255` confirms that wrapping entries on the page halt on final pointer positions up to cell 23 (including 38 entries halting on cell 4), and 24 wrapping entries leave non-zero garbage in other cells; all listed non-wrapping entries leave other cells zero, and `claim/object/program.bf` likewise leaves all other cells zero (`[0, 0, 0, 0, 238]`).

### Every listed entry in section 238 (and exhaustive page search for 238)

Standalone `238` appears nowhere else in the page body outside the single section heading `238` (text line 2085; 2 raw standalone occurrences in the heading element id and heading text). All 9 listed entries in section 238 were parsed and independently executed:

```text
--- STRIPPED TEXT OF SECTION 238 ---
+++++[>+++++++<-]>-[<+++++++>-]< (32, 2) non-wrapping
++++[->[->+<]>++[-<+++>]<<]>-- (30, 3) non-wrapping
>+>++[>++++[-<+++++++>]<<]>- (28, 4) non-wrapping
>+++>+>+++[>+[-<+++++>]<<]> (27, 5) non-wrapping
>->+[+>++++[-<+++++++>]<<]> (27, 4) non-wrapping (soft)
>+>++>+>++[+>[-<++++>]<<]> (26, 6) non-wrapping
>+>->+[++>+[-<+++++>]<<]> (25, 5) non-wrapping (soft)
------------------ (18, 1) wrapping
---[>------<+]> (15, 2) wrapping

=== EXECUTION OF ALL 9 LISTED ENTRIES IN SECTION 238 ===
listed=(32,2) non-wrapping           | actual_len=32 span=2 min_p=0 max_p=1 ptr=0 val=238 range=[0,238] ftape=[238, 0]
listed=(30,3) non-wrapping           | actual_len=30 span=3 min_p=0 max_p=2 ptr=1 val=238 range=[0,240] ftape=[0, 238, 0]
listed=(28,4) non-wrapping           | actual_len=28 span=4 min_p=0 max_p=3 ptr=1 val=238 range=[0,239] ftape=[0, 238, 0, 0]
listed=(27,5) non-wrapping           | actual_len=27 span=5 min_p=0 max_p=4 ptr=1 val=238 range=[0,238] ftape=[0, 238, 0, 0, 0]
listed=(27,4) non-wrapping (soft)    | actual_len=27 span=4 min_p=0 max_p=3 ptr=1 val=238 range=[-1,238] ftape=[0, 238, 0, 0]
listed=(26,6) non-wrapping           | actual_len=26 span=6 min_p=0 max_p=5 ptr=1 val=238 range=[0,238] ftape=[0, 238, 0, 0, 0, 0]
listed=(25,5) non-wrapping (soft)    | actual_len=25 span=5 min_p=0 max_p=4 ptr=1 val=238 range=[-1,238] ftape=[0, 238, 0, 0, 0]
listed=(18,1) wrapping               | actual_len=18 span=1 min_p=0 max_p=0 ptr=0 val=238 range=[0,0] ftape=[238]
listed=(15,2) wrapping               | actual_len=15 span=2 min_p=0 max_p=1 ptr=1 val=238 range=[0,255] ftape=[0, 238]
```

### Non-wrapping cell-count distribution across the page

```text
=== NON-WRAPPING STATS FOR n in 0..255 ===
constants_count: 256, total_nw_entries: 959
constants_with_gt2_cell_nw_entry: 193/256
all_nw_entries_by_cells: {1: 14, 2: 241, 3: 93, 4: 252, 5: 251, 6: 93, 7: 12, 8: 3}
nonsoft_nw_entries_by_cells: {1: 14, 2: 241, 3: 93, 4: 173, 5: 141, 6: 36, 7: 2}
soft_nw_entries_by_cells: {4: 79, 5: 110, 6: 57, 7: 10, 8: 3}
shortest_any_nw_by_cells: {1: 14, 2: 48, 4: 13, 5: 111, 6: 56, 7: 10, 8: 3}
shortest_nonsoft_nw_by_cells: {1: 14, 2: 54, 4: 32, 5: 119, 6: 34, 7: 2}

=== NON-WRAPPING STATS FOR n in 128..255 ===
constants_count: 128, total_nw_entries: 665
constants_with_gt2_cell_nw_entry: 128/128
all_nw_entries_by_cells: {2: 128, 3: 91, 4: 170, 5: 183, 6: 83, 7: 8, 8: 2}
nonsoft_nw_entries_by_cells: {2: 128, 3: 91, 4: 118, 5: 102, 6: 34, 7: 2}
soft_nw_entries_by_cells: {4: 52, 5: 81, 6: 49, 7: 6, 8: 2}
shortest_any_nw_by_cells: {5: 72, 6: 48, 7: 6, 8: 2}
shortest_nonsoft_nw_by_cells: {4: 14, 5: 80, 6: 32, 7: 2}
```

Every single constant in `128..255` (128/128) lists multi-cell non-wrapping entries (from 2 up to 8 cells), and 0/128 have their shortest non-wrapping entry at 2 cells (shortest any non-wrapping uses 5 to 8 cells; shortest non-soft non-wrapping uses 4 to 7 cells).

## 3. Clause-by-Clause Literal Audit

### A. Full Success Criterion (from `claim/CLAIM.md`)

| Clause | Literal audit | Verdict |
|---|---|---|
| *"A Brainfuck string"* | `+[->++++++[+<]>--]>` is 19 ASCII bytes strictly in `+-<>[]`, balanced brackets, no I/O or non-command characters. | MET |
| *"for some n listed on https://esolangs.org/wiki/Brainfuck_constants"* | `n = 238` is an explicit section on the page (verified in `claim/table_evidence_brainfuck_constants.html`). | MET |
| *"(re-fetched live immediately before claiming)"* | `claim/scout_table.md` documents a single plain `curl -sS -L` fetch at `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`. Verified on disk: exact byte count, exact sha256, canonical URL matches, revision `oldid 160357` (last edited 25 June 2025), and HTML contains the 2026 Esolang site notice (`Esolang:2026 topicality proposal`). As an offline sandbox verifier, live-fetch provenance relies on the on-file record, which is internally consistent and timestamped minutes before verification. | MET (via on-file live snapshot) |
| *"such that a reference interpreter with unbounded right tape"* | Executed on an unbounded right tape; touches cells 0..4 (5 cells). No 2-cell cap exists in the full criterion. | MET |
| *"8-bit cells (wrapping only if claimed in the wrapping category)"* | Claimed in `non-wrapping`. Strict unsigned 8-bit enforcement (`0 <= cell <= 255` at every instruction) succeeds with `min_cell_val = 0`, `max_cell_val = 238`, zero overflows, zero underflows. It does not even rely on `(soft)` negative/over-255 values. | MET |
| *"starting at all zeros"* | Tape initialized to all zeros, `ptr = 0`. | MET |
| *"halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines)"* | Halts cleanly at `ip = 19` in 906 steps with `ptr = 4`, `tape[4] = 238`, and `final_tape = [0, 0, 0, 0, 238]`. | MET |
| *"never moves left of the start cell"* | Verified `min_ptr = 0` at every step (`left_of_start = False`). | MET |
| *"and whose instruction count is strictly less than the smallest listed count for n in that category"* | `19` is strictly less than EVERY non-wrapping entry for `n = 238`: `19 < 25` (smallest listed non-wrapping overall: `(25, 5) non-wrapping (soft)`), `19 < 26` (smallest strict non-wrapping: `(26, 6) non-wrapping`), and `19 < 27` (listed 5-cell strict non-wrapping: `(27, 5) non-wrapping`). | MET |
| *"(and for numbers > 255, the page's stated cell-size conventions)"* | Not applicable (`238 <= 255`). | N/A |

**Full success criterion verdict**: **MET literally on every applicable clause.**

### B. Enumerated Partial Wins Audit

1. **`nonwrap-2cell-improvement`** — verbatim prose: *"Improve any non-wrapping entry for n in 128..255."*
   - **ID-vs-prose discrepancy audit**: The slug contains `2cell`, whereas `claim/object/program.bf` uses **5 cells** (and does NOT beat `(32, 2) non-wrapping` at 2 cells). However, the verbatim partial-win prose imposes **no 2-cell restriction**, and the esolangs page itself lists 2-, 3-, 4-, 5-, and 6-cell non-wrapping entries side-by-side for `n = 238` (and 128/128 constants in `128..255` have their shortest non-wrapping entry at 4 to 8 cells, never 2 cells). `claim/CLAIM.md` and `claim/object/metadata.json` explicitly and transparently report `5 cells` with no concealment.
   - **Verdict**: **MET under verbatim prose** (caveat: not a 2-cell program; if the ID slug were read literally as a 2-cell cap, it would not match that narrow reading — but the claim does NOT depend on stretching the slug because it already satisfies the **full success criterion** unconditionally, which specifies an unbounded right tape and has no 2-cell cap).
2. **`exhaustive-optimality`** — *"An exhaustive search certificate (enumeration log + checker) proving the listed wrapping program is optimal for all n up to some length L..."*
   - **Verdict**: **NOT MET / NOT CLAIMED.** No optimality claim or certificate is made.
3. **`over-255`** — *"A shorter program for one of the listed constants above 255."*
   - **Verdict**: **NOT MET / NOT CLAIMED** (`n = 238 <= 255`).

### C. Pitfall, Null-Model, and Subsumption Audit

- **`(soft)` vs strict non-wrapping pitfall**: Completely cleared in the strongest direction. The candidate is **strict** 8-bit non-wrapping (`0 <= cell <= 238`, never using `-1` or values above 255), yet its length `19` strictly beats BOTH the smallest `(soft)` non-wrapping entry (`25`, by 6 instructions) and the smallest strict non-wrapping entry (`26`, by 7 instructions), as well as the listed 5-cell strict non-wrapping entry (`27`, by 8 instructions). It Pareto-dominates `(27, 5)` non-wrapping, `(25, 5)` non-wrapping `(soft)`, and `(26, 6)` non-wrapping in length, cell count, and strictness simultaneously.
- **Wrapping category separation**: The candidate (`19`) is longer than the listed wrapping entries for `238` (`18` at 1 cell, `15` at 2 cells), and `claim/CLAIM.md` properly claims `non-wrapping` only.
- **Final pointer position (`ptr = 4`) and clean tape**: Neither the bank criterion nor the esolangs page restricts the final pointer to cell 0 or 1 (page wrapping entries halt up to `ptr = 23`). Moreover, all non-pointer cells are `0` at halt (`[0, 0, 0, 0, 238]`).
- **Null model & non-triviality**: Strictly beats every non-wrapping entry for `238` by 6 to 8 instructions (not a tie, not an isomorphic reordering of a listed base-conversion program).
- **Subsumption & scope discipline**: Single concrete constant (`n = 238`), no overclaim of optimality, no claim about any other `n`. Per `claim/scout_table.md`, the only prior V3R1T4S PR for `brainfuck-constants-shorter` is PR #926 (`n = 114514`, `over-255`), so `n = 238` is not subsumed.

## 4. Final Determination

The claim is a genuine, non-subsumed win meeting the **full success criterion** literally (and the verbatim prose of `nonwrap-2cell-improvement`, with the explicit note that the program uses 5 cells rather than 2 cells).

pass: true
