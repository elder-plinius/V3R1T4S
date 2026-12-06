# REPRODUCE Skeptic Report — `n = 100` (`brainfuck-constants-shorter`)

context: subagent
role: REPRODUCE skeptic (isolated session)
scope: `claim/` directory only (no network access)

> Path note (added 2026-12-04): the `claim/...` paths quoted in this report are the original run paths from the panel session and are not shipped paths. In this package, `claim/object/program.bf` is `object/program.bf` and `claim/object/metadata.json` is `object/metadata.json`; `claim/table_evidence_brainfuck_constants.html` is not included (the live table is https://esolangs.org/wiki/Brainfuck_constants).

## 1. Quoted Definitions (Before Reading `claim/REPRODUCE.md` or `claim/scout_table.md`)

### Verbatim success criterion (from `claim/CLAIM.md`)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

### Verbatim page conventions (from `claim/table_evidence_brainfuck_constants.html`)

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken.  Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero.  Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

## 2. Independent Checker Verification

Before opening `claim/REPRODUCE.md` or `claim/scout_table.md`, an independent Python 3 checker was written from the definitions above and run from `claim/` against `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`.

### Command (executed with working directory `claim/`)

```bash
python3 -c '
import hashlib, html, json, re

raw_prog = open("object/program.bf", "rb").read()
prog_sha256 = hashlib.sha256(raw_prog).hexdigest()
prog_str = raw_prog.decode("ascii")
allowed = set("+-<>[]")
bad_chars = sorted(set(prog_str) - allowed)

def build_brackets(code):
    stack = []
    match = {}
    for i, ch in enumerate(code):
        if ch == "[":
            stack.append(i)
        elif ch == "]":
            if not stack:
                raise ValueError(f"Unmatched ] at {i}")
            j = stack.pop()
            match[j] = i
            match[i] = j
    if stack:
        raise ValueError(f"Unmatched [ at {stack}")
    return match

match_map = build_brackets(prog_str)
print("=== 1. PROGRAM FILE CHECK ===")
print("raw_bytes:", repr(raw_prog))
print("byte_length:", len(raw_prog))
print("has_whitespace_or_newline:", any(c.isspace() for c in prog_str))
print("invalid_chars:", bad_chars)
print("balanced_brackets: True", sorted((k, v) for k, v in match_map.items() if k < v))
print("program_sha256:", prog_sha256)

raw_html = open("table_evidence_brainfuck_constants.html", "rb").read()
html_sha256 = hashlib.sha256(raw_html).hexdigest()
print("\n=== 2. HTML EVIDENCE CHECK ===")
print("html_byte_size:", len(raw_html))
print("html_sha256:", html_sha256)

def run_bf(code, mode="non-wrapping", step_limit=10_000_000):
    bm = build_brackets(code)
    tape = [0]
    ptr = 0
    ip = 0
    steps = 0
    min_val = 0
    max_val = 0
    min_ptr = 0
    max_ptr = 0
    left_of_origin = False
    n_code = len(code)
    while ip < n_code:
        if steps >= step_limit:
            raise RuntimeError(f"Step limit {step_limit} exceeded")
        op = code[ip]
        steps += 1
        if op == "+":
            if mode == "wrapping":
                tape[ptr] = (tape[ptr] + 1) % 256
            elif mode == "non-wrapping":
                tape[ptr] += 1
                if tape[ptr] > 255:
                    raise RuntimeError(f"Overflow >255 at step {steps}, ip={ip}, ptr={ptr}")
            elif mode == "soft":
                tape[ptr] += 1
            else:
                raise ValueError(mode)
            if tape[ptr] > max_val: max_val = tape[ptr]
            if tape[ptr] < min_val: min_val = tape[ptr]
        elif op == "-":
            if mode == "wrapping":
                tape[ptr] = (tape[ptr] - 1) % 256
            elif mode == "non-wrapping":
                tape[ptr] -= 1
                if tape[ptr] < 0:
                    raise RuntimeError(f"Underflow <0 at step {steps}, ip={ip}, ptr={ptr}")
            elif mode == "soft":
                tape[ptr] -= 1
            else:
                raise ValueError(mode)
            if tape[ptr] > max_val: max_val = tape[ptr]
            if tape[ptr] < min_val: min_val = tape[ptr]
        elif op == ">":
            ptr += 1
            if ptr >= len(tape):
                tape.append(0)
            if ptr > max_ptr: max_ptr = ptr
        elif op == "<":
            ptr -= 1
            if ptr < min_ptr: min_ptr = ptr
            if ptr < 0:
                left_of_origin = True
                raise RuntimeError(f"Moved left of origin at step {steps}, ip={ip}")
        elif op == "[":
            if tape[ptr] == 0:
                ip = bm[ip]
        elif op == "]":
            if tape[ptr] != 0:
                ip = bm[ip]
        else:
            raise RuntimeError(f"Unexpected instruction {op!r}")
        ip += 1
    return {
        "length": len(code),
        "value": tape[ptr],
        "final_ptr": ptr,
        "cells_used": max_ptr + 1,
        "final_tape": tape,
        "min_cell_value": min_val,
        "max_cell_value": max_val,
        "min_ptr": min_ptr,
        "max_ptr": max_ptr,
        "left_of_origin": left_of_origin,
        "steps": steps,
    }
# ... (executes program twice for determinism, checks metadata.json, parses & executes section 100)
'
```

### Observed output

```text
=== 1. PROGRAM FILE CHECK ===
raw_bytes: b'+[>+++++<-[-<]>]>'
byte_length: 17
has_whitespace_or_newline: False
invalid_chars: []
balanced_brackets: True [(1, 15), (10, 13)]
program_sha256: 7be1c6610df40f33cda5a0f650b3ca77e68d53e2f68c7ad87d8aa91fff74a71e

=== 2. HTML EVIDENCE CHECK ===
html_byte_size: 136940
html_sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4

=== 3. EXECUTION & DETERMINISM CHECK ===
deterministic: True
length: 17
value: 100
final_ptr: 4
cells_used: 5
final_tape: [0, 0, 0, 0, 100]
min_cell_value: 0
max_cell_value: 100
min_ptr: 0
max_ptr: 4
left_of_origin: False
steps: 442

=== 4. METADATA CHECK ===
  target_id: match=True (observed='brainfuck-constants-shorter', metadata='brainfuck-constants-shorter')
  claim_level: match=True (observed='solution_claim', metadata='solution_claim')
  category: match=True (observed='non-wrapping', metadata='non-wrapping')
  n: match=True (observed=100, metadata=100)
  program: match=True (observed='+[>+++++<-[-<]>]>', metadata='+[>+++++<-[-<]>]>')
  length: match=True (observed=17, metadata=17)
  cells_used: match=True (observed=5, metadata=5)
  final_ptr: match=True (observed=4, metadata=4)
  final_tape: match=True (observed=[0, 0, 0, 0, 100], metadata=[0, 0, 0, 0, 100])
  min_cell_value: match=True (observed=0, metadata=0)
  max_cell_value: match=True (observed=100, metadata=100)
  steps: match=True (observed=442, metadata=442)
  left_of_origin: match=True (observed=False, metadata=False)
  live_table_sha256: match=True (observed='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4', metadata='d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4')
all_execution_and_hash_metadata_match: True
unverifiable_offline_metadata: {'live_table_fetch_utc': '2026-11-29T11:54:08Z', 'live_table_http_status': 200}

=== 5. HTML SECTION 100 PARSE & VERIFICATION ===
headings_matching_100: ['100']
section_100_match_count: 1
  entry: ++++++++++[>++++++++++<-]> | listed=(26, 2) non-wrapping
    exec -> val=100 (ok=True), len=26 (ok=True), cells=2 (ok=True), ptr=1, min=0, max=100, steps=152, left=False
  entry: >+>+[>+[-<+++++++++>]<<]> | listed=(25, 4) non-wrapping
    exec -> val=100 (ok=True), len=25 (ok=True), cells=4 (ok=True), ptr=1, min=0, max=100, steps=174, left=False
  entry: >+>+>++[>++[-<+++>]<<]> | listed=(23, 5) non-wrapping
    exec -> val=100 (ok=True), len=23 (ok=True), cells=5 (ok=True), ptr=1, min=0, max=100, steps=345, left=False
  entry: -[>++<-----]>-- | listed=(15, 2) wrapping
    exec -> val=100 (ok=True), len=15 (ok=True), cells=2 (ok=True), ptr=1, min=0, max=255, steps=515, left=False
smallest_nonwrap_any: 23 (metadata=23, match=True)
smallest_nonwrap_nonsoft: 23 (metadata=23, match=True)
strictly_shorter_than_any: 17 < 23 -> True
strictly_shorter_than_nonsoft: 17 < 23 -> True
```

### HTML snapshot metadata check

```text
canonical: ['https://esolangs.org/wiki/Brainfuck_constants']
wgCurRevisionId: ['160357']
wgRevisionId: ['160357']
permalink: ['160357', '160357', '160357']
lastmod: [' This page was last edited on 25 June 2025, at 15:33.']
```

All four listed entries for `n = 100` in `claim/table_evidence_brainfuck_constants.html` execute cleanly in their respective category modes and reproduce `val = 100` with exact listed lengths and cell counts. There are no `(soft)` entries for `n = 100`; the smallest listed non-wrapping count (both any and non-soft) is `23`, which `17` strictly beats (`17 < 23`, saving 6 instructions at 5 cells). Note: `live_table_fetch_utc` and `live_table_http_status` are network-fetch provenance fields that cannot be re-fetched in an offline session; the saved HTML artifact itself matches the claimed size (`136,940` bytes), SHA-256, canonical URL, revision `160357`, and last-edited timestamp (`25 June 2025, at 15:33`).

## 3. Analytical Re-Derivation of `+[>+++++<-[-<]>]>`

Instruction index map (0-based, length 17):

- `0: +`
- `1: [` (matches `15`)
- `2: >`, `3..7: +++++`, `8: <`, `9: -`
- `10: [` (matches `13`), `11: -`, `12: <`, `13: ]` (matches `10`)
- `14: >`
- `15: ]` (matches `1`)
- `16: >`

### Loop invariant and phase transition law

Suppose control enters the outer loop body at `ip = 2` with `ptr = k >= 0`, `tape[0..k-1] = 0`, `tape[k] = v >= 1`, and `tape[j] = 0` for all `j > k`.

- **Odd case (`v = 2m + 1`, `m >= 0`; requires `k >= 1` if `m >= 1`):**
  - Each of the first `m` outer iterations executes `>+++++<-` (8 steps: adds `5` to `tape[k+1]`, decrements `tape[k]` by `1` to an even positive value), enters `[` at `ip = 10` (1 step), executes `-<` (2 steps: decrements `tape[k]` by `1` again and moves to `k - 1`), exits `]` at `ip = 13` because `tape[k-1] == 0` (1 step), executes `>` returning to `k` (1 step), and jumps back to `ip = 2` at `]` since `tape[k] >= 1` (1 step). That is `14` steps per iteration, netting `tape[k] -= 2`, `tape[k+1] += 5`, `ptr` unchanged.
  - On the `(m + 1)`-th iteration, `tape[k] = 1` and `tape[k+1] = 5m`. Executing `>+++++<-` (8 steps) yields `tape[k] = 0` and `tape[k+1] = 5(m + 1)`. Now `[` at `ip = 10` sees `tape[k] == 0` and skips `[-<]` (1 step; thus `<` at `ip = 12` is never executed when `k = 0, v = 1`). Next `>` at `ip = 14` advances `ptr` to `k + 1` (1 step), and `]` at `ip = 15` sees `tape[k+1] = 5(m + 1) != 0` and jumps to `ip = 2` (1 step). This final iteration takes `11` steps.
  - **Result:** `tape[k] = 0`, `tape[k+1] = 5(v + 1) / 2`, `ptr = k + 1`, outer loop continues, invariant preserved. Exact phase steps: `14m + 11 = 7v + 4`.

- **Even case (`v = 2m`, `m >= 1`, `k >= 1`):**
  - The first `m - 1` outer iterations execute `14` steps each, reducing `tape[k]` to `2` and raising `tape[k+1]` to `5(m - 1)`.
  - On the `m`-th iteration, `>+++++<-` (8 steps) sets `tape[k] = 1` and `tape[k+1] = 5m`. Then `[` (1 step) enters `[-<]`, `-<` (2 steps) sets `tape[k] = 0` and moves to `k - 1`, `]` (1 step) exits because `tape[k-1] == 0`, `>` (1 step) returns to `k`, and `]` at `ip = 15` (1 step) sees `tape[k] == 0` and exits the outer loop to `ip = 16`.
  - **Result:** `tape[k] = 0`, `tape[k+1] = 5v / 2`, `ptr = k`, outer loop terminates. Exact phase steps: `14m = 7v`.

### Phase-by-phase table

| Phase | Entry state (`ip`, `ptr`, `v`) | Parity / iterations | Formula steps | Cumulative steps | Transient cell range | Transient `ptr` range | Exit state (`ptr`, `tape`) |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- |
| Prologue (`+[`) | `ip = 0`, `ptr = 0`, `0` | init | `2` | `2` | `[0, 1]` | `[0, 0]` | `ptr = 0`, `[1]` |
| Phase 0 (`k = 0`) | `ip = 2`, `ptr = 0`, `v = 1` | odd (`m = 0`, 1 iter) | `7(1) + 4 = 11` | `13` | `[0, 5]` | `[0, 1]` | `ptr = 1`, `[0, 5]` |
| Phase 1 (`k = 1`) | `ip = 2`, `ptr = 1`, `v = 5` | odd (`m = 2`, 3 iters) | `7(5) + 4 = 39` | `52` | `[0, 15]` | `[0, 2]` | `ptr = 2`, `[0, 0, 15]` |
| Phase 2 (`k = 2`) | `ip = 2`, `ptr = 2`, `v = 15` | odd (`m = 7`, 8 iters) | `7(15) + 4 = 109` | `161` | `[0, 40]` | `[1, 3]` | `ptr = 3`, `[0, 0, 0, 40]` |
| Phase 3 (`k = 3`) | `ip = 2`, `ptr = 3`, `v = 40` | even (`m = 20`, 20 iters) | `7(40) = 280` | `441` | `[0, 100]` | `[2, 4]` | `ptr = 3`, `[0, 0, 0, 0, 100]` (exits loop) |
| Epilogue (`>`) | `ip = 16`, `ptr = 3`, `0` | halt | `1` | `442` | `[0, 100]` | `[3, 4]` | `ptr = 4`, `[0, 0, 0, 0, 100]` (halt) |

Total step sum: `2 + 11 + 39 + 109 + 280 + 1 = 442`.
Global cell range across every step: `[0, 100]`, strictly inside `[0, 255]`.
Global pointer range across every step: `[0, 4]`, never `< 0` (`cells_used = 5`, `final_ptr = 4`, `tape[4] = 100`, all other cells `0`).

### Computational confirmation of phase boundaries and transient bounds

```text
('phase_start', 0, 2, [1])
('phase_start', 1, 13, [0, 5])
('phase_start', 2, 52, [0, 0, 15])
('phase_start', 3, 161, [0, 0, 0, 40])
('outer_exit', 3, 441, [0, 0, 0, 0, 100])
('halt', 4, 442, [0, 0, 0, 0, 100])
analytical_trace_exact_match: True
```

```text
{'name': 'prologue', 'start_step': 0, 'min_val': 0, 'max_val': 1, 'min_ptr': 0, 'max_ptr': 0, 'iters': 0, 'end_step': 2, 'steps': 2, 'end_tape': [1], 'end_ptr': 0}
{'name': 'phase_0', 'start_step': 2, 'min_val': 0, 'max_val': 5, 'min_ptr': 0, 'max_ptr': 1, 'iters': 1, 'end_step': 13, 'steps': 11, 'end_tape': [0, 5], 'end_ptr': 1}
{'name': 'phase_1', 'start_step': 13, 'min_val': 0, 'max_val': 15, 'min_ptr': 0, 'max_ptr': 2, 'iters': 3, 'end_step': 52, 'steps': 39, 'end_tape': [0, 0, 15], 'end_ptr': 2}
{'name': 'phase_2', 'start_step': 52, 'min_val': 0, 'max_val': 40, 'min_ptr': 1, 'max_ptr': 3, 'iters': 8, 'end_step': 161, 'steps': 109, 'end_tape': [0, 0, 0, 40], 'end_ptr': 3}
{'name': 'phase_3', 'start_step': 161, 'min_val': 0, 'max_val': 100, 'min_ptr': 2, 'max_ptr': 4, 'iters': 20, 'end_step': 441, 'steps': 280, 'end_tape': [0, 0, 0, 0, 100], 'end_ptr': 3}
{'name': 'epilogue', 'start_step': 441, 'min_val': 0, 'max_val': 100, 'min_ptr': 3, 'max_ptr': 4, 'iters': 0, 'end_step': 442, 'steps': 1, 'end_tape': [0, 0, 0, 0, 100], 'end_ptr': 4}
sum_of_phase_steps: 442
```

## 4. Cross-Check Against `claim/REPRODUCE.md` and `claim/scout_table.md`

After completing Sections 1–3, `claim/REPRODUCE.md` and `claim/scout_table.md` were read and the exact verification one-liner from `claim/REPRODUCE.md` was executed with working directory `claim/`.

### Observed output of `claim/REPRODUCE.md` one-liner

```text
PASS len=17 val=100 ptr=4 cells=5 steps=442 tape=[0, 0, 0, 0, 100]
```

### Saved files inventory in `claim/`

```text
./CLAIM.md
./REPRODUCE.md
./object/metadata.json
./object/program.bf
./scout_table.md
./table_evidence_brainfuck_constants.html
```

All claimed properties, hashes, execution statistics, analytical phase derivations, table comparisons, and reproduction commands agree with zero discrepancies.

pass: true
