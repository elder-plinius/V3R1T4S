# Novelty Review: `brainfuck-constants-shorter` (`n = 176`, strict non-wrapping, 18 instructions)

context: subagent
role: NOVELTY skeptic (independent fresh context)
claim_dir: `claim/`
object: `claim/object/program.bf` (`>++[>++++<[-<]>>]>`, 18 bytes)
target_table: `https://esolangs.org/wiki/Brainfuck_constants`

## 1. Snapshot Integrity & Primary Table Audit

No live `curl` fetch of `https://esolangs.org/wiki/Brainfuck_constants` was repeated because the execution sandbox has no network access; per panel instructions, this audit uses the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` (recorded in `claim/scout_table.md` as fetched via single plain `curl -sS -L` at `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes) and verifies its integrity directly against both embedded MediaWiki metadata and the prior repo record in `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`.

### Checksums & byte sizes (run from `claims/n176/`)

```text
$ sha256sum claim/table_evidence_brainfuck_constants.html claim/object/program.bf claim/object/metadata.json claim/CLAIM.md claim/scout_table.md && wc -c claim/table_evidence_brainfuck_constants.html claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e  claim/object/program.bf
da60176c6fdacc4e0df32bad8928a50eb633bd07fc33166a35a6f754c638def9  claim/object/metadata.json
9400c42e7c5ee345b1fbe4687cfada016dc3b657ee74cd786f91a41bc4f7923e  claim/CLAIM.md
b6fe40c22b9aec91d6157411f76d5175c081dcd672c7fb9c82e340d7c38b2ce3  claim/scout_table.md
136940 claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136958 total
```

### HTML metadata extraction

```text
bytes: 136940
sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
<title>.*?</title> -> ['<title>Brainfuck constants - Esolang</title>']
<link rel="canonical"[^>]*> -> ['<link rel="canonical" href="https://esolangs.org/wiki/Brainfuck_constants">']
"wgCurRevisionId":\d+ -> ['"wgCurRevisionId":160357']
"wgRevisionId":\d+ -> ['"wgRevisionId":160357']
oldid=\d+ -> ['oldid=160357', 'oldid=160357', 'oldid=160357']
footer-info-lastmod">.*?</li> -> ['footer-info-lastmod"> This page was last edited on 25 June 2025, at 15:33.</li>']
```

### Cross-check against existing repo record

