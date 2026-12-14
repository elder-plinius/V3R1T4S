# The record we beat

## Source

| field | value |
|---|---|
| URL | https://esolangs.org/wiki/Brainfuck_constants |
| fetched (UTC) | 2026-11-29T11:54:08Z |
| HTTP status | 200 |
| size | 136,940 bytes |
| page sha256 | d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4 |
| page last edited | 25 June 2025 (oldid 160357) |
| fetch method | single plain curl request from a network-enabled machine (the run's sandbox is offline); no retry, no user-agent spoofing |
| cross-check | byte-identical (same sha256 and size) to the fetch recorded 2026-11-03T19:45:41Z in this repository's known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3 entry |

## The extracted cell

Section `181`, quoted from the fetched page (programs byte-identical to the page's):

- `+++++[>++++++<-]>[<++++++>-]<+` (30, 2) non-wrapping
- `++[->++[->+++<]>[-<+++>]<<]>+` (29, 3) non-wrapping
- `>+>++[>++++[-<++++++>]<<]>` (26, 4) non-wrapping
- `>+>+>++>+[>[-<+++++>]<<]>` (25, 6) non-wrapping
- `>+>->+[>++[-<++++>]<<]>` (23, 5) non-wrapping (soft)
- `-[>-<-------]>--` (16, 2) wrapping

Smallest listed non-wrapping count for 181: **23**. Smallest listed non-soft non-wrapping count: **25**.
The object's count is **18**, strictly below both.

## The convention quoted

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program
> instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized
> to zero. ... The non-wrapping solutions do not require this though the ones marked with "(soft)" do
> require cell values outside the 0-255 range ... By convention, to ensure these sequences can be easily
> dropped into another program, none of the sequences here modify or rely on the contents of any cell to
> the left of the data pointer's initial location.

The object's category is non-wrapping (strict: cell values stay within 0..214 at every step, verified by
the checker in verify-it-yourself/). The page's non-wrapping list for 181 contains entries using 2, 3, 4,
5 and 6 cells; the category carries no cell-count restriction and no clean-tape prohibition on residue
cells to the right of cell 0, and the bank's partial win `nonwrap-2cell-improvement` is stated as:
"Improve any non-wrapping entry for n in 128..255."
