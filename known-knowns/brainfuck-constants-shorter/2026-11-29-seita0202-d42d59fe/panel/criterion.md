# CRITERION Skeptic Report — `n = 181` (`brainfuck-constants-shorter`)

context: subagent
confirmed_scope: For the single constant n = 181 only, the 18-instruction Brainfuck program >+[>>++<+<[-<]>>]> in claim/object/program.bf (sha256 d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772) halts cleanly in 6795 steps under strict unsigned 8-bit non-wrapping semantics (all cell values in 0..214, unbounded right tape initialized to zero, never moving left of cell 0, pointer span 0..23 = 24 cells visited with cell 0 read once as an unmodified zero-sentinel and 23 cells 1..23 modified, final pointer at cell 22 holding 181, leaving non-zero residue cells cell 20 = 29 and cell 23 = 214), thereby meeting the full brainfuck-constants-shorter success criterion and the verbatim prose of nonwrap-2cell-improvement (while using 24 visited / 23 modified cells rather than 2 and not improving the 2-cell entry (30, 2) at 2 cells) by strictly beating every non-wrapping entry listed for n = 181 (23 (soft) at 5 cells and 25 strict non-soft at 6 cells) in the live snapshot claim/table_evidence_brainfuck_constants.html fetched 2026-11-29T11:54:08Z (sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

---

## 1. Scope of Audit and Isolation

Read only the files inside `claim/`:
- `claim/CLAIM.md`
- `claim/REPRODUCE.md`
- `claim/scout_table.md`
- `claim/object/program.bf`
- `claim/object/metadata.json`
- `claim/table_evidence_brainfuck_constants.html`

No files inside `claim/` were modified, no network requests were made, and no temporary files were written inside `claim/` or `panel/`. All numerical claims, execution traces, and table statistics below were independently recomputed with a fresh Python 3 verifier from the verbatim definitions quoted in `claim/CLAIM.md` and `claim/table_evidence_brainfuck_constants.html`.

---

## 2. Independent Verification Output (Real Pasted Output)

### 2.1 File Integrity, Program Execution, Section 181, and Page-Wide Audit

```text
=== 1. FILE INTEGRITY ===
program.bf: len=18 bytes, repr=b'>+[>>++<+<[-<]>>]>', sha256=d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772
html:       len=136940 bytes, sha256=d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
metadata.json matches program=True, html_sha=True

=== 2. EXECUTION OF claim/object/program.bf ===
mode=strict8: ok=True steps=6795 final_ptr=22 final_val=181 val_range=(0..214) ptr_span=(0..23) visited=24 modified=23 cell0=(visits=2,reads=1,writes=0) residue={20: 29, 23: 214}
  final_tape=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29, 0, 181, 214]
  modified_span=(1, 23), visited_span=(0, 23)
  nonzero={20: 29, 22: 181, 23: 214}
mode=soft: ok=True steps=6795 final_ptr=22 final_val=181 val_range=(0..214) ptr_span=(0..23) visited=24 modified=23 cell0=(visits=2,reads=1,writes=0) residue={20: 29, 23: 214}
mode=wrap8: ok=True steps=6795 final_ptr=22 final_val=181 val_range=(0..214) ptr_span=(0..23) visited=24 modified=23 cell0=(visits=2,reads=1,writes=0) residue={20: 29, 23: 214}

=== 3. HTML METADATA & PAGE CONVENTIONS ===
wgCurRevisionId=160357
footer-info-lastmod=This page was last edited on 25 June 2025, at 15:33.
Intro paragraph 1 verbatim:
  The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken.  Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero.  Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.
Intro paragraph 2 verbatim:
  When selecting a code sequence for inclusion in your BF program, keep in mind that, when using an optimizing compiler, the fastest algorithms will probably not be the shortest strings. The simplest optimisations will work best with long strings of '+' and '-'. More complex optimisers can unroll simple move/add/multiply loops and can chain these together but only if they can prove constant cell values; ie: the sequence begins with a '[-]' to force a cell to zero even though you know it should be zero. This all also applies to the optimisers built into C compilers.

=== 4. PARSE ALL SECTIONS 0..255 ===
Parsed numeric sections in 0..255: count=256 (expected 256)

=== 5. SECTION 181 VERBATIM & EXECUTION ===
Section 181 (id=181), 6 lines:
  [1] +++++[>++++++<-]>[<++++++>-]<+ (30, 2) non-wrapping
      parsed: len=30, listed_cells=2, cat='non-wrapping'
        strict8: OK val=181 ptr=0 visited=2 modified=2 val_range=(0..181) steps=360 cell0_w=191 residue={}
        soft   : OK val=181 ptr=0 visited=2 modified=2 val_range=(0..181) steps=360 cell0_w=191 residue={}
        wrap8  : OK val=181 ptr=0 visited=2 modified=2 val_range=(0..181) steps=360 cell0_w=191 residue={}
  [2] ++[->++[->+++<]>[-<+++>]<<]>+ (29, 3) non-wrapping
      parsed: len=29, listed_cells=3, cat='non-wrapping'
        strict8: OK val=181 ptr=1 visited=3 modified=3 val_range=(0..181) steps=641 cell0_w=4 residue={}
        soft   : OK val=181 ptr=1 visited=3 modified=3 val_range=(0..181) steps=641 cell0_w=4 residue={}
        wrap8  : OK val=181 ptr=1 visited=3 modified=3 val_range=(0..181) steps=641 cell0_w=4 residue={}
  [3] >+>++[>++++[-<++++++>]<<]> (26, 4) non-wrapping
      parsed: len=26, listed_cells=4, cat='non-wrapping'
        strict8: OK val=181 ptr=1 visited=4 modified=3 val_range=(0..181) steps=365 cell0_w=0 residue={}
        soft   : OK val=181 ptr=1 visited=4 modified=3 val_range=(0..181) steps=365 cell0_w=0 residue={}
        wrap8  : OK val=181 ptr=1 visited=4 modified=3 val_range=(0..181) steps=365 cell0_w=0 residue={}
  [4] >+>+>++>+[>[-<+++++>]<<]> (25, 6) non-wrapping
      parsed: len=25, listed_cells=6, cat='non-wrapping'
        strict8: OK val=181 ptr=1 visited=6 modified=4 val_range=(0..181) steps=427 cell0_w=0 residue={}
        soft   : OK val=181 ptr=1 visited=6 modified=4 val_range=(0..181) steps=427 cell0_w=0 residue={}
        wrap8  : OK val=181 ptr=1 visited=6 modified=4 val_range=(0..181) steps=427 cell0_w=0 residue={}
  [5] >+>->+[>++[-<++++>]<<]> (23, 5) non-wrapping (soft)
      parsed: len=23, listed_cells=5, cat='non-wrapping (soft)'
        strict8: FAIL (underflow <0 at step 3, ptr=2)
        soft   : OK val=181 ptr=1 visited=5 modified=4 val_range=(-1..181) steps=493 cell0_w=0 residue={}
        wrap8  : OK val=181 ptr=1 visited=5 modified=4 val_range=(0..255) steps=493 cell0_w=0 residue={}
  [6] -[>-<-------]>-- (16, 2) wrapping
      parsed: len=16, listed_cells=2, cat='wrapping'
        strict8: FAIL (underflow <0 at step 0, ptr=0)
        soft   : FAIL (step limit 10000000 exceeded)
        wrap8  : OK val=181 ptr=1 visited=2 modified=2 val_range=(0..255) steps=808 cell0_w=512 residue={}

All lines in page body containing '181' (1): ['181']

=== 6. PAGE-WIDE AUDIT ACROSS 0..255 AND 128..255 ===
Unparsed lines in 0..255: 0
Exec failures / value mismatches in 0..255: 1
  FAIL: (255, '>+>++>+[->+++[-<++++>]<<]>- (27, 5) non-wrapping', 'overflow >255 at step 685, ptr=1', None)

Category summary across 0..255:
  all            : total=1407 | has_residue=  24 (  1.7%) | ptr>0=1222 ( 86.9%) | cell0_unmod= 655 | cell0_sentinel= 654 | listed==visited=1406 | listed!=visited=   1
  nonwrap_all    : total= 959 | has_residue=   0 (  0.0%) | ptr>0= 800 ( 83.4%) | cell0_unmod= 558 | cell0_sentinel= 557 | listed==visited= 959 | listed!=visited=   0
  nonwrap_strict : total= 700 | has_residue=   0 (  0.0%) | ptr>0= 541 ( 77.3%) | cell0_unmod= 352 | cell0_sentinel= 351 | listed==visited= 700 | listed!=visited=   0
  nonwrap_soft   : total= 259 | has_residue=   0 (  0.0%) | ptr>0= 259 (100.0%) | cell0_unmod= 206 | cell0_sentinel= 206 | listed==visited= 259 | listed!=visited=   0
  wrap           : total= 448 | has_residue=  24 (  5.4%) | ptr>0= 422 ( 94.2%) | cell0_unmod=  97 | cell0_sentinel=  97 | listed==visited= 447 | listed!=visited=   1

Max listed cells (non-wrapping 0..255): (8, 127, '+>>>>>>+[>+[-<++>]<<-]> (23, 8) non-wrapping (soft)')
Max listed cells (wrapping 0..255):     (24, 78, '+[+[>>+<+<-]>]> (15, 24) wrapping')

Cell-count distribution for ALL non-wrapping entries (0..255):
  {1: 15, 2: 241, 3: 93, 4: 252, 5: 250, 6: 93, 7: 12, 8: 3}
Cell-count distribution for ALL non-wrapping entries (128..255):
  {2: 128, 3: 91, 4: 170, 5: 182, 6: 83, 7: 8, 8: 2}
Cell-count of SHORTEST non-wrapping entry per n (128..255, any non-wrap):
  {5: 72, 6: 48, 7: 6, 8: 2}
Cell-count of SHORTEST strict non-soft non-wrapping entry per n (128..255):
  {4: 14, 5: 80, 6: 32, 7: 2}
Number of non-wrapping entries per n (128..255):
  {3: 14, 4: 28, 5: 36, 6: 27, 7: 17, 8: 5, 9: 1}
```

### 2.2 Cell-0 Event Trace, `claim/REPRODUCE.md` Cross-Check, and Comparable Table Entries

```text
PASS len=18 val=181 ptr=22 cells=24 steps=6795 tape=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29, 0, 181, 214]

outer_iters=403, steps=6795, c0_events=[(0, 0, '>', 0), (13, 13, ']', 0), (14, 14, '>', 0)]

Exact program in HTML: False
Over-255 non-wrapping entries parsed: 18, with non-zero residue: 0

n=78 wrap (15,24) -> val= 78 ptr= 23 visited= 24 steps= 14867 c0_w= 4 residue= {}
n=16 wrap (13,8) -> val= 16 ptr= 7 visited= 8 steps= 7624 c0_w= 0 residue= {5: 2}
n=117 wrap (15,14) -> val= 117 ptr= 12 visited= 14 steps= 18550 c0_w= 2 residue= {9: 116, 13: 22}
n=109 wrap (15,15) -> val= 109 ptr= 14 visited= 15 steps= 8617 c0_w= 2 residue= {6: 201, 9: 178, 12: 197}
```

*(Note on the single `n = 255` entry that failed `strict8`: `>+>++>+[->+++[-<++++>]<<]>- (27, 5) non-wrapping` reaches `256` before decrementing to `255`, so it is a mislabeled `(soft)` entry on the wiki itself; in `soft` mode it returns `255` cleanly. The single `listed != visited` mismatch across all 1407 valid entries in `0..255` is `n = 97: --[----->+<]>----- (18, 3) wrapping`, which visits 2 cells but is listed as 3.)*

---

## 3. Clause-by-Clause Literal Audit of the Full Success Criterion

Verbatim full success criterion (quoted from `claim/CLAIM.md`):
> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

| Clause | Literal Requirement | Independent Audit Result | Verdict |
|---|---|---|---|
| 1 | A Brainfuck string | `claim/object/program.bf` is 18 raw ASCII bytes `>+[>>++<+<[-<]>>]>`, strictly over `+-<>[]`, balanced brackets (`2<->16`, `10<->13`), no trailing newline, no I/O. | PASS |
| 2 | For some `n` listed on `Brainfuck_constants` | `n = 181` is listed in section `150-199` (`id="181"`) of `claim/table_evidence_brainfuck_constants.html`. | PASS |
| 3 | Re-fetched live immediately before claiming | `claim/scout_table.md` documents the human-side live fetch at `2026-11-29T11:54:08Z` (HTTP 200, plain `curl -sS -L`, 136,940 bytes, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`). The on-file HTML matches that exact byte count, SHA-256, `wgCurRevisionId = 160357`, and footer `This page was last edited on 25 June 2025, at 15:33.` (Offline skeptic verification checks the on-file snapshot; live-fetch provenance rests on `claim/scout_table.md`.) | PASS |
| 4 | Reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in wrapping category), starting at all zeros | Claimed in the `non-wrapping` category. Executed under strict unsigned 8-bit non-wrapping (`0 <= cell <= 255` at every step, unbounded right tape starting at `[0]`, `ptr = 0`). All cell values stay within `0..214`; zero underflows and zero overflows. Does not even require `(soft)` out-of-range values. | PASS |
| 5 | Halts with the pointer on a cell holding `n` (mod 256 rules exactly as page defines) | Halts cleanly in `6795` steps (`403` outer-loop iterations) at `final_ptr = 22` with `tape[22] = 181`. Identical execution in `strict8`, `soft`, and `wrap8`. | PASS |
| 6 | Never moves left of the start cell | `min_ptr = 0` throughout all 6795 steps; `<` is never executed at `ptr == 0`. Cell 0 is never modified (`0` writes) and read once at step 13 (`]`) as an unmodified zero-sentinel. | PASS |
| 7 | Instruction count strictly less than the smallest listed count for `n` in that category | Section `181` lists 5 non-wrapping entries: `(30, 2)`, `(29, 3)`, `(26, 4)`, `(25, 6)` strict non-soft, and `(23, 5)` `(soft)`. `18 < 23` (strictly shorter by 5 vs any non-wrapping entry including `(soft)`) and `18 < 25` (strictly shorter by 7 vs strict non-soft non-wrapping). The `> 255` clause does not apply (`181 <= 255`). | PASS |

**Full success criterion verdict:** **MET literally** — no hidden quantifier or stretched definition is needed.

---

## 4. Audit of Enumerated Partial Wins (Including `nonwrap-2cell-improvement` Slug-vs-Prose Nuance)

1. **`nonwrap-2cell-improvement`** — Verbatim prose: *"Improve any non-wrapping entry for n in 128..255."*
   - **Verbatim prose status:** **MET.** `n = 181` is in `128..255`, and length `18` strictly improves over every listed non-wrapping length for `n = 181` (`23` soft, `25` strict, `26`, `29`, `30`).
   - **Explicit ID-slug vs prose nuance (flagged):** The identifier slug contains `2cell`, whereas the verbatim prose imposes no 2-cell bound. Across `n in 128..255` on `claim/table_evidence_brainfuck_constants.html`, every `n` has a 2-cell non-wrapping entry (`128` entries at 2 cells out of `664` total non-wrapping entries in `128..255`: `{2: 128, 3: 91, 4: 170, 5: 182, 6: 83, 7: 8, 8: 2}`), and for `0 / 128` constants in `128..255` is the shortest non-wrapping entry a 2-cell program (shortest any non-wrapping cell counts are `{5: 72, 6: 48, 7: 6, 8: 2}`; shortest strict non-soft cell counts are `{4: 14, 5: 80, 6: 32, 7: 2}`). `claim/object/program.bf` uses **24 visited cells (`0..23`) / 23 modified cells (`1..23`)**, NOT 2 cells, and **does NOT improve the 2-cell entry `(30, 2)` at 2 cells**.
   - **Why this does not invalidate the claim:** The claim does NOT rely on a stretched partial-win reading; it satisfies the **full `brainfuck-constants-shorter` success criterion** directly (which places no upper bound on cell count and requires beating the smallest listed instruction count in the category). Both `claim/CLAIM.md` and `claim/object/metadata.json` tag `partial_win_id: nonwrap-2cell-improvement`; `confirmed_scope` explicitly discloses the `24` visited / `23` modified cell count and that the 2-cell `(30, 2)` entry is not improved at 2 cells.
2. **`exhaustive-optimality`** — Verbatim prose: *"An exhaustive search certificate (enumeration log + checker) proving the listed wrapping program is optimal for all n up to some length L (e.g. all programs of length <= 14), publishing optimality for a range of n."*
   - **Status:** **NOT MET / NOT CLAIMED.** No optimality certificate is provided for `n = 181` or any other constant; shorter non-wrapping programs of length `<= 17` are not ruled out.
3. **`over-255`** — Verbatim prose: *"A shorter program for one of the listed constants above 255."*
   - **Status:** **NOT MET / NOT CLAIMED.** `n = 181 <= 255`.

---

## 5. Pitfall, Convention, Subsumption, and Null-Model Audit

### 5.1 Left-of-Start and Cell-0 Zero-Sentinel Convention
- Verbatim page rule: *"By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location."*
- `claim/object/program.bf` never moves left of cell 0 (`min_ptr = 0`). Cell 0 is visited twice (initial start at step 0; arrival via `<` at step 12), read once at step 13 (`]` testing `tape[0] == 0`), and written `0` times (`cell0_writes = 0`).
- Page-wide audit confirms this exact unmodified cell-0 zero-sentinel pattern is standard on the page: **557 / 959 (58.1%)** of listed non-wrapping entries in `0..255` (and **654 / 1407 = 46.5%** overall), including entries #3 (`(26, 4)`), #4 (`(25, 6)`), and #5 (`(23, 5) (soft)`) of section `181` itself, use cell 0 as an unmodified zero-sentinel.
- Cell-count reporting convention: **959 / 959 (100.0%)** of valid listed non-wrapping entries in `0..255` report `cells_visited` (including an unmodified cell-0 sentinel), matching `cells_used: 24` in `claim/object/metadata.json` (`23` modified cells `1..23` also transparently reported).

### 5.2 Wrapping vs Non-Wrapping vs `(soft)` Category Separation
- `claim/object/program.bf` stays strictly in `0..214` (never wraps, never goes negative or above 255), so it qualifies for the strictest non-wrapping category (non-soft).
- It beats both the shortest `(soft)` non-wrapping entry (`23`, by 5 instructions) and the shortest strict non-soft non-wrapping entry (`25`, by 7 instructions) for `n = 181`.
- The wrapping category (`16` instructions, `-[>-<-------]>--`) is completely separate and explicitly disclaimed.

### 5.3 Final Pointer Position (`ptr = 22`)
- At halt, `ptr = 22` and `tape[22] = 181`.
- Halting at `ptr > 0` is the norm on the esolangs.org page: **1222 / 1407 (86.9%)** of all listed `0..255` entries (**800 / 959 = 83.4%** of non-wrapping entries; **422 / 448 = 94.2%** of wrapping entries; 5 of 6 entries in section `181`) halt at `ptr > 0`, with listed entries halting up to `ptr = 23` (`n = 78`, `(15, 24) wrapping`).

### 5.4 Non-Zero Residue Cells at Halt (`cell 20 = 29`, `cell 23 = 214`) — Key Subtle Audit
- `claim/object/program.bf` halts with `tape = [0]*20 + [29, 0, 181, 214]`, leaving two non-zero residue cells: `cell 20 = 29` (left of `ptr = 22`) and `cell 23 = 214` (right of `ptr = 22`).
- **Rule audit:** All 29 paragraph blocks in the body of `claim/table_evidence_brainfuck_constants.html` and the full verbatim bank statement, success criterion, and pitfalls in `claim/CLAIM.md` were audited. **Neither the esolangs.org page nor the bank criterion prohibits non-zero residue cells to the right of cell 0 at halt.**
- **Empirical page audit:** Exactly **24** listed entries in `0..255` on `claim/table_evidence_brainfuck_constants.html` leave non-zero residue cells at halt, including `n = 16: >+[>-[-<]>>]> (13, 8) wrapping` (`ptr = 7`, `residue = {5: 2}`, unmodified cell-0 zero-sentinel), `n = 109: +[->-[<]>+>--]> (15, 15) wrapping` (`ptr = 14`, `residue = {6: 201, 9: 178, 12: 197}`), and `n = 117: +[->>-[-<+<]>]> (15, 14) wrapping` (`ptr = 12`, `residue = {9: 116, 13: 22}`, leaving residue on both sides of `final_ptr`, structurally matching `n = 181`).
- **Disclosed nuance:** All 24 currently listed residue-leaving entries in `0..255` occur in the `wrapping` category (`24 / 448 = 5.4%`), whereas `0 / 959 (0.0%)` of currently listed `non-wrapping` entries in `0..255` (and `0 / 18` in `Over 255`) leave residue — an artifact of prior non-wrapping entries coming from factoring/power-series templates rather than a page rule. Because the page states one unified specification across categories and accepts residue-leaving programs, this is strictly permissible under the criterion, and the exact residue (`cell 20 = 29`, `cell 23 = 214`) is explicitly reported in `confirmed_scope`.

### 5.5 Halting, Cell Count, Subsumption, and Null-Model Check
- **Halting / step count:** `6795` steps (`403` outer-loop iterations) is modest and well below listed entries such as `n = 78` (`14867` steps) and `n = 117` (`18550` steps).
- **Cell count:** `24` visited cells exceeds the previous non-wrapping maximum on the page (`8` cells for `n = 127, 221, 252`), equals the existing overall page maximum (`24` cells for `n = 78` wrapping), and is explicitly permitted by the criterion's unbounded right tape and instruction-count-only minimization rule.
- **Subsumption:** The program `>+[>>++<+<[-<]>>]>` does not appear anywhere in `claim/table_evidence_brainfuck_constants.html`. Per `claim/scout_table.md`, the only prior `brainfuck-constants-shorter` PR in the repository is PR #926 (`n = 114514`, `over-255`), so `n = 181` is not subsumed.
- **Null-model / non-triviality:** Against naive unary (`181` instructions), 2-cell factored encoding (`30` instructions), and the best previously listed non-wrapping entries (`25` strict / `23` soft), an 18-instruction strict non-wrapping witness achieves a 5-instruction (21.7%) reduction over the best `(soft)` entry and a 7-instruction (28.0%) reduction over the best strict entry without any semantic shortcut, overflow/underflow, or tape violation.

---

## 6. Final Verdict

Every clause of the full `brainfuck-constants-shorter` success criterion is satisfied literally and verified independently against `claim/object/program.bf` and `claim/table_evidence_brainfuck_constants.html`. All subtleties (24 visited / 23 modified cells vs the `2cell` slug in `nonwrap-2cell-improvement`, unmodified cell-0 zero-sentinel, `final_ptr = 22`, non-zero residue cells `cell 20 = 29` and `cell 23 = 214`, non-optimality, and separation from the wrapping category) are explicitly bounded in `confirmed_scope`. This is a genuine, non-subsumed win.

pass: true