In `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`:
- URL: `https://esolangs.org/wiki/Brainfuck_constants`
- Fetched `2026-11-03T19:45:41Z` (and re-fetched byte-identically by three independent skeptics on `2026-11-03`), HTTP 200
- Size: `136940 bytes`
- SHA-256: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`
- Page last edited: `25 June 2025, 15:33 (oldid 160357)`

The on-file `2026-11-29T11:54:08Z` snapshot matches the previously verified live table byte-for-byte (`sha256` and revision `160357`), confirming integrity and confirming no newer edit had landed on the primary table between `2026-11-03` and `2026-11-29`.

---

## 2. Independent Verification of the Claimed Program

Running an independent inline Python 3 Brainfuck interpreter enforcing strict 8-bit non-wrapping semantics (`0 <= tape[i] <= 255` at every step, `ptr >= 0` at every step, unbounded right tape initialized to zero, pure `+-<>[]` bytes):

```text
code='>++[>++++<[-<]>>]>' len=18 sha256=075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e
halt_val=176 ptr=9 cells_visited=10 max_ptr=9 cells_modified=9 ([1, 2, 3, 4, 5, 6, 7, 8, 9])
min_val=0 max_val=176 steps=1456
final_tape=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
ALL METADATA FIELDS MATCH INDEPENDENT EXECUTION
```

Outer-loop trace confirms the mechanism: `>++[>++++<[-<]>>]>` runs 92 outer-loop iterations over a sliding positive window bounded on the left by a zero sentinel (`tape[0]` is read as zero and never modified, `ptr` never goes below `0`, and values never leave `0..176`):

```text
outer iter   1 step=   4 ptr=1 tape=[0, 2]
outer iter   2 step=  17 ptr=2 tape=[0, 1, 4]
outer iter   3 step=  33 ptr=2 tape=[0, 0, 3, 4]
outer iter   4 step=  46 ptr=3 tape=[0, 0, 2, 8]
outer iter   5 step=  62 ptr=3 tape=[0, 0, 1, 7, 4]
outer iter   6 step=  78 ptr=3 tape=[0, 0, 0, 6, 8]
outer iter  85 step=1327 ptr=8 tape=[0, 0, 0, 0, 0, 0, 0, 25, 8, 144]
outer iter  91 step=1423 ptr=8 tape=[0, 0, 0, 0, 0, 0, 0, 19, 2, 168]
outer iter  92 step=1439 ptr=8 tape=[0, 0, 0, 0, 0, 0, 0, 18, 1, 172]
TOTAL outer iterations=92, steps=1456, final_ptr=9, val=176, tape=[0, 0, 0, 0, 0, 0, 0, 17, 0, 176]
```

---

## 3. Full Table Parse: `n = 176`, Neighbours `173..179`, and Global `128..255` Stats

Parsing `claim/table_evidence_brainfuck_constants.html` completely extracted all `1429` table entries (`713` strict non-wrapping, `267` soft non-wrapping, `448` wrapping, plus `1` unlabelled entry in section `257`) and `22` additional BF snippets across the `Algorithms` (`Power Series`, `Free-form Series`, `Perfect Powers`) and `>255` sections.

### All listed entries for `n = 176` (independently executed)

```text
=== INDEPENDENT EXECUTION OF ALL n=176 ENTRIES ===
  +++++[>+++++<-]>[<+++++++>-]<+  decl=(30, 2) actual_len=30 cat='non-wrapping'
    strict: ('OK', {'val': 176, 'ptr': 0, 'cells': 2, 'min': 0, 'max': 176, 'steps': 330})
    soft:   ('OK', {'val': 176, 'ptr': 0, 'cells': 2, 'min': 0, 'max': 176, 'steps': 330})
    wrap:   ('OK', {'val': 176, 'ptr': 0, 'cells': 2, 'min': 0, 'max': 176, 'steps': 330})
  >+>+[>+++[-<+++++++>]<<]>  decl=(25, 4) actual_len=25 cat='non-wrapping'
    strict: ('OK', {'val': 176, 'ptr': 1, 'cells': 4, 'min': 0, 'max': 176, 'steps': 330})
    soft:   ('OK', {'val': 176, 'ptr': 1, 'cells': 4, 'min': 0, 'max': 176, 'steps': 330})
    wrap:   ('OK', {'val': 176, 'ptr': 1, 'cells': 4, 'min': 0, 'max': 176, 'steps': 330})
  >+>->+[>+[-<+++++>]<<]>  decl=(23, 5) actual_len=23 cat='non-wrapping (soft)'
    strict: ('UNDERFLOW', None)
    soft:   ('OK', {'val': 176, 'ptr': 1, 'cells': 5, 'min': -1, 'max': 176, 'steps': 413})
    wrap:   ('OK', {'val': 176, 'ptr': 1, 'cells': 5, 'min': 0, 'max': 176, 'steps': 413})
  -[>-<---]>+++++  decl=(15, 2) actual_len=15 cat='wrapping'
    strict: ('UNDERFLOW', None)
    soft:   ('TIMEOUT', None)
    wrap:   ('OK', {'val': 176, 'ptr': 1, 'cells': 2, 'min': 0, 'max': 176, 'steps': 603})
  +[->--[--<]>]>  decl=(14, 3) actual_len=14 cat='wrapping'
    strict: ('UNDERFLOW', None)
    soft:   ('TIMEOUT', None)
    wrap:   ('OK', {'val': 176, 'ptr': 2, 'cells': 3, 'min': 0, 'max': 1, 'steps': 1274})
