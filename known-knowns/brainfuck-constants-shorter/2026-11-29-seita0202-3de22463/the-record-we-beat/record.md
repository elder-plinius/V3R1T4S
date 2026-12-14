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

Section `90`, quoted from the fetched page (programs byte-identical to the page's):

- `+++++++++[>++++++++++<-]>` (25, 2) non-wrapping
- `>+>+[->+++[-<+++++>]<<]>` (24, 4) non-wrapping
- `>+>+>+[>++[-<+++>]<<]>-` (23, 5) non-wrapping
- `-[>+<---]>+++++` (15, 2) wrapping
- `-[+[+<]>>+]<++` (14, 4) wrapping

Smallest listed non-wrapping count for 90: **23** (at 5 cells, non-soft; section `90` has no `(soft)` entries).
The object's count is **18**, strictly below the smallest listed non-wrapping count by 5 instructions.

## The convention quoted

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program
> instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized
> to zero. ... The non-wrapping solutions do not require this though the ones marked with "(soft)" do
> require cell values outside the 0-255 range ... By convention, to ensure these sequences can be easily
> dropped into another program, none of the sequences here modify or rely on the contents of any cell to
> the left of the data pointer's initial location.

The object's category is non-wrapping (strict: cell values stay within 0..108, well inside 0..255, at every
step, verified by the checker in verify-it-yourself/). Neither the bank's main success criterion nor the
esolangs page imposes a cell-count cap or requires a clean tape (non-pointer cells zero); the object uses
24 cells (pointer span 0..23, 22 cells modified spanning 2..23), halts at pointer cell 22 holding 90, and
leaves nonzero residue in cells 20 = 14 and 23 = 108. No partial win applies because n = 90 is outside
128..255 and <= 255, and optimality is not claimed; this claim stands under the bank's main success criterion.
