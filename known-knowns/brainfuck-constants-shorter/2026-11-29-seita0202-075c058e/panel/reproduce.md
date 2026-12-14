# REPRODUCE Skeptic Report — `n = 176` (`brainfuck-constants-shorter`)

context: subagent

## 1. Quoted Definitions (Read Prior to `claim/REPRODUCE.md` and `claim/scout_table.md`)

### Verbatim success criterion (from `claim/CLAIM.md`)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

### Verbatim page conventions (from `claim/table_evidence_brainfuck_constants.html`, line 41)

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

---

## 2. Independent Verification (Executed Before Reading `claim/REPRODUCE.md` or `claim/scout_table.md`)

### 2.1 SHA-256 checksums (relative to claim parent directory)

Command:
```bash
sha256sum claim/object/program.bf claim/table_evidence_brainfuck_constants.html claim/CLAIM.md claim/object/metadata.json
```

Observed output:
```text
075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
9400c42e7c5ee345b1fbe4687cfada016dc3b657ee74cd786f91a41bc4f7923e  claim/CLAIM.md
da60176c6fdacc4e0df32bad8928a50eb633bd07fc33166a35a6f754c638def9  claim/object/metadata.json
```

`claim/table_evidence_brainfuck_constants.html` SHA-256 (`d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`) matches both `claim/CLAIM.md` and `claim/object/metadata.json`.

### 2.2 Independent Python 3 Checker Output

An independent inline Python 3 checker (`python3 -c`, leaving no stray files) was written directly from the quoted definitions to check:
1. Exact raw bytes, byte length, absence of trailing newline/whitespace/non-BF bytes, and hashes of `claim/object/program.bf` and `claim/table_evidence_brainfuck_constants.html`.
2. Strict 8-bit non-wrapping execution (`0 <= cell <= 255` at every step, unbounded right tape starting at all zeros, immediate failure if pointer moves left of cell 0, 10,000,000-step cap), run twice to confirm determinism.
3. Cross-check of every field in `claim/object/metadata.json`.
4. Direct HTML parsing of section `176` from `claim/table_evidence_brainfuck_constants.html`, verifying instruction count and executing every listed entry in its own category mode (`strict8` for `non-wrapping`, unbounded signed `soft` for `non-wrapping (soft)`, `wrap8` for `wrapping`), plus running `(soft)` and `wrapping` entries in `strict8` mode to confirm why they are not strict 8-bit non-wrapping.

Observed output:
```text
=== RAW BYTES & HASH CHECK ===
program raw bytes: b'>++[>++++<[-<]>>]>'
program byte len: 18
program hex: 3e2b2b5b3e2b2b2b2b3c5b2d3c5d3e3e5d3e
non-pure-BF chars: []
trailing whitespace/newline: False
sha256(claim/object/program.bf): 075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e
sha256(claim/table_evidence_brainfuck_constants.html): d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4

=== STRICT 8-BIT EXECUTION (2 RUNS FOR DETERMINISM) ===
determinism_identical: True
  ok: True
  halted: True
  mode: strict8
  steps: 1456
  final_ptr: 9
  value: 176
  min_ptr: 0
  max_ptr: 9
  cells_visited: 10
  visited_span: (0, 9)
  cells_modified: 9
  modified_span: (1, 9)
  cell0_reads: 2
  cell0_writes: 0
  min_val: 0
  max_val: 176
  final_tape: [0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
  nonzero: {'7': 17, '9': 176}
  left_of_origin: False

=== METADATA CROSS-CHECK ===
  program: match=True (claimed='>++[>++++<[-<]>>]>', observed='>++[>++++<[-<]>>]>')
  length: match=True (claimed=18, observed=18)
  n: match=True (claimed=176, observed=176)
  cells_used: match=True (claimed=10, observed=10)
  cells_modified: match=True (claimed=9, observed=9)
  final_ptr: match=True (claimed=9, observed=9)
  final_tape: match=True (claimed=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176], observed=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176])
  nonzero_cells_at_halt: match=True (claimed={'7': 17, '9': 176}, observed={'7': 17, '9': 176})
  min_cell_value: match=True (claimed=0, observed=0)
  max_cell_value: match=True (claimed=176, observed=176)
  steps: match=True (claimed=1456, observed=1456)
  left_of_origin: match=True (claimed=False, observed=False)
  live_table_sha256: match=True (claimed='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4', observed='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4')
all_metadata_fields_match: True

=== HTML SECTION 176 EXTRACTION & VERIFICATION ===
Raw section 176 text:
+++++[>+++++<-]>[<+++++++>-]<+ (30, 2) non-wrapping
>+>+[>+++[-<+++++++>]<<]> (25, 4) non-wrapping
>+>->+[>+[-<+++++>]<<]> (23, 5) non-wrapping (soft)
-[>-<---]>+++++ (15, 2) wrapping
+[->--[--<]>]> (14, 3) wrapping

Per-entry verification:
  [non-wrapping] +++++[>+++++<-]>[<+++++++>-]<+ | len=30 (listed 30), cells_listed=2 | strict8: ok=True, val=176, ptr=0, visited=2, range=[0,176], steps=330
  [non-wrapping] >+>+[>+++[-<+++++++>]<<]> | len=25 (listed 25), cells_listed=4 | strict8: ok=True, val=176, ptr=1, visited=4, range=[0,176], steps=330
  [non-wrapping (soft)] >+>->+[>+[-<+++++>]<<]> | len=23 (listed 23), cells_listed=5 | soft: ok=True, val=176, ptr=1, visited=5, range=[-1,176], steps=413 | strict8: ok=False, err=underflow (<0) at step 4, ptr=2
  [wrapping] -[>-<---]>+++++ | len=15 (listed 15), cells_listed=2 | wrap8: ok=True, val=176, ptr=1, visited=2, steps=603 | strict8: ok=False, err=underflow (<0) at step 1, ptr=0
  [wrapping] +[->--[--<]>]> | len=14 (listed 14), cells_listed=3 | wrap8: ok=True, val=176, ptr=2, visited=3, steps=1274 | strict8: ok=False, err=underflow (<0) at step 5, ptr=1

Smallest listed non-wrapping (any, incl soft): 23 (metadata: 23, match=True)
Smallest listed non-wrapping (non-soft):       25 (metadata: 25, match=True)
Claimed length 18 < 23 (any): True (delta = -5)
Claimed length 18 < 25 (non-soft): True (delta = -7)
HTML last edited line: This page was last edited on 25 June 2025, at 15:33.
```

