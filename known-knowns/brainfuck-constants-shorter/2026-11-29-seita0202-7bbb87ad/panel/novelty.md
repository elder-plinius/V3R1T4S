# NOVELTY
context: subagent

## 1. Primary table fetch and verification

### Local sandbox single honest fetch (no retries)

- URL: https://esolangs.org/wiki/Brainfuck_constants
- Fetch time (UTC): `2026-11-29T12:06:31Z`
- User-Agent: `V3R1T4S-novelty-panel/1.0 (honest single fetch)`
- Retries: none

Real command output:
```text
2026-11-29T12:06:31Z
curl: (6) Could not resolve host: esolangs.org

HTTP_CODE:000
```

This failure (`HTTP_CODE:000`, curl exit 6) is due to the offline local execution sandbox (no outbound DNS/network), not an upstream HTTP block.

### On-file live snapshot verification

Audited `claim/table_evidence_brainfuck_constants.html` (documented in `claim/scout_table.md` as a single plain human-side `curl -sS -L` fetch at `2026-11-29T11:54:08Z`, HTTP 200, no retries) directly via `sha256sum`, `wc -c`, and HTML metadata inspection:

```text
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
136940 claim/table_evidence_brainfuck_constants.html
7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6  claim/object/program.bf
19 claim/object/program.bf
```

Cross-check against HTML revision metadata and repository prior record (`repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`):
- Revision ID in raw HTML: `wgCurRevisionId: 160357`, `wgRevisionId: 160357`, `oldid=160357`.
- Footer timestamp in raw HTML: `This page was last edited on 25 June 2025, at 15:33.`
- SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (136,940 bytes) matches both `claim/scout_table.md` (`2026-11-29T11:54:08Z`) and `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md` (`2026-11-03T19:45:41Z`, byte-identical across three prior panel fetches).

## 2. Independent verification of the claimed object

Executed `claim/object/program.bf` in an independent Python 3 reference interpreter enforcing strict 8-bit non-wrapping semantics (`0 <= cell <= 255` at every step, unbounded right tape initialized to zeros, abort on pointer left of cell 0):

```text
code: +[->++++++[+<]>--]>
len: 19
status: HALT
val=238 ptr=4 cells=5 steps=906 min_val=0 max_val=238 tape=[0, 0, 0, 0, 238]
```

This matches `claim/object/metadata.json` on every field (`n = 238`, length `19`, `5` cells, `ptr = 4`, `steps = 906`, `min_cell_value = 0`, `max_cell_value = 238`, `left_of_origin = false`).

## 3. Extraction of cell `n = 238`, neighbours `235..241`, and full-page table

Parsed `claim/table_evidence_brainfuck_constants.html` directly (1,429 structured table entries: 713 `non-wrapping`, 267 `non-wrapping (soft)`, 448 `wrapping`, 1 unlabelled `257` entry; plus 11 raw BF snippets in the `Algorithms` section). Confirmed by raw HTML inspection around `id="238"` that there are no hidden, unnumbered, or footnoted entries for `238`.

### All listed entries for `n = 238` (all 9 verified by execution)

| Program | Listed (len, cells) | Actual len | Category | Strict 8-bit non-wrap | General check |
|---|---:|---:|---|---|---|
| `+++++[>+++++++<-]>-[<+++++++>-]<` | (32, 2) | 32 | non-wrapping | HALT (238) | min 0, max 238 |
| `++++[->[->+<]>++[-<+++>]<<]>--` | (30, 3) | 30 | non-wrapping | HALT (238) | min 0, max 240 |
| `>+>++[>++++[-<+++++++>]<<]>-` | (28, 4) | 28 | non-wrapping | HALT (238) | min 0, max 239 |
| `>+++>+>+++[>+[-<+++++>]<<]>` | (27, 5) | 27 | non-wrapping | HALT (238) | min 0, max 238 |
| `>->+[+>++++[-<+++++++>]<<]>` | (27, 4) | 27 | non-wrapping (soft) | UNDERFLOW | min -1, max 238 |
| `>+>++>+>++[+>[-<++++>]<<]>` | (26, 6) | 26 | non-wrapping | HALT (238) | min 0, max 238 |
| `>+>->+[++>+[-<+++++>]<<]>` | (25, 5) | 25 | non-wrapping (soft) | UNDERFLOW | min -1, max 238 |
| `------------------` | (18, 1) | 18 | wrapping | UNDERFLOW | wrapping 238 |
| `---[>------<+]>` | (15, 2) | 15 | wrapping | UNDERFLOW | wrapping 238 |

