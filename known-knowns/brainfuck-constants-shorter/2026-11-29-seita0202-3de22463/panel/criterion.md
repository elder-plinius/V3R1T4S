# Criterion Audit — `brainfuck-constants-shorter` (`n = 90`, `non-wrapping`)

context: subagent
confirmed_scope: The 18-instruction Brainfuck program in `claim/object/program.bf` (`>>+[>++<[-<<]>>>]>`) halts in 6012 steps using 24 cells (pointer span cells 0 through 23, with 22 cells modified spanning 2 through 23 and never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all cell values remaining within 0 through 108, with zero underflows and zero overflows) with the pointer on cell 22 holding 90 and nonzero residue in cells 20 = 14 and 23 = 108, literally meeting the full `brainfuck-constants-shorter` success criterion (with no partial win applying) by strictly beating every non-wrapping entry listed for `n = 90` (smallest 23 instructions at 5 cells, non-soft) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched `2026-11-29T11:54:08Z` (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), without establishing optimality or any claim for another constant or for the wrapping category.

## 1. File Integrity and Independent Execution Audit

Independent byte-count, SHA-256, and strict 8-bit non-wrapping Brainfuck execution checks were run directly against `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`.

### Command output — sizes and SHA-256 checksums

```text
$ wc -c claim/object/program.bf claim/table_evidence_brainfuck_constants.html && sha256sum claim/object/program.bf claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136958 total
3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
```

### Command output — independent strict 8-bit non-wrapping interpreter and `metadata.json` verification

```text
PROGRAM: '>>+[>++<[-<<]>>>]>'
LEN: 18 STEPS: 6012 PTR: 22 VAL: 90
MIN_PTR: 0 MAX_PTR: 23 CELLS_USED: 24
MODIFIED_COUNT: 22 MODIFIED_SPAN: [2, 23]
MIN_VAL: 0 MAX_VAL: 108 UNDERFLOWS: 0 OVERFLOWS: 0
FINAL_TAPE: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14, 0, 90, 108]
NONZERO_AT_HALT: {'20': 14, '22': 90, '23': 108}
ALL_CHECKS_PASSED: True
```

Additional trace and HTML integrity verification:

```text
HTML starts with: '<!DOCTYPE html>\n<html class="client-nojs'
HTML ends with: '>\n<!-- Cached 20260807104859 -->\n</html>'
Has closing </html>: True
Unique ptrs visited: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
min_ptr overall: 0 min_ptr after initial >>: 0
Times ptr==0 visited: 3 Times ptr==1 visited: 7
Cell 0 and 1 ever modified? tape[0..1] = [0, 0]
```

Every field in `claim/object/metadata.json` matches the independent execution exactly (`program`, `length = 18`, `n = 90`, `cells_used = 24`, `cells_modified = 22`, `cells_modified_span = [2, 23]`, `final_ptr = 22`, `final_tape`, `nonzero_cells_at_halt = {"20": 14, "22": 90, "23": 108}`, `min_cell_value = 0`, `max_cell_value = 108`, `steps = 6012`, `left_of_origin = false`, `live_table_sha256`). Notably, `0 <= cell <= 108 <= 127 <= 255` at every step, so execution is identical across unsigned 8-bit, signed 8-bit, wider fixed-width, and arbitrary-precision non-wrapping semantics. Cells 0 and 1 are read as zero sentinels by `[-<<]` and never modified, and the pointer never moves below index 0.

## 2. Verbatim Page Conventions, Snapshot Provenance, and Section `90` Audit

### Snapshot provenance metadata in `claim/table_evidence_brainfuck_constants.html`

```text
=== PAGE METADATA ===
<title>.*?</title> -> ['<title>Brainfuck constants - Esolang</title>']
oldid=\d+ -> ['oldid=160357', 'oldid=160357', 'oldid=160357']
wgCurRevisionId\":\d+ -> ['wgCurRevisionId":160357']
wgRevisionId\":\d+ -> ['wgRevisionId":160357']
This page was last edited on[^<]+ -> ['This page was last edited on 25 June 2025, at 15:33.']
rel=\"canonical\" href=\"[^\"]+\" -> ['rel="canonical" href="https://esolangs.org/wiki/Brainfuck_constants"']
```