Notes on the table comparison:
- Every entry in section `176` of `claim/table_evidence_brainfuck_constants.html` halts with `tape[ptr] == 176` in its own category and matches its listed instruction count.
- The 23-instruction `non-wrapping (soft)` entry (`>+>->+[>+[-<+++++>]<<]>`) decrements cell 2 from `0` to `-1` at step 4 (cell range `[-1, 176]`), failing strict 8-bit `0..255` non-wrapping mode as expected for `(soft)`.
- The claimed program in `claim/object/program.bf` runs in strict 8-bit non-wrapping mode (`0..176`, never underflowing or overflowing, never moving left of cell 0) in 18 instructions, strictly beating both the smallest non-wrapping non-soft entry (25, delta `-7`) and the smallest non-wrapping entry including `(soft)` (23, delta `-5`).

---

## 3. Analytical Re-Derivation of `>++[>++++<[-<]>>]>`

### 3.1 Program Structure and Per-Iteration Semantics

Index the 18 instructions `0..17`:
- `0..2`: `>++` (3 steps) — moves pointer to cell `1`, sets `tape[1] = 2`.
- `3`: `[` (1 step on initial entry, since `tape[1] = 2 != 0`, matching `16`).
- `4..16`: outer loop body `>++++<[-<]>>]`, executed whenever `tape[ptr] > 0` at `pc = 4`.
  - `4..9`: `>++++<` (6 steps) — increments `tape[ptr + 1]` by `4`, returns pointer to `ptr`.
  - `10..13`: `[-<]` — sweeps left from `p = ptr`, decrementing each strictly positive cell `tape[p], tape[p-1], ..., tape[q+1]` by `1` until it reaches the nearest zero cell `q < p` (`tape[q] == 0`). Since `tape[0] == 0` is never modified, `q >= 0` always holds. Let `d = p - q >= 1` be the sweep length. The loop enters `[` once (`1` step) and executes `-`, `<`, `]` `d` times (`3d` steps), exiting `]` when `tape[q] == 0`, for `1 + 3d` steps.
  - `14..15`: `>>` (2 steps) — advances pointer from `q` to `q + 2`.
  - `16`: `]` (1 step) — tests `tape[q + 2]`; if nonzero, jumps back to `pc = 4` (with `ptr = q + 2`); if zero, exits the outer loop.
  - Total step cost of one outer-loop iteration with sweep length `d`: `6 + (1 + 3d) + 2 + 1 = 10 + 3d` (`13` steps for `d = 1`, `16` steps for `d = 2`).
- `17`: `>` (1 step) — advances pointer by `1` after the outer loop exits.

### 3.2 Two-Cell Phase Invariant and Transitions