```

The claimed strict non-wrapping program has length **18**, which strictly beats:
- the shortest listed strict non-wrapping entry for `n = 176` (`25`, margin **-7 instructions**), and
- the shortest listed soft non-wrapping entry for `n = 176` (`23`, margin **-5 instructions**).

### Neighbouring cells `n = 173..179`

```text
=== 173 ===
+++++[>+++++<-]>[<+++++++>-]<-- (31, 2) non-wrapping
+++[->[->++<]>+[-<+++>]<+<]>+ (29, 3) non-wrapping
>+>+[>++++[-<++++++>]<<]>-- (27, 4) non-wrapping
>+>++>+>+<[>+[-<++++>]<<]> (26, 5) non-wrapping
>->+[>++++[-<++++++>]<<]> (25, 4) non-wrapping (soft)
>-->->+[>+[-<+++++>]<<]> (24, 5) non-wrapping (soft)
-[>-<---]>++ (12, 2) wrapping
=== 174 ===
+++++[>+++++<-]>[<+++++++>-]<- (30, 2) non-wrapping
>+>+[>++++[-<++++++>]<<]>- (26, 4) non-wrapping
>+>++>+>+[+>[-<++++>]<<]> (25, 6) non-wrapping
>->+[>+++[-<+++++++>]<<]> (25, 4) non-wrapping (soft)
>->->+[>+[-<+++++>]<<]> (23, 5) non-wrapping (soft)
-[>-<---]>+++ (13, 2) wrapping
=== 175 ===
+++++[>+++++<-]>[<+++++++>-]< (29, 2) non-wrapping
>+>+[>++++[-<++++++>]<<]> (25, 4) non-wrapping
>->-->+[>++[-<++++>]<<]> (24, 5) non-wrapping (soft)
-[>-<---]>++++ (14, 2) wrapping
=== 176 ===
+++++[>+++++<-]>[<+++++++>-]<+ (30, 2) non-wrapping
>+>+[>+++[-<+++++++>]<<]> (25, 4) non-wrapping
>+>->+[>+[-<+++++>]<<]> (23, 5) non-wrapping (soft)
-[>-<---]>+++++ (15, 2) wrapping
+[->--[--<]>]> (14, 3) wrapping
=== 177 ===
+++++[>+++++<-]>[<+++++++>-]<++ (31, 2) non-wrapping
>++>+[>+++[-<+++++++>]<<]> (26, 4) non-wrapping
>++>->+[>+[-<+++++>]<<]> (24, 5) non-wrapping (soft)
-[>-<---]>++++++ (16, 2) wrapping
+[->--[--<]>]>+ (15, 3) wrapping
=== 178 ===
+++++[>++++++<-]>[<++++++>-]<-- (31, 2) non-wrapping
++[->++[->+++<]>[-<+++>]<<]>-- (30, 3) non-wrapping
>+++>+[>+++[-<+++++++>]<<]> (27, 4) non-wrapping
>+>+>++[>++++[-<+++>]<<]> (25, 5) non-wrapping
>+>+>-[+>++[-<++++>]<<]> (24, 5) non-wrapping (soft)
-[>-<---]>+++++++ (17, 2) wrapping
+[->--[--<]>]>++ (16, 3) wrapping
-[-[>>-<-<+]>]> (15, 24) wrapping
=== 179 ===
+++++[>++++++<-]>[<++++++>-]<- (30, 2) non-wrapping
++[->++[->+++<]>[-<+++>]<<]>- (29, 3) non-wrapping
>+>++[++>++[-<++++++++>]<<]> (28, 4) non-wrapping
>+>+>+++[++>+[-<++++>]<<]> (26, 5) non-wrapping
>->++[>++++[-<++++++>]<<]> (26, 4) non-wrapping (soft)
>->->+[>++[-<++++>]<<]> (23, 5) non-wrapping (soft)
-[>-<---]>++++++++ (18, 2) wrapping
+[->--[--<]>]>+++ (17, 3) wrapping
>---[[+<]>>++]< (15, 4) wrapping
```

### Global non-wrapping statistics across `n = 128..255`

```text
=== GLOBAL NON-WRAPPING STATS FOR n in 128..255 ===
Count of cells in 128..255 with non-wrapping entries: 128 (strict: 128)
Any non-wrapping (incl soft): min=22, max=25, median=24
Strict non-wrapping only:     min=23, max=27, median=25
Shortest non-wrapping entries in 128..255 (<= 21):
(none)
```

No published non-wrapping entry anywhere in `128..255` (strict or soft) has length `<= 21`. At length `18`, the claimed strict non-wrapping program is 4 instructions shorter than the shortest listed non-wrapping entry in the entire `128..255` range.

---

## 4. Structural Comparison & Edit-Closure Audit

### Structural & skeleton comparison across the entire page

```text
Target: >++[>++++<[-<]>>]>
  collapse_pm:          >+[>+<[-<]>>]>
  collapse_pm_unsigned: >P[>P<[P<]>>]>
  skel_ctrl (<>[]):     >[><[<]>>]>