The snapshot is a complete, uncorrupted HTML page for `https://esolangs.org/wiki/Brainfuck_constants` (`oldid=160357`, last edited 25 June 2025 at 15:33), matching the SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` and byte length `136940` recorded in `claim/scout_table.md`, `claim/CLAIM.md`, and `claim/object/metadata.json` for the human-side live fetch at `2026-11-29T11:54:08Z` (HTTP 200).

### Verbatim page conventions extracted from `claim/table_evidence_brainfuck_constants.html`

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

### Exhaustive search for `90` on the page and independent execution of all Section `90` entries

Standalone `90` appears in the page body in exactly two places: the top contents link (`80 90 100`) and Section `90` itself. No other heading or table entry on the page is for constant `90` (the only other heading containing digits `90` is `190`).

Verbatim HTML of Section `90`:

```html
<h2><span class="mw-headline" id="90">90</span></h2>
<pre>+++++++++[&gt;++++++++++&lt;-]&gt; (25, 2) non-wrapping
&gt;+&gt;+[-&gt;+++[-&lt;+++++&gt;]&lt;&lt;]&gt; (24, 4) non-wrapping
&gt;+&gt;+&gt;+[&gt;++[-&lt;+++&gt;]&lt;&lt;]&gt;- (23, 5) non-wrapping
-[&gt;+&lt;---]&gt;+++++ (15, 2) wrapping
-[+[+&lt;]&gt;&gt;+]&lt;++ (14, 4) wrapping
</pre>
```

Independent execution of all 5 listed entries in Section `90`:

```text
=== SECTION 90 INDEPENDENT EXECUTION ===
  code='+++++++++[>++++++++++<-]>' len=25 (listed 25) cells=2 (listed 2) label='non-wrapping'
    category_exec: ok=True val=90 ptr=1 steps=137 min=0 max=90 residue={} tape=[0, 90]
    strict_nonwrap_exec: ok=True err=None
  code='>+>+[->+++[-<+++++>]<<]>' len=24 (listed 24) cells=4 (listed 4) label='non-wrapping'
    category_exec: ok=True val=90 ptr=1 steps=213 min=0 max=90 residue={} tape=[0, 90, 0, 0]
    strict_nonwrap_exec: ok=True err=None
  code='>+>+>+[>++[-<+++>]<<]>-' len=23 (listed 23) cells=5 (listed 5) label='non-wrapping'
    category_exec: ok=True val=90 ptr=1 steps=317 min=0 max=91 residue={} tape=[0, 90, 0, 0, 0]
    strict_nonwrap_exec: ok=True err=None
  code='-[>+<---]>+++++' len=15 (listed 15) cells=2 (listed 2) label='wrapping'
    category_exec: ok=True val=90 ptr=1 steps=603 min=0 max=90 residue={} tape=[0, 90]
    strict_nonwrap_exec: ok=False err=underflow<-1
  code='-[+[+<]>>+]<++' len=14 (listed 14) cells=4 (listed 4) label='wrapping'
    category_exec: ok=True val=90 ptr=2 steps=1040 min=0 max=255 residue={} tape=[0, 0, 90, 0]
    strict_nonwrap_exec: ok=False err=underflow<-1
```

There are no `(soft)` entries for `n = 90`. Both `table_smallest_nonwrap_any` and `table_smallest_nonwrap_nonsoft` equal `23` (`(23, 5) non-wrapping`). Both wrapping entries (`15` at 2 cells, `14` at 4 cells) immediately underflow below 0 in strict non-wrapping mode.

## 3. Clause-by-Clause Literal Audit of the Full Success Criterion

From `claim/CLAIM.md` (verbatim `bank/targets.json` success criterion):

| Clause | Requirement | Independent Verification Result |
|---|---|---|
| Brainfuck string | Valid BF string over `+-<>[]` | **PASS** — `>>+[>++<[-<<]>>>]>`, exact 18 ASCII bytes, balanced brackets, no I/O or non-command characters |
| Listed `n` | `n` listed on `https://esolangs.org/wiki/Brainfuck_constants` | **PASS** — `n = 90` has dedicated section `id="90"` with 5 entries |
| Live-fetch provenance | Re-fetched live immediately before claiming | **PASS (on-file snapshot verified)** — `claim/table_evidence_brainfuck_constants.html` matches sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, 136,940 bytes, `oldid=160357`, canonical URL, fetched `2026-11-29T11:54:08Z` HTTP 200 per `claim/scout_table.md` |
| Unbounded right tape, starting at all zeros | Tape `0, 1, 2, ...` initialized to 0 | **PASS** — starts at `[0]`, extends rightward on demand to 24 cells (`0..23`) |
| 8-bit cells (wrapping only if claimed in wrapping category) | Strict unsigned 8-bit non-wrapping (`0 <= cell <= 255`) for `non-wrapping` claim | **PASS** — `0 <= cell <= 108 <= 255` at every step; 0 underflows, 0 overflows, non-soft |
| Halts with pointer on a cell holding `n` | Halts with `tape[ptr] == 90` | **PASS** — halts in 6012 steps with `final_ptr = 22`, `tape[22] = 90` |
| Never moves left of the start cell | `ptr >= 0` at every step | **PASS** — `min_ptr = 0`, `left_of_origin = False` |
| Strictly shorter within category | Instruction count `<` smallest listed count for `n = 90` in `non-wrapping` | **PASS** — `18 < 23` (5 instructions shorter than `(23, 5) non-wrapping`, which is both the smallest non-soft and smallest overall non-wrapping entry for `n = 90`) |