Consider a phase state `(k, a, b)` at `pc = 4` with `ptr = k >= 1`, `tape[k - 1] = 0`, `tape[k] = a >= 1`, `tape[k + 1] = b >= 0`, and `tape[j] = 0` for all `j >= k + 2`:

1. **First iteration (`d = 1`, 13 steps)**:
   - `>++++<` sets `tape[k + 1] = b + 4`.
   - `[-<]` decrements `tape[k]` to `a - 1` and stops at `q = k - 1` (`tape[k - 1] = 0`).
   - `>>` moves pointer to `(k - 1) + 2 = k + 1`, where `tape[k + 1] = b + 4 > 0`, so `]` continues.
2. **Subsequent iterations at `ptr = k + 1` (`d = 2`, 16 steps each)**:
   - While both `tape[k] > 0` and `tape[k + 1] > 0`, each iteration adds `4` to `tape[k + 2]`, sweeps left across `k + 1` and `k` (decrementing both by `1`, stopping at `q = k - 1`), and returns via `>>` to `ptr = k + 1`.
   - **Case A (`a - 1 < b + 4`)**: `tape[k]` hits `0` first after `a - 1` iterations of `d = 2`. At the end of this phase:
     - `tape[k] = 0`, `tape[k + 1] = (b + 4) - (a - 1) = b - a + 5 > 0`, `tape[k + 2] = 4(a - 1)`, `ptr = k + 1`.
     - The loop continues with the exact same invariant shifted right by `1`: `(k + 1, b - a + 5, 4(a - 1))`.
     - Phase step count: `13 + 16(a - 1)`.
   - **Case B (`a - 1 > b + 4`)**: `tape[k + 1]` hits `0` first after `b + 4` iterations of `d = 2`. At the end of this phase:
     - `tape[k] = (a - 1) - (b + 4) = a - b - 5 > 0` (nonzero residue left at cell `k`),
     - `tape[k + 1] = 0`,
     - `tape[k + 2] = 4(b + 4)`,
     - `ptr = k + 1`.
     - Because `tape[k + 1] == 0`, `]` at `pc = 16` exits the outer loop, and the final `>` (`pc = 17`, `1` step) moves `ptr` to `k + 2` holding `4(b + 4)`.
     - Phase step count: `13 + 16(b + 4)`.

### 3.3 Full Trajectory, Exact Step Count, Peak Values, and Bounds

Starting from Phase 0 after setup `>++[` (`4` steps) at `(k, a, b) = (1, 2, 0)`:

| Phase | `k` | `(a, b)` | `a - 1` vs `b + 4` | `d=1` iters | `d=2` iters | Phase steps | Cum. steps | Peak cell values in phase | End `ptr` | End tape |
|---:|---:|---|---|---:|---:|---:|---:|---|---:|---|
| 0 | 1 | `(2, 0)` | `1 < 4` (Case A) | 1 | 1 | 29 | 33 | `tape[2]=4, tape[3]=4` | 2 | `[0, 0, 3, 4]` |
| 1 | 2 | `(3, 4)` | `2 < 8` (Case A) | 1 | 2 | 45 | 78 | `tape[3]=8, tape[4]=8` | 3 | `[0, 0, 0, 6, 8]` |
| 2 | 3 | `(6, 8)` | `5 < 12` (Case A) | 1 | 5 | 93 | 171 | `tape[4]=12, tape[5]=20` | 4 | `[0, 0, 0, 0, 7, 20]` |
| 3 | 4 | `(7, 20)` | `6 < 24` (Case A) | 1 | 6 | 109 | 280 | `tape[5]=24, tape[6]=24` | 5 | `[0, 0, 0, 0, 0, 18, 24]` |
| 4 | 5 | `(18, 24)` | `17 < 28` (Case A) | 1 | 17 | 285 | 565 | `tape[6]=28, tape[7]=68` | 6 | `[0, 0, 0, 0, 0, 0, 11, 68]` |
| 5 | 6 | `(11, 68)` | `10 < 72` (Case A) | 1 | 10 | 173 | 738 | `tape[7]=72, tape[8]=40` | 7 | `[0, 0, 0, 0, 0, 0, 0, 62, 40]` |
| 6 | 7 | `(62, 40)` | `61 > 44` (Case B) | 1 | 44 | 717 | 1455 | `tape[8]=44, tape[9]=176` | 8 | `[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]` |