Substring '[-<]': non-wrap=0, wrap=36, alg/other=0
Substring '[+<]': non-wrap=0, wrap=36, alg/other=0
Substring '[<]': non-wrap=0, wrap=56, alg/other=0

Matches for collapse_pm == '>+[>+<[-<]>>]>' (or sign-flipped '>-[>-<[+<]>>]>'): (none)
Matches for collapse_pm_unsigned == '>P[>P<[P<]>>]>' (or without leading '>'): (none)
Matches for skel_ctrl == '>[><[<]>>]>': (none)
Matches for skel_ctrl.lstrip('>') == '[><[<]>>]>': (none)

Matches for skel_ctrl containing '[><[<]>>]' or '[><[<]>]':
  [38] >--[>+<--[-<]>]> (wrapping) skel=>[><[<]>]>
  [218] >++[>-<++[+<]>]> (wrapping) skel=>[><[<]>]>

Nearest by Levenshtein (ALL non-wrapping (strict+soft)):
  Raw min dist = 7; top 5:
    d=7 [15] +++[>+++++<-]> (len=14, non-wrapping)
    d=7 [16] ++++[>++++<-]> (len=14, non-wrapping)
    d=7 [17] ++++[>++++<-]>+ (len=15, non-wrapping)
    d=7 [18] +++[>++++++<-]> (len=15, non-wrapping)
    d=7 [21] +++[>+++++++<-]> (len=16, non-wrapping)
  Sign-flipped min dist = 11; top 2:
    d=11 [67] >+>->-[>++[-<+++>]<<]> (len=22, non-wrapping (soft))
    d=11 [83] >->->+[>++[-<+++>]<<]> (len=22, non-wrapping (soft))

Nearest by Levenshtein (ALL wrapping):
  Raw min dist = 5; top 5:
    d=5 [218] >++[>-<++[+<]>]> (len=16, wrapping)
    d=6 [16] >+[>-[-<]>>]> (len=13, wrapping)
    d=6 [35] >+[++<[-<]>>+]< (len=15, wrapping)
    d=6 [113] -[+>+++++[<]>+]> (len=16, wrapping)
    d=7 [240] >-[>+[+<]>>]> (len=13, wrapping)
  Sign-flipped min dist = 5; top 3:
    d=5 [38] >--[>+<--[-<]>]> (len=16, wrapping)
    d=6 [240] >-[>+[+<]>>]> (len=13, wrapping)
    d=6 [221] >-[--<[+<]>>-]< (len=15, wrapping)