Comparison for `n = 238` in the `non-wrapping` category:
- Smallest listed non-wrapping `(soft)`: **25** (claimed **19** strictly beats by **6** instructions).
- Smallest listed strict (non-soft) non-wrapping: **26** (claimed **19** strictly beats by **7** instructions).
- Both listed wrapping programs (`18` and `15`) immediately underflow below 0 on their first instruction and are invalid in non-wrapping mode.

### Neighbouring cells `235..241`

```text
n=235: total=9 | min_nw_strict=26 | min_nw_soft=24 | min_wrap=15
n=236: total=6 | min_nw_strict=25 | min_nw_soft=None | min_wrap=15
n=237: total=8 | min_nw_strict=26 | min_nw_soft=25 | min_wrap=16
n=238: total=9 | min_nw_strict=26 | min_nw_soft=25 | min_wrap=15
n=239: total=8 | min_nw_strict=26 | min_nw_soft=24 | min_wrap=14
n=240: total=9 | min_nw_strict=25 | min_nw_soft=24 | min_wrap=13
n=241: total=7 | min_nw_strict=26 | min_nw_soft=24 | min_wrap=14
```

Across all 665 non-wrapping entries for `n = 128..255` on the page, the shortest listed entry for any constant is **22** instructions (`n = 134` and `n = 160`, both `(soft)`), and the shortest strict (non-soft) entry is **23** instructions (`n = 130, 160, 186, 189`). At 19 instructions, the claimed program is strictly shorter than every non-wrapping entry in `128..255`.

## 4. Structural comparison and edit-closure tests

### Structural distinctness across the entire page

- The claimed program `+[->++++++[+<]>--]>` uses a zero-sentinel left-scanning increment loop `[+<]` inside an outer decrement-and-shift loop, implementing a non-wrapping multi-cell recurrence without ever underflowing or overflowing 8-bit bounds.
- Among all **980** published non-wrapping entries (713 strict + 267 soft) and **11** `Algorithms` snippets on the page, **0** entries contain `[+<]`, `[-<]`, or `[<]`. Every non-wrapping entry in `128..255` is instead a power-series multiplication loop or a tape-hungry base-fold loop (`[...[-<+...>]<<]>`).
- Across all **1,429** entries on the entire page (wrapping and non-wrapping combined), **0** entries have the `+/-`-collapsed skeleton `P[M>P[P<]>M]>` (or its sign-flip `M[P>M[M<]>P]>`).
- Exactly 39 published **wrapping** entries (for constants `36..220`, none for `238` or its immediate neighbours `237, 239`) share the coarser movement/bracket skeleton `[>[<]>]>`. All 39 depend on 8-bit modular wraparound and fail immediately under non-wrapping semantics.
- Minimum Levenshtein distance from `+[->++++++[+<]>--]>` to any published entry on the page:
  - Closest non-wrapping entry: distance **7** (`n = 21`: `+++[>+++++++<-]>`, unrelated single multiplication loop).
  - Closest wrapping entry (raw or sign-flipped `+ <-> -`): distance **6** (`n = 113`: `-[+>+++++[<]>+]>` raw distance 6; `n = 143`: `+[->-----[<]>-]>` sign-flipped distance 6, raw distance 8; `n = 105`: `+[->-[<]>--]>` raw distance 7).

### Computational edit-closure enumeration

Tested five independent edit-closure groups covering deletions (single and double), local numerical polishes (`+/-` run lengths `±1..±3`, including sign crossing and run deletion, alone and in pairs), propagation-rule edits (replacing any in-loop `+/-` run with `-10..+10`), combined propagation-rule + polish edits, and symmetries/relabellings (sign-flip `+ <-> -`, direction mirror `< <-> >` with right-shift padding, and `>` prefix shifts):

