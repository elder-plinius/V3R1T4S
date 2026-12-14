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

Section `183`, quoted from the fetched page (programs byte-identical to the page's):

- `+++++[>+++++<-]>+[<+++++++>-]<+` (31, 2) non-wrapping
- `+++[->[->+++<]>[-<+++>]<++<]>+` (30, 3) non-wrapping
- `>+>++[>+++[-<+++++++>]<<]>` (26, 4) non-wrapping
- `>-->+>+[>+[-<+++++>]<<]>` (24, 5) non-wrapping (soft)
- `-[>-<-------]>` (14, 2) wrapping

Smallest listed non-wrapping count for 183: **24**. Smallest listed non-soft non-wrapping count: **26**.
The object's count is **18**, strictly below both.

## The convention quoted

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program
> instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized
> to zero. ... The non-wrapping solutions do not require this though the ones marked with "(soft)" do
> require cell values outside the 0-255 range ... By convention, to ensure these sequences can be easily
> dropped into another program, none of the sequences here modify or rely on the contents of any cell to
> the left of the data pointer's initial location.

The object's category is non-wrapping (strict: cell values stay within 0..255 at every step, verified by
the checker in verify-it-yourself/). The page's non-wrapping list for 183 contains entries using 2, 3, 4
and 5 cells (and non-wrapping entries across 128..255 use up to 7 strict / 8 soft cells); the category
carries no cell-count restriction, neither the page conventions nor the bank criterion prohibit residue
cells to the right of the pointer (cell 6 holds 34 at halt), and the bank's partial win
`nonwrap-2cell-improvement` is stated as: "Improve any non-wrapping entry for n in 128..255."