```

Key structural observations:
- Every published non-wrapping entry (980 entries total) and every `Algorithms` snippet (`Power Series`, `Free-form Series`, `Perfect Powers`) has **zero** occurrences of `[-<]`, `[+<]`, or `[<]`. All published non-wrapping entries use Horner/power-series/factoring loops (`[>k+<-]>`, `[<k+>-]<`, `[>a[-<b+>]<<]>`, etc.).
- Across the entire 1,429-entry page (including all 448 wrapping entries), **zero** entries share either the `+/-`-collapsed skeleton `>+[>+<[-<]>>]>`, the unsigned skeleton `>P[>P<[P<]>>]>`, or the control-flow (`<>[]`) skeleton `>[><[<]>>]>` (with or without leading `>`).
- Even the closest wrapping entries (`[218] >++[>-<++[+<]>]>` at Levenshtein distance 5, and `[16] >+[>-[-<]>>]>` at Levenshtein distance 6) have different control-flow skeletons (`>[><[<]>]>` and `>[>[<]>>]>`, respectively) and rely fundamentally on 8-bit modular underflow/wrapping.

### Computational edit-closure enumeration

To verify that no trivial edit or combination of trivial edits of any published entry reaches `>++[>++++<[-<]>>]>` or any non-wrapping solution for `n = 176` of length `<= 18` (or even `< 23` / `< 25`), an independent Python 3 script enumerated the closure under:
- identity, sign-flip (`+` <-> `-`), direction-mirror (`<` <-> `>`), and their composition;
- `>` prefix shifts (strip leading `>`, or prepend `>` / `>>`);
- 1-char and 2-char non-bracket deletions;
- local numerical polishes (trailing `+/-` adjustments in `[-4..+4]`, single `+/-` run deltas in `[-4..+4]`, pairwise `+/-` run deltas in `[-2..+2]`);
- propagation-rule edits on in-loop `+/-` runs combined with trailing polishes (`[-2..+2]` in-loop + `[-3..+3]` trailing).

Every candidate of length `<= 24` with balanced brackets was executed in both strict and soft non-wrapping modes, with any hit returning `176` re-verified by an un-optimized step-by-step interpreter:

```text
=== GROUP A: n=173..179 non-wrapping (strict+soft) (seeds=31) ===
  Total unique closure candidates: 135246 (tested len<=24: 27694)
  Claimed target '>++[>++++<[-<]>>]>' reached? False
  Shortest strict non-wrapping reaching 176 (len<=24): []
  Shortest soft   non-wrapping reaching 176 (len<=24): [(23, '>+>->+[>+[-<+++++>]<<]>'), (24, '>->+>-[+>++[-<++++>]<<]>'), (24, '>>+>->+[>+[-<+++++>]<<]>')]
  Count strict len<=18: 0, len<23: 0, len<25: 0
  Count soft   len<=18: 0, len<23: 0, len<25: 3
=== GROUP B: ALL published non-wrapping (entire page) (seeds=980) ===
  Total unique closure candidates: 2803965 (tested len<=24: 586949)
  Claimed target '>++[>++++<[-<]>>]>' reached? False
  Shortest strict non-wrapping reaching 176 (len<=24): []
  Shortest soft   non-wrapping reaching 176 (len<=24): [(23, '>+>->+[>+[-<+++++>]<<]>'), (24, '>+>->->+[+>+[-<+++>]<<]>'), (24, '>->+>-[+>++[-<++++>]<<]>'), (24, '>>+>->+[>+[-<+++++>]<<]>')]
  Count strict len<=18: 0, len<23: 0, len<25: 0
  Count soft   len<=18: 0, len<23: 0, len<25: 4
=== GROUP C1: Wrapping entries containing '[-<]', '[+<]', or '[<]' (seeds=128) ===
  Total unique closure candidates: 164658 (tested len<=24: 164658)
  Claimed target '>++[>++++<[-<]>>]>' reached? False
  Shortest strict non-wrapping reaching 176 (len<=24): []
  Shortest soft   non-wrapping reaching 176 (len<=24): []
  Count strict len<=18: 0, len<23: 0, len<25: 0
  Count soft   len<=18: 0, len<23: 0, len<25: 0