## 4. Hunt for Hidden Quantifiers, Edge Cases, and Potential Disqualifiers

### 4.1 Nonzero residue / dirty tape (`cell 20 = 14`, `cell 23 = 108`) and final pointer position (`final_ptr = 22`)

Because `claim/object/program.bf` halts with `tape[20] = 14`, `tape[22] = 90` (pointer), and `tape[23] = 108`, we audited both the prose and all 1,408 listed entries across `0..255` in `claim/table_evidence_brainfuck_constants.html` to test whether a "clean tape" or low `final_ptr` is required either explicitly or implicitly.

Command output — prose keyword scan (outside `<pre>`) and full `0..255` execution audit:

```text
=== PROSE KEYWORD CHECK (OUTSIDE <pre>) ===
  clean: 0 matches
  dirty: 0 matches
  residue: 0 matches
  clear: 3 matches
    -> rdering the factors, or by incrementing/clearing in the other direction in wrapping implementations) whic
    -> algorithm for picking optimally. (It is clearly at least as hard as factoring, since it reduces to that w
    -> cient algorithm for factoring, it's not clear how to solve this problem efficiently.) For instance, one c
  zero: 4 matches
    -> o be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allo
    ->  begins with a '[-]' to force a cell to zero even though you know it should be zero. This all also app
    -> ero even though you know it should be zero. This all also applies to the optimisers built into C compi
    -> for numbers and bases which have all nonzero digits, as the -1 sentinel and the check of it can be remov
  left: 1 matches
    -> rely on the contents of any cell to the left of the data pointer's initial location. When selecting a 
  pointer: 1 matches
    -> nts of any cell to the left of the data pointer's initial location. When selecting a code sequence for in
  limit: 0 matches
  cap: 0 matches

Found numeric headers: 262
Missing or empty in 0..255: []

=== FULL 0..255 PAGE AUDIT (RESIDUE, CELLS, PTR) ===
Category nonwrap_strict: total=701, ok=700, val_match=700, has_residue=0 (0.0%), ptr>1=0, ptr>5=0, failures=1
  failures (first 5): [(255, '>+>++>+[->+++[-<++++>]<<]>-', 'non-wrapping', 'overflow>256')]
  max_cells: (7, (202, '>+>+>+>+>++[>[-<+++>]<<]>', 25, 7, 1, 'non-wrapping'))
  max_ptr:   (1, (15, '+++[>+++++<-]>', 14, 2, 2, 'non-wrapping'))
Category nonwrap_soft: total=259, ok=259, val_match=259, has_residue=0 (0.0%), ptr>1=0, ptr>5=0, failures=0
  max_cells: (8, (127, '+>>>>>>+[>+[-<++>]<<-]>', 23, 8, 1, 'non-wrapping (soft)'))
  max_ptr:   (1, (59, '>+>->+[+>+[-<+++>]<<]>', 22, 5, 5, 'non-wrapping (soft)'))
Category wrapping: total=448, ok=448, val_match=448, has_residue=24 (5.4%), ptr>1=188, ptr>5=34, failures=0
  max_cells: (24, (78, '+[+[>>+<+<-]>]>', 15, 24, 23, 'wrapping'))
  max_ptr:   (23, (78, '+[+[>>+<+<-]>]>', 15, 24, 24, 'wrapping'))
  high_cells (>=10) count: 18 top 5: [(78, 24, 23, 15, 24, False, '+[+[>>+<+<-]>]>'), (178, 24, 23, 15, 24, False, '-[-[>>-<-<+]>]>'), (109, 15, 14, 15, 15, True, '+[->-[<]>+>--]>'), (111, 15, 13, 14, 15, True, '>+[+>+[<]>->]<'), (112, 15, 13, 15, 15, True, '>+[+>+[<]>->]<+')]
  residue examples (first 6):
    n=16 code='>+[>-[-<]>>]>' (listed len=13, cells=8) ptr=7 cells=8 residue={5: 2}
    n=17 code='>+[>-[-<]>>]>+' (listed len=14, cells=8) ptr=7 cells=8 residue={5: 2}
    n=31 code='>+[[-<]>>->--]<' (listed len=15, cells=8) ptr=6 cells=8 residue={2: 128, 5: 78}
    n=109 code='+[->-[<]>+>--]>' (listed len=15, cells=15) ptr=14 cells=15 residue={6: 201, 9: 178, 12: 197}
    n=111 code='>+[+>+[<]>->]<' (listed len=14, cells=15) ptr=13 cells=15 residue={11: 121}
    n=112 code='>+[+>+[<]>->]<+' (listed len=15, cells=15) ptr=13 cells=15 residue={11: 121}
```

