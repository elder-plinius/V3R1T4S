# Check the n = 29 calculation

Use the root of this copy with Python 3.9 or later, a C++17 compiler named `c++` supporting unsigned 128-bit integers and trailing-zero intrinsics, a POSIX shell and writable temporary storage. Only the Python standard library and local source files are needed. The programs run serially.

```sh
sh verify-it-yourself/run_checks.sh
```

The expected last line is `PASS` with exit code zero. Any interruption, nonzero exit or missing terminal comparison leaves verification incomplete. The clean run here took 240.063898 seconds, including compilation. Time varies with the computer. The expected object SHA-256 is `da35ec6ac14ca52d971c0eb5f6176756b867f2c60df46b1d0474b147a466b8fb`.

The two original full searches are `how-we-built-it/window.cpp` and `how-we-built-it/replay.cpp`. Their extensions were written in separate sessions, each with the common problem statement, its own previous implementation and no access through the prompt to the other search. They extend the respective methods in [sfs, filing 1521](https://github.com/elder-plinius/V3R1T4S/pull/1521), following [filing 1515](https://github.com/elder-plinius/V3R1T4S/pull/1515). A common driver compared each pair of raw arrays and summaries byte for byte before digesting them. It independently counted the label frequencies. The two programs share the integer convention and output format.

The command above compiles both originals, a separately written value-layer verifier and two checks of the earlier outcome statistic. It recomputes the two initial gaps. Each original is also tested on the complete control population and four whole intervals at 29. The **full new sweep** at 29 uses the third program for every game in order. It recomputes the entire count distribution, local witnesses and ordered-label digests for each interval, compares these with both saved searches and checks both endpoints by direct play. It compares all 2388 positive bins and 2 maximising set(s) with the canonical object bytes. This calculation does not depend on whether the earlier source pages are still available. The dated source record and actual terminal output accompany the files.

## Other checks

```sh
python3 -I -B verify-it-yourself/independent.py
python3 -I -B verify-it-yourself/verify.py --inspect
python3 -I -B verify-it-yourself/receipts.py
```

The first command checks each listed move set by literal minimum exclusion and legal play beside a Nim heap. The second aggregates both stored interval records and checks witnesses. The third cross-references the two actual terminal outcomes, interval summaries, controls, earlier results and source observations. These short commands supply no exhaustive upper bound on their own.

## Regenerate both original searches

Use two new output paths. These optional commands take longer than the default check. The first compiles the two original sources, repeats the two full traversals, compares each label and regenerates the object and records. The second repeats both earlier traversals through 27 and the binary prerequisite. The recorded times in the original logs will of course differ.

```sh
python3 -I -B verify-it-yourself/verify.py --rebuild rebuilt29
cmp object/A389690_29.txt rebuilt29/A389690_29.txt
cmp how-we-built-it/controls.tsv rebuilt29/controls.tsv
diff -r how-we-built-it/intervals rebuilt29/intervals
python3 -I -B verify-it-yourself/verify.py --history regenerated
diff -r how-we-built-it/prior regenerated
```

## Read the records

Bit j, counted from zero at the least significant bit, means move j+1. Each width n adds move n unconditionally. Every mask from zero through 2^(n−1)−1 occurs once. The three nimber programs take `WIDTH FIRST STOP [OUT]`. Each evaluates the half-open interval [FIRST, STOP). If given a new output path, each writes one little-endian unsigned 32-bit least period per mask, in order. The standard output header lists n, FIRST, STOP, population, peak, smallest attaining mask, multiplicity. Sorted positive pairs of period and frequency follow.

* The two `intervals` directories each contain 32 text files of 16 intervals each. An interval covers 524288 consecutive masks. The B line gives n, lower and upper endpoints, population, peak, multiplicity, number of bins and a SHA-256 digest. Hash the ASCII decimal fields `n FIRST STOP` separated by one space and followed by one LF, then the ordered bytes. The W line lists every attaining mask. The following rows are the local period counts.
* Each `timing` log for the original pair gives the UTC comparison time, width, endpoints, SHA-256 of program standard output, SHA-256 of raw labels, digest including the endpoints and measured child wall seconds. The separate stream digest covers the concatenated raw bytes only. Identical output from the programs gives identical record contents by design.
* The four tab-separated control fields give index, lower mask, least onset and least period. The frozen design specifies generation and scoring. All 400 inputs also occur in the population. They test consistency and provide no statistical significance estimate.
* Each earlier nimber line under `prior` gives width, population, maximum, number of maximisers, number of positive bins and SHA-256 of the earlier canonical row and ordered labels. The two gap files are local recomputations. See the source record for the public data.
* The value-layer method uses [David Eppstein, Lemma 2](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FUN.2018.20). Negative heaps contribute no reachable value. Every window comparison for acceptance uses all n symbols. The terminal records include a second full run with two nonmaximal counts changed in opposite directions.
