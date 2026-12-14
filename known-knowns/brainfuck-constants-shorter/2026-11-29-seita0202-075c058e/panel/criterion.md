# CRITERION Skeptic Report (`n = 176`, `brainfuck-constants-shorter`)

context: subagent
confirmed_scope: The 18-instruction Brainfuck program in `claim/object/program.bf` (`>++[>++++<[-<]>>]>`) halts in 1456 steps under strict unsigned 8-bit non-wrapping semantics (all cell values stay within `0..176`, pointer span `0..9` = 10 cells visited with cell 0 read twice as an unmodified zero-sentinel and 9 cells `1..9` modified, never moving left of cell 0) with the final pointer on cell 9 holding `176` and one non-zero residue cell (`cell 7 = 17`), literally meeting the full `brainfuck-constants-shorter` success criterion and the verbatim prose of `nonwrap-2cell-improvement` (while using 10 visited / 9 modified cells rather than 2 and not improving the 2-cell entry `(30, 2)` at 2 cells) by strictly beating every non-wrapping entry listed for `n = 176` (`23` `(soft)` at 5 cells and `25` strict non-soft at 4 cells) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched `2026-11-29T11:54:08Z` (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

## 1. Independent File Integrity & Execution Verification

### 1.1 Exact hashes and sizes (`claim/` relative paths)

Real command output:

```text
$ sha256sum claim/CLAIM.md claim/REPRODUCE.md claim/scout_table.md claim/object/program.bf claim/object/metadata.json claim/table_evidence_brainfuck_constants.html && wc -c claim/CLAIM.md claim/REPRODUCE.md claim/scout_table.md claim/object/program.bf claim/object/metadata.json claim/table_evidence_brainfuck_constants.html
9400c42e7c5ee345b1fbe4687cfada016dc3b657ee74cd786f91a41bc4f7923e  claim/CLAIM.md
aef54618ec582724af1380ee34c9dccfceb61940200a3f06cc4273d081b9f290  claim/REPRODUCE.md
b6fe40c22b9aec91d6157411f76d5175c081dcd672c7fb9c82e340d7c38b2ce3  claim/scout_table.md
075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e  claim/object/program.bf
da60176c6fdacc4e0df32bad8928a50eb633bd07fc33166a35a6f754c638def9  claim/object/metadata.json
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
  3269 claim/CLAIM.md
  1372 claim/REPRODUCE.md
  1363 claim/scout_table.md
    18 claim/object/program.bf
   693 claim/object/metadata.json
136940 claim/table_evidence_brainfuck_constants.html
143655 total
```

All hashes and byte counts match `claim/CLAIM.md`, `claim/object/metadata.json`, and `claim/scout_table.md` (`136,940` bytes and sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` for `claim/table_evidence_brainfuck_constants.html`; `18` raw ASCII bytes with no trailing newline for `claim/object/program.bf`).

### 1.2 Independent strict 8-bit non-wrapping execution of `claim/object/program.bf`

Checked with an independent inline Python 3 interpreter enforcing alphabet `+-<>[]`, balanced brackets, unbounded right tape initialized to all zeros, `ptr >= 0` at every step, strict unsigned 8-bit bounds `0 <= tape[i] <= 255` at every `+`/`-`, and step cap `10,000,000`. Real command output:

```text
EXECUTION_RESULT: {
  "program": ">++[>++++<[-<]>>]>",
  "byte_len": 18,
  "length": 18,
  "n": 176,
  "steps": 1456,
  "final_ptr": 9,
  "min_ptr": 0,
  "max_ptr": 9,
  "cells_used": 10,
  "visited_range": [
    0,
    9
  ],
  "cells_modified": 9,
  "modified_set": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9
  ],
  "min_cell_value": 0,
  "max_cell_value": 176,
  "final_tape": [
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    17,
    0,
    176
  ],
  "nonzero_cells_at_halt": {
    "7": 17,
    "9": 176
  },
  "left_of_origin": false
}
CHECK program: True
CHECK length: True
CHECK n: True
CHECK steps: True
CHECK final_ptr: True
CHECK cells_used: True
CHECK cells_modified: True
CHECK final_tape: True
CHECK nonzero_cells_at_halt: True
CHECK min_cell_value: True
CHECK max_cell_value: True
CHECK left_of_origin: True
ALL_METADATA_EXECUTION_CHECKS_PASSED
```

Cell-0 instrumentation additionally confirmed:

```text
PROGRAM_CELL0: visits=3 reads=2 writes=0
```

Every metric in `claim/object/metadata.json` matches independent execution identically.

## 2. Direct HTML Extraction & Page-Wide Empirical Audit

### 2.1 Snapshot metadata and verbatim page conventions

Extracted directly from `claim/table_evidence_brainfuck_constants.html`:

```text
META <title>.*?</title> : ['<title>Brainfuck constants - Esolang</title>']
META oldid=\d+ : ['oldid=160357', 'oldid=160357', 'oldid=160357']
META This page was last edited.*?</li : ['This page was last edited on 25 June 2025, at 15:33.</li']
META canonical" href="[^"]+" : ['canonical" href="https://esolangs.org/wiki/Brainfuck_constants"']
```

Verbatim conventions extracted from the lead paragraph of `claim/table_evidence_brainfuck_constants.html`:

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). ... By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

Keyword search across all prose outside `<pre>` and `<table>` elements in `claim/table_evidence_brainfuck_constants.html`:

```text
KW 'clean': 0 hits
KW 'residue': 0 hits
KW 'garbage': 0 hits
KW 'zero': 4 hits
KW 'pointer': 1 hits
KW 'left': 1 hits
```

Neither the esolangs.org page prose nor the verbatim bank criterion imposes any "clean tape" / zero-residue requirement or any requirement that the final pointer return to cell `0`.

### 2.2 Exact section `176`, uniqueness of `176`, and execution of all listed entries

Real command output from parsing `claim/table_evidence_brainfuck_constants.html`:

```text
=== EXACT_SECTION_176_HTML ===
<h2><span class="mw-headline" id="176">176</span></h2>
<pre>+++++[&gt;+++++&lt;-]&gt;[&lt;+++++++&gt;-]&lt;+ (30, 2) non-wrapping
&gt;+&gt;+[&gt;+++[-&lt;+++++++&gt;]&lt;&lt;]&gt; (25, 4) non-wrapping
&gt;+&gt;-&gt;+[&gt;+[-&lt;+++++&gt;]&lt;&lt;]&gt; (23, 5) non-wrapping (soft)
-[&gt;-&lt;---]&gt;+++++ (15, 2) wrapping
+[-&gt;--[--&lt;]&gt;]&gt; (14, 3) wrapping
</pre>
=== ALL_STANDALONE_176_OCCURRENCES === 1
  'ft)\n-[>-<---]>++++ (14, 2) wrapping\n \n  176  \n +++++[>+++++<-]>[<+++++++>-]<+ (30,'
```

Standalone `176` appears exactly once in the page body (section `176`). Independent execution of all 5 listed entries in section `176`:

```text
=== EXECUTE_ALL_SECTION_176_ENTRIES ===
LINE: +++++[>+++++<-]>[<+++++++>-]<+ (30, 2) non-wrapping
  parsed: len=30 (listed 30), listed_cells=2, cat=non-wrapping, soft=False, rest=''
  in_nonwrap: status=ok val=176 ptr=0 visited=2 modified=2 min=0 max=176 steps=330 residue={} tape=[176, 0]
LINE: >+>+[>+++[-<+++++++>]<<]> (25, 4) non-wrapping
  parsed: len=25 (listed 25), listed_cells=4, cat=non-wrapping, soft=False, rest=''
  in_nonwrap: status=ok val=176 ptr=1 visited=4 modified=3 min=0 max=176 steps=330 residue={} tape=[0, 176, 0, 0]
LINE: >+>->+[>+[-<+++++>]<<]> (23, 5) non-wrapping (soft)
  parsed: len=23 (listed 23), listed_cells=5, cat=non-wrapping, soft=True, rest=''
  in_soft: status=ok val=176 ptr=1 visited=5 modified=4 min=-1 max=176 steps=413 residue={} tape=[0, 176, 0, 0, 0]
  in_strict_nonwrap: status=underflow val=-1
LINE: -[>-<---]>+++++ (15, 2) wrapping
  parsed: len=15 (listed 15), listed_cells=2, cat=wrapping, soft=False, rest=''
  in_wrap: status=ok val=176 ptr=1 visited=2 modified=2 min=0 max=176 steps=603 residue={} tape=[0, 176]
  in_strict_nonwrap: status=underflow val=-1
LINE: +[->--[--<]>]> (14, 3) wrapping
  parsed: len=14 (listed 14), listed_cells=3, cat=wrapping, soft=False, rest=''
  in_wrap: status=ok val=176 ptr=2 visited=3 modified=3 min=0 max=1 steps=1274 residue={} tape=[0, 0, 176]
  in_strict_nonwrap: status=underflow val=-1
```

This confirms:
- Smallest listed `non-wrapping` entry (including `(soft)`): `23` (`>+>->+[>+[-<+++++>]<<]>`, 5 cells; underflows to `-1` in strict 8-bit non-wrapping).
- Smallest listed strict `non-wrapping` entry (excluding `(soft)`): `25` (`>+>+[>+++[-<+++++++>]<<]>`, 4 cells).
- Both listed `wrapping` entries (`15` at 2 cells, `14` at 3 cells) underflow in strict non-wrapping and are shorter than `18`; the claim is strictly in `non-wrapping`, not `wrapping`.
- Section `176`'s own listed `non-wrapping` entries `(25, 4)` and `(23, 5)` leave cell `0` unmodified as a zero-sentinel (`visited = 4, modified = 3` and `visited = 5, modified = 4`), proving that the page's "cells taken" metric is the visited pointer span (matching `claim/object/metadata.json`'s `cells_used = 10` vs `cells_modified = 9`).

### 2.3 Page-wide distribution of cell counts, pointer positions, cell-0 sentinels, and residue cells (`0..255`)

Independent parsing and execution of all `1,408` listed entries across all `256` sections `0..255` in `claim/table_evidence_brainfuck_constants.html`:

```text
PARSED_0_255_COUNT: 256 MISSING: []
UNPARSED_LINES: 0 []
FAILED_EXEC: 1 [(255, 'nonwrap_nonsoft', '>+>++>+[->+++[-<++++>]<<]>- (27, 5) non-wrapping', 'overflow')]
WRONG_VAL: 0 []
TOTAL_BY_CAT: {'nonwrap_nonsoft': 701, 'wrap': 448, 'nonwrap_soft': 259}
PTR_GT0_BY_CAT: {'nonwrap_nonsoft': 541, 'wrap': 422, 'nonwrap_soft': 259}
CELL0_UNMODIFIED_SENTINEL_BY_CAT: {'wrap': 97, 'nonwrap_nonsoft': 351, 'nonwrap_soft': 206}
RESIDUE_NONZERO_BY_CAT: {'wrap': 24}
RESIDUE_EXAMPLES[nonwrap_nonsoft] (0/701):
RESIDUE_EXAMPLES[nonwrap_soft] (0/259):
RESIDUE_EXAMPLES[wrap] (24/448):
  (16, '>+[>-[-<]>>]>', 8, 7, {5: 2}, [0, 0, 0, 0, 0, 2, 0, 16])
  (17, '>+[>-[-<]>>]>+', 8, 7, {5: 2}, [0, 0, 0, 0, 0, 2, 0, 17])
  (31, '>+[[-<]>>->--]<', 8, 6, {2: 128, 5: 78}, [0, 0, 128, 0, 0, 78, 31, 0])
  (109, '+[->-[<]>+>--]>', 15, 14, {6: 201, 9: 178, 12: 197}, [0, 0, 0, 0, 0, 0, 201, 0, 0, 178, 0, 0, 197, 0, 109])
  (111, '>+[+>+[<]>->]<', 15, 13, {11: 121}, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 121, 0, 111, 0])
  (112, '>+[+>+[<]>->]<+', 15, 13, {11: 121}, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 121, 0, 112, 0])
  (115, '+[->->-[<]>--]>', 5, 3, {4: 200}, [0, 0, 0, 115, 200])
  (116, '+[->->-[-<]>-]>', 5, 3, {4: 30}, [0, 0, 0, 116, 30])
  (117, '+[->->-[-<]>-]>+', 5, 3, {4: 30}, [0, 0, 0, 117, 30])
  (117, '+[->>-[-<+<]>]>', 14, 12, {9: 116, 13: 22}, [0, 0, 0, 0, 0, 0, 0, 0, 0, 116, 0, 0, 117, 22])