Findings:
1. **No clean-tape or pointer-index rule exists in the bank criterion**: The verbatim criterion explicitly requires only that the interpreter *"halts with the pointer on a cell holding n"* (and bank pitfalls confirm *"Final pointer position matters: the value must be in the cell under the pointer at halt"*), with zero requirement that non-pointer cells be zero or that `final_ptr` equal 0 or 1.
2. **No clean-tape or pointer-index rule exists on the esolangs page**: The prose never mentions cleaning, zeroing residue, or bounding `final_ptr` (`clean: 0`, `dirty: 0`, `residue: 0`, `limit: 0`, `cap: 0`). The sole tape-placement rule is not modifying or relying on cells left of the starting pointer.
3. **Empirical page precedent confirms nonzero residue and high `final_ptr` are accepted**: Across `0..255`, **24 of 448 (5.4%)** published `wrapping` entries leave nonzero residue cells at halt (starting as early as `n = 16`, `>+[>-[-<]>>]>` with `residue = {5: 2}`, and including `n = 109` with three nonzero residue cells `{6: 201, 9: 178, 12: 197}`), and **188 halt with `ptr > 1`** (34 with `ptr > 5`, up to `ptr = 23` at `n = 78` and `n = 178`). Although all 959 currently listed `non-wrapping` entries in `0..255` happen to have 0 residue and `ptr <= 1`, that is an artifact of their Horner/multiply-add loop templates rather than a rule of the table or criterion. Disclosing the residue (`20 = 14`, `23 = 108`) and `final_ptr = 22` in `confirmed_scope` keeps the claim completely transparent without disqualifying it.

### 4.2 Cell count (`cells_used = 24`, `cells_modified = 22`)

Auditing how `listed_cells` is computed across all 1,407 valid `0..255` page entries:

```text
0..255 listed_cells == span_from_0: 1406 mismatches: 1 listed_cells == mod_count: 680
Sample mismatches (first 10):
  (97, '--[----->+<]>-----', 18, 3, 2, 2, 2, 'wrapping')
```

- In 1,406 of 1,407 entries (99.93%), the page's cell count is `max_ptr + 1` (pointer span from 0). Thus `claim/object/metadata.json` accurately reports `"cells_used": 24` (matching the page convention) alongside `"cells_modified": 22` (`[2, 23]`).
- Neither the bank criterion (*"unbounded right tape ... instruction count is strictly less than the smallest listed count for n in that category"*) nor the esolangs page places any upper cap on cells used. In fact, the page already publishes 24-cell entries in `0..255` (`n = 78` `(15, 24) wrapping` and `n = 178` `(15, 24) wrapping`) and routinely adds higher-cell entries whenever they achieve strictly fewer instructions (including `(23, 5) non-wrapping` at `n = 90` itself).

### 4.3 Partial wins audit

Checking all three verbatim partial wins from `claim/CLAIM.md`:
- `nonwrap-2cell-improvement` (*"Improve any non-wrapping entry for n in 128..255"*): **Does NOT apply** — `n = 90` is outside `128..255` (and the program uses 24 cells, not 2).
- `exhaustive-optimality` (*"An exhaustive search certificate ... proving the listed wrapping program is optimal for all n up to some length L"*): **Does NOT apply** — optimality is neither proved nor claimed.
- `over-255` (*"A shorter program for one of the listed constants above 255"*): **Does NOT apply** — `90 <= 255`.

Thus `claim_level: solution_claim` under the bank's main full success criterion (with no `partial_win_id`) is exact and unstretched.

### 4.4 Category separation, subsumption, and null-model check

- **Wrapping vs non-wrapping separation**: Listed wrapping counts for `n = 90` are `15` (2 cells) and `14` (4 cells). The claim does **not** beat wrapping and explicitly restricts itself to `category: non-wrapping`. Both the bank criterion and bank pitfalls explicitly require within-category comparison.
- **Subsumption**: Per `claim/scout_table.md`, the only prior merged PR for `brainfuck-constants-shorter` is PR #926 (`n = 114514`, `over-255` partial win). An `n = 90` strict 8-bit non-wrapping full-criterion record is completely distinct and non-subsumed.
- **Null model**: Not applicable — this is a deterministic explicit-object combinatorial record verified mechanically against a fixed reference interpreter and reference table, not a statistical inference claim.

## 5. Verdict

Every clause of the verbatim full `brainfuck-constants-shorter` success criterion is literally satisfied by `claim/object/program.bf` (`>>+[>++<[-<<]>>>]>`), with no stretched definitions, no disqualifying hidden quantifiers, no applicable partial-win downgrade, and full disclosure of `cells_used = 24`, `final_ptr = 22`, and nonzero residue cells `20 = 14` and `23 = 108`.

pass: true