- **Why cell 7 retains residue `17`**: In Phase 6 (`k = 7`), after the `d = 1` iteration, `tape[7] = 61` and `tape[8] = 44`. The subsequent `44` iterations of `d = 2` decrement both `tape[7]` and `tape[8]` by `44` while adding `4 * 44 = 176` to `tape[9]`. This zeroes `tape[8]` (halting the outer loop at `ptr = 8`) while leaving `tape[7] = 61 - 44 = 17`.
- **Final instruction `>` (`pc = 17`, `1` step)**: Advances `ptr` from `8` to `9`, landing on `tape[9] = 176`.
- **Exact total steps**:
  - Setup `>++[`: `4`
  - `7` iterations with `d = 1`: `7 * 13 = 91`
  - `1 + 2 + 5 + 6 + 17 + 10 + 44 = 85` iterations with `d = 2`: `85 * 16 = 1360`
  - Trailing `>`: `1`
  - Grand total: `4 + 91 + 1360 + 1 = 1456` steps (across `7 + 85 = 92` outer-loop iterations).
- **Pointer and cell bounds**:
  - Minimum pointer: `0` (reached twice during Phase 0 at `q = k - 1 = 0`, where `]` reads `tape[0] == 0` and exits `[-<]` without modifying cell 0 or moving left of 0).
  - Maximum pointer: `9` (reached during Phase 6 `>++++<` at `k + 2 = 9` and at halt after trailing `>`).
  - Visited cells: `0..9` (`10` cells). Modified cells: `1..9` (`9` cells).
  - Cell value bounds: `[0, 176]` (since `[-<]` only decrements nonzero cells, no cell ever drops below `0`; the global peak is `tape[9] = 176 <= 255`).

### 3.4 Empirical Phase-Trace Cross-Check

Observed output from the independent phase-tracing script:
```text
Total outer iterations: 92, final steps: 1456, final ptr: 9, final tape: [0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
Phase 0 (k=1): iters=2 (d1=1, d2=1), steps=29, cum_steps=33, end_ptr=2, end_tape=[0, 0, 3, 4]
Phase 1 (k=2): iters=3 (d1=1, d2=2), steps=45, cum_steps=78, end_ptr=3, end_tape=[0, 0, 0, 6, 8]
Phase 2 (k=3): iters=6 (d1=1, d2=5), steps=93, cum_steps=171, end_ptr=4, end_tape=[0, 0, 0, 0, 7, 20]
Phase 3 (k=4): iters=7 (d1=1, d2=6), steps=109, cum_steps=280, end_ptr=5, end_tape=[0, 0, 0, 0, 0, 18, 24]
Phase 4 (k=5): iters=18 (d1=1, d2=17), steps=285, cum_steps=565, end_ptr=6, end_tape=[0, 0, 0, 0, 0, 0, 11, 68]
Phase 5 (k=6): iters=11 (d1=1, d2=10), steps=173, cum_steps=738, end_ptr=7, end_tape=[0, 0, 0, 0, 0, 0, 0, 62, 40]
Phase 6 (k=7): iters=45 (d1=1, d2=44), steps=717, cum_steps=1455, end_ptr=8, end_tape=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
```

Every single phase boundary, iteration count, step count, pointer position, and tape state matches the analytical derivation identically.

---

## 4. Cross-Check Against `claim/REPRODUCE.md` and `claim/scout_table.md`

Only after completing all independent checks above were `claim/REPRODUCE.md` and `claim/scout_table.md` read and checked.

Running the exact one-liner from `claim/REPRODUCE.md` inside `claim/`, alongside byte-size and SHA-256 checks:
```text
PASS len=18 val=176 ptr=9 cells=10 steps=1456 tape=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
136940 table_evidence_brainfuck_constants.html
    18 object/program.bf
136958 total
aef54618ec582724af1380ee34c9dccfceb61940200a3f06cc4273d081b9f290  REPRODUCE.md
b6fe40c22b9aec91d6157411f76d5175c081dcd672c7fb9c82e340d7c38b2ce3  scout_table.md
```

- `claim/REPRODUCE.md` output matches the independent checker on all reported values (`len=18`, `val=176`, `ptr=9`, `cells=10`, `steps=1456`, `tape=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]`).
- `claim/scout_table.md` recorded size (`136,940` bytes), SHA-256 (`d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), last-edited date (`25 June 2025`), and MediaWiki revision ID (`wgRevisionId: 160357`, line 6 of `claim/table_evidence_brainfuck_constants.html`) all match the saved HTML snapshot.

---

## 5. Verdict

All saved artifacts exist and match their recorded sizes and SHA-256 hashes. Independent deterministic strict 8-bit non-wrapping execution, complete analytical phase-by-phase re-derivation, direct HTML table parsing and verification of all five `n = 176` entries, and cross-checking against `claim/object/metadata.json`, `claim/REPRODUCE.md`, and `claim/scout_table.md` all agree with zero discrepancies.

pass: true