```text
[Group A: n=235..241 (all categories, wide box incl. double-del + pair-polish + prop+polish + mirror)]
  seeds=56 unique_edits=270634 time=4.14s
  target_in_closure=False | total_strict_238_hits=81 | hits_len<=19=0 | hits_len<25=0 | min_hit_len=26
    shortest: len=26  >+>++>+>++[+>[-<++++>]<<]>

[Group A-soft: n=235..241 under soft non-wrapping semantics (arbitrary signed integers)]
  seeds=56 unique_edits=57964
  soft 238 hits=22 | hits_len<25=0 | min_len=25
    shortest: len=25  >+>->+[++>+[-<+++++>]<<]>

[Group B: ALL published non-wrapping entries (0..255, >255, Algorithms)]
  seeds=991 unique_edits=916587 time=16.31s
  target_in_closure=False | total_strict_238_hits=33 | hits_len<=19=0 | hits_len<25=0 | min_hit_len=26
    shortest: len=26  >+>++>+>++[+>[-<++++>]<<]>

[Group C1: ALL 39 wrapping entries with same <>[] skeleton '[>[<]>]>' (wide box)]
  seeds=39 unique_edits=107716 time=0.78s
  target_in_closure=False | total_strict_238_hits=0 | hits_len<=19=0 | hits_len<25=0 | min_hit_len=None

[Group C2: ALL 448 wrapping entries across the entire page]
  seeds=448 unique_edits=237382 time=3.09s
  target_in_closure=False | total_strict_238_hits=0 | hits_len<=19=0 | hits_len<25=0 | min_hit_len=None
```

Across **1,590,283** total evaluated edited programs, `+[->++++++[+<]>--]>` never appears, no edit of any published program yields a strict 8-bit non-wrapping program for `238` shorter than **26** instructions, and no soft non-wrapping edit of `235..241` yields one shorter than **25** instructions. The claimed object is not derivable by trivial edits of any published object on the page.

## 5. Repository, pull-request, and 24-month literature/code search

- `repo/TROPHY_CASE.md`: Inspected all 53 rows across 7 families. Zero Brainfuck or esolangs entries.
- `repo/known-knowns/`: Inspected all 65 family directories. Only `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` exists, covering `n = 114514` (41 instructions, `over-255` partial win; companion numbers mentioned in its `README.md` are `257` and `97104`, not `238`).
- Pull requests on `elder-plinius/V3R1T4S`: On-file human-side GitHub API check (`2026-11-29`, in `claim/scout_table.md`) and web search confirm only PR #926 (`114514`, merged `2026-11-17T10:00:17Z`) exists for `brainfuck-constants-shorter`; no open or closed PRs exist for `n = 238`.
- Literature, code, and community searches (conducted via web search across esolangs.org, GitHub, Code Golf SE, arXiv, and devlogs for the last 24 months and prior archives):
  - Exact string searches `"+[->++++++[+<]>--]>"` and `"->++++++[+<]>--"` returned zero code or literature matches.
  - Searches covering `Talk:Brainfuck_constants`, `Brainfuck constants/Crunchfuck`, `Brainfuck constants/Ordered`, `rdebath/crunchingbrains`, `Pathfinder`, Code Golf SE, and 2024–2026 Brainfuck constant repositories/posts surfaced no non-wrapping program for `n = 238` shorter than the wiki's listed 25 `(soft)` / 26 (strict).
  - Prior archive note: `rdebath/crunchingbrains` (`run1b/run.txt`, audited in `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/novelty.md`) is an 8-bit **wrapping** brute-force search (`9..247`), and `Talk:Brainfuck_constants` has no new constant construction in the last 24 months (newest note 29 April 2024 on `>255` conventions).

## 6. Verdict

The claimed 19-instruction Brainfuck program `+[->++++++[+<]>--]>` is genuinely novel under strict 8-bit non-wrapping semantics:
1. It strictly beats every listed non-wrapping count for `n = 238` on the verified primary table (`19` vs `25 (soft)` and `26` strict — margins of 6 and 7 instructions, not a tie), and is shorter than any listed non-wrapping program for any constant in `128..255`.
2. It is structurally distinct from all 980 published non-wrapping entries (none of which use `[+<]` or the `P[M>P[P<]>M]>` skeleton) and unreachable by trivial edits across 1.59M evaluated edits of the `238` cell, its neighbours `235..241`, all published non-wrapping entries, and all published wrapping entries.
3. No prior record exists in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, `elder-plinius/V3R1T4S` pull requests, or the last 24 months of public literature and code. (Noted cleanly: local sandbox `curl` returned `HTTP_CODE:000` due to offline isolation, so live-table freshness relies on the verified byte-identical `2026-11-29T11:54:08Z` on-file snapshot corroborated against the `2026-11-03` repository snapshot and live web search.)

pass: true