=== GROUP C2: ALL published wrapping (entire page) (seeds=448) ===
  Total unique closure candidates: 389879 (tested len<=24: 389337)
  Claimed target '>++[>++++<[-<]>>]>' reached? False
  Shortest strict non-wrapping reaching 176 (len<=24): []
  Shortest soft   non-wrapping reaching 176 (len<=24): []
  Count strict len<=18: 0, len<23: 0, len<25: 0
  Count soft   len<=18: 0, len<23: 0, len<25: 0
```

Across over 3.19 million edit-closure candidates spanning all 980 published non-wrapping entries and all 448 published wrapping entries:
- `>++[>++++<[-<]>>]>` is **never reached**.
- **Zero** strict non-wrapping candidates of length `< 25` produce `176`.
- **Zero** soft non-wrapping candidates of length `< 23` produce `176` (the only length-23 hit is the already-published soft entry `>+>->+[>+[-<+++++>]<<]>` itself).

---

## 5. Repository Records, Pull Requests, and Literature/Code Search (Last 24 Months)

### Local repository check (`repo/TROPHY_CASE.md` and `repo/known-knowns/`)

- `repo/TROPHY_CASE.md` (53 rows across 7 families) contains no entries for `brainfuck-constants-shorter` or `n = 176`.
- `repo/known-knowns/brainfuck-constants-shorter/` contains exactly one prior claim: `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` (`n = 114514`, partial win `over-255`, 41 instructions, tape-hungry fold `>++>+++>+++>+++>+>++>++>+[>+[-<++++>]<<]>`). It targets a different constant (`114514`) and uses a completely different construction family.
- `grep -rn "176\|nonwrap\|\[-<\]" repo/TROPHY_CASE.md repo/known-knowns/brainfuck-constants-shorter/` returned no matches for `n = 176` or any `[-<]` non-wrapping construction (only incidental occurrences of `2176` and `402,176`).

### GitHub PR check and web/literature search

- On-file live GitHub PR audit in `claim/scout_table.md` (`elder-plinius/V3R1T4S`, checked `2026-11-29`): only PR #926 (merged `2026-11-17T10:00:17Z`, adding `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` for `n = 114514`) exists; no other open or closed PRs target `brainfuck-constants-shorter` or `n = 176`.
- Targeted web searches (covering the last 24 months across Esolang wiki / `Talk:Brainfuck_constants` / `Crunchfuck`, `rdebath`/`crunchingbrains`, GitHub repositories, Code Golf Stack Exchange, and `elder-plinius/V3R1T4S` without fetching `esolangs.org/wiki/Brainfuck_constants` via `curl`) found no prior publication of `>++[>++++<[-<]>>]>` and no published non-wrapping program for `n = 176` shorter than `23` (soft) / `25` (strict).

---

## 6. Verdict

1. The claimed object `>++[>++++<[-<]>>]>` (18 instructions) is independently verified to halt in strict 8-bit non-wrapping mode (`0 <= cell <= 255`, `ptr >= 0`) with `tape[9] = 176`.
2. It strictly beats every listed non-wrapping entry for `n = 176` on the verified primary table (`23` soft by `-5`, `25` strict by `-7`), and in fact strictly beats every listed non-wrapping entry across all `n in 128..255` (`min = 22` soft / `23` strict).
3. It is structurally novel: its `[-<]` backward-decrementing sliding-window mechanism and control-flow skeleton `>[><[<]>>]>` do not appear anywhere in the 980 published non-wrapping entries, the 448 published wrapping entries, or the `Algorithms` section, and it is unreachable under extensive trivial edit-closure (3.19M+ candidates) from any published entry.
4. No prior conflicting record exists in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, GitHub PRs, or recent literature/code searches.

pass: true