NW_CELLS_0_255: [(1, 15), (2, 241), (3, 93), (4, 252), (5, 251), (6, 93), (7, 12), (8, 3)]
NW_CELLS_128_255: [(2, 128), (3, 91), (4, 170), (5, 183), (6, 83), (7, 8), (8, 2)]
NW_NONSOFT_CELLS_128_255: [(2, 128), (3, 91), (4, 118), (5, 102), (6, 34), (7, 2)]
NW_SOFT_CELLS_128_255: [(4, 52), (5, 81), (6, 49), (7, 6), (8, 2)]
WRAP_CELLS_0_255: [(1, 24), (2, 208), (3, 47), (4, 79), (5, 44), (6, 10), (7, 2), (8, 14), (9, 2), (10, 2), (12, 2), (14, 2), (15, 10), (24, 2)]
CELLS_VS_VISITED_MISMATCH_COUNT: 1 [(97, 'wrap', 3, 2, 2, '--[----->+<]>-----')]
```

Key empirical takeaways:
- **Cell counts**: Listed `non-wrapping` entries for `0..255` span `1..8` cells (`2..8` cells for `128..255`: `2..7` non-soft, `4..8` soft), and `wrapping` entries span `1..24` cells. The page has no cap on cell count; shorter programs using more cells appear on the Pareto front alongside longer programs using fewer cells.
- **Final pointer position**: `541/701` non-soft non-wrapping, `259/259` soft non-wrapping, and `422/448` wrapping entries halt at `ptr > 0`.
- **Unmodified cell-0 zero-sentinel**: `351/701` non-soft non-wrapping, `206/259` soft non-wrapping, and `97/448` wrapping entries leave cell `0` unmodified and use it as a zero-sentinel.
- **Non-zero residue cells at halt**: `24/448` listed `wrapping` entries for `0..255` leave non-zero residue cells at halt — including `n = 16` (`>+[>-[-<]>>]>`, `ptr = 7`, `tape = [0, 0, 0, 0, 0, 2, 0, 16]`, residue `{5: 2}`) and `n = 17` (`>+[>-[-<]>>]>+`), which share the same `[-<]` tape-walking structure as `claim/object/program.bf`. All `960` listed `0..255` `non-wrapping` entries happen to leave `0` residue because they use counter-draining loops, not because any page rule or bank criterion forbids residue cells.

## 3. Literal Audit of Success Criterion, Partial Wins, Pitfalls, and Null Model

### 3.1 Full success criterion (`brainfuck-constants-shorter`, verbatim from `claim/CLAIM.md`)

| Clause | Literal audit | Status |
| --- | --- | --- |
| "A Brainfuck string" | `claim/object/program.bf` is 18 ASCII bytes `>++[>++++<[-<]>>]>`, strictly in `+-<>[]`, balanced brackets, no trailing newline. | PASS |
| "for some n listed on https://esolangs.org/wiki/Brainfuck_constants" | `n = 176` has dedicated section `id="176"` (unique standalone `176` on page). | PASS |
| "(re-fetched live immediately before claiming)" | `claim/scout_table.md` records a live HTTP 200 fetch on `2026-11-29T11:54:08Z`, `136,940` bytes, saved verbatim at `claim/table_evidence_brainfuck_constants.html` (sha256 verified). | PASS |
| "reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros" | Claimed in `non-wrapping`; verified under strict unsigned 8-bit non-wrapping (`0 <= cell <= 255` enforced, actual range `0..176`, unbounded right tape, zero-initialized). | PASS |
| "halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines)" | Halts at step `1456` with `final_ptr = 9` and `tape[9] = 176`. No clean-tape or `ptr == 0` requirement exists in either the bank criterion or the esolangs.org page prose. | PASS |
| "never moves left of the start cell" | `min_ptr = 0` throughout; `<` is never executed at `ptr == 0` (`left_of_origin = false`). Cell `0` is read twice as a zero-sentinel and modified `0` times. | PASS |
| "whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions)" | Length `18` strictly beats BOTH `23` (smallest `non-wrapping` including `(soft)`) and `25` (smallest strict `non-wrapping` excluding `(soft)`). `n = 176 <= 255`, so the `> 255` clause does not apply. | PASS |

### 3.2 Enumerated partial wins audit

- `nonwrap-2cell-improvement` — verbatim prose: `"Improve any non-wrapping entry for n in 128..255."`
  - **Hidden-quantifier / slug discrepancy flagged explicitly**: The ID slug contains `2cell`, whereas the verbatim prose has no 2-cell restriction. `claim/object/program.bf` uses **10 visited cells** (`0..9`, 9 modified cells `1..9`), **NOT 2 cells**, and does **NOT** beat section `176`'s 2-cell entry `(30, 2)` within a 2-cell budget. It literally satisfies the verbatim prose (`n = 176 in 128..255`, non-wrapping, `18 < 23` and `18 < 25`), AND independently satisfies the **full** `brainfuck-constants-shorter` success criterion (unbounded right tape, no cell cap). No definition is stretched to obtain a pass.
- `exhaustive-optimality`: Not claimed and not met (no optimality proof or enumeration certificate; explicitly disclaimed).
- `over-255`: Not claimed and not met (`n = 176 <= 255`).

### 3.3 Bank pitfalls audit

1. **Left-of-origin convention**: Verified `min_ptr = 0` and `left_of_origin = false`; cell `0` is the start cell (unmodified zero-sentinel, matching `351/701` non-soft non-wrapping entries on the page), never moving left of cell `0`.
2. **Wrapping vs non-wrapping vs `(soft)` category separation**: Candidate is strict unsigned 8-bit non-wrapping (`0..176`, not soft, not wrapping). Length `18` strictly beats both `23` `(soft)` and `25` strict non-soft in `non-wrapping`. Candidate does NOT beat `wrapping` (`14` at 3 cells, `15` at 2 cells) and makes no claim in `wrapping`.
3. **Final pointer position**: Verified `tape[final_ptr] == tape[9] == 176`.
4. **Halting / step limit**: Halts cleanly in `1456` steps (step cap `10,000,000`; comparable to listed section `176` wrapping entry `+[->--[--<]>]>` at `1274` steps).
5. **Small `n` / prior exhaustive optimality**: `n = 176` is in `128..255`; prior listed non-wrapping minimum `23`/`25` is strictly beaten by `18`, disproving optimality of `23`/`25`.

### 3.4 Null model and non-subsumption

This target is a deterministic Kolmogorov-complexity record table with a mechanical verifier rather than a statistical test; there is no stochastic null model or multiple-comparisons inflation because a single verified program shorter than the table minimum deterministically establishes a strictly tighter upper bound. On-file evidence in `claim/scout_table.md` and `claim/table_evidence_brainfuck_constants.html` confirms the win is non-subsumed: no prior `non-wrapping` entry of length `< 23` (or `< 25` strict) is listed for `n = 176`, and the only recorded prior PR for `brainfuck-constants-shorter` (`PR #926`) covers `n = 114514` (`over-255`), not `n = 176`.

## 4. Verdict

Every clause of the full `brainfuck-constants-shorter` success criterion is satisfied literally without stretching any definition, and the empirical subtleties (residue cell `cell 7 = 17`, 10 visited / 9 modified cells vs the `nonwrap-2cell-improvement` slug, strict non-wrapping vs `(soft)` vs `wrapping`) are transparently bounded in `confirmed_scope`.

pass: true
