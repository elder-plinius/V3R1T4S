# REPRODUCE · A389690 at 26

context: fresh subagent

I read only `CLAIM.md` before writing a C++17 exhaustive checker and a direct Python witness checker. I then read the programs, object and supporting files. I ran the packet commands on a byte-matched working copy.

## Definition and proof

`CLAIM.md` defines the game as follows.

> The heap size is i ≥ 0 and the move set is S. A legal move subtracts s in S with s ≤ i. The value g(i) is the least nonnegative integer missing among g(i−s) for all legal moves. With no legal move g(i)=0. Start cycle detection only when 26 consecutive values are present.

The definition agrees with the saved sequence description and recurrence in `inputs/A389690.html` and `inputs/a389690_2.txt`. The target is the maximum least eventual period of these values, with move 26 mandatory.

There are at most 26 options, so each value lies in 0 through 26. The full state starting at j is the ordered tuple from g(j) through g(j+25). The next value uses exactly the tuple entries at offsets 26−s for moves s in S. Dropping the first entry and appending that value is a deterministic function on at most 27^26 states. A state must repeat.

Suppose the first repeated state occurs at start b and previously occurred at a. All states before b are distinct. Determinism makes the states at indices a through b−1 recur in order. The first coordinate therefore has period b−a from a onward. A shorter eventual period of the values would also repeat every sufficiently late full tuple at that shorter distance. That contradicts the distinct states around this cycle. Earlier entry into periodicity would likewise repeat a state starting before a. Thus a is the onset and b−a is the least eventual period.

## Independent full count

I visited each integer m from 0 through 33,554,431 once. Move d from 1 through 25 was selected by bit 25−d of m. I included 26 in every case. Reversing 25 bit positions gives a bijection with the packet's lower masks.

I kept one 32-bit occupancy word per possible value. Before computing g(i), bit r indicates an earlier heap with that value at slot r among the most recent 32 heaps, indexed modulo 32. The move word starts at (2m+1) shifted left 6 places and rotates left one place at each step. Its bits are the slots (i−s) mod 32. Legal predecessors are still present because each move lies between 1 and 26. A negative predecessor maps to an unfilled slot during startup. The first occupancy word disjoint from the move word gives the mex. Replacing slot i mod 32 after this test removes only the value 32 heaps back.

I stored the resulting byte stream. Starting with the first full window, a rolling polynomial of all 26 bytes, base 1,000,003 modulo 2^64, selected a chain of earlier windows. I searched the chain using exact 26-byte comparisons. Identical windows necessarily share a chain, and hash collisions cannot cause a match. Separate generation numbers isolated the chains for each move set. Every move set ran until the first exact repeat.

All 1,316 positive-count rows matched the histogram in `object/A389690_26.txt` byte for byte. They sum to 33,554,432. The maximum was 10,400 with count 2. The SHA-256 of the histogram rows including each terminating newline was `db14eafa208d4872a6de7b2b4e15b8aff7d2438cabc7df8848a00ab5cb242d28`. The SHA-256 of the whole object was `c9a57c49c8a27fedf78fdd716bd28730b3034e6245e0dc97464f8a707c4af488`.

| Packet lower mask | Moves | First equal window starts | Least period |
|---:|---|---|---:|
| 10048978 | 2, 5, 7, 8, 9, 11, 13, 15, 17, 20, 21, 24, 26 | 79 and 10479 | 10400 |
| 31281558 | 2, 3, 5, 8, 9, 13, 15, 17, 19, 20, 21, 23, 24, 25, 26 | 308 and 10708 | 10400 |

The smaller mask is the supplied witness. My direct Python program formed a set of legal predecessor values, scanned upward from zero for the mex, and stored full windows with their first indices. Both results agreed with `sg_eventual_period` in `inputs/a389690_2.txt` and `exact` in `how-we-built-it/reference.py`. For each witness the cycle word first recurred in its double at exactly shift 10,400, and the values immediately before the two equal windows differed.

## Supplied searches

In `how-we-built-it/window.cpp`, a zero word means an unavailable predecessor. An actual value v is represented by bit v, including bit zero for a real zero. The doubled ring exposes the ordered window, and the OR of selected entries encodes the option set. The lowest unset bit gives the mex. After filling the window, the program compares successive full states to a saved state over blocks of lengths 1, 2, 4, and so on. The block anchors are at state indices 2^k−1. The counter overflow guard never triggered. A block starting on the cycle and at least as long as the cycle must return to its anchor. The first return has exactly the cycle length. An anchor preceding the cycle cannot recur. The last-symbol filter cannot exclude equal windows.

In `how-we-built-it/replay.cpp`, each value contributes a bit to every future heap reachable by adding an allowed move. A cleared 32-slot calendar cannot mix heaps due 32 places apart because the longest delay is 26. The first missing bit gives the same recurrence. A suffix index narrows the search. Every equal window has the same suffix, the chain retains earlier candidates for that mask, and the final comparison covers the full ordered window. Thus both algorithms compute the least period. Their state updates and cycle tests differ materially.

Both loops enumerate unit increments of lower masks, with move 26 added separately. Their 32-bit mask and count fields accommodate 2^25, and every interval is half open. The supplied aggregation code in `inputs/original/aggregate.py` rejects gaps, overlaps and inconsistent totals. It keeps the earliest maximizing mask on ties. The packet contains summary data and the original drivers. It omits the original per-interval outputs. Fresh complete runs verified the coverage.

## Reproduction checks

I ran `sh verify-it-yourself/run_checks.sh` from the packet root. Both programs covered 32 consecutive blocks of 1,048,576 masks. The wrapper examined every positive count, each block maximum and multiplicity, the global maximizing mask and every merged row. Its output was

```
witness 2 5 7 8 9 11 13 15 17 20 21 24 26 onset 79 least period 10400
window 33554432 sets 1316 periods 10400 maximum 2 maximizers
replay 33554432 sets 1316 periods 10400 maximum 2 maximizers
PASS
```

I regenerated the 400 masks specified in `how-we-built-it/PREREG.md`. Both saved TSV files contained the exact draw in order. For each input I reproduced both the onset and the period using my direct checker and the two supplied direct routines. The positive and negative tests in `python3 -B how-we-built-it/test_reference.py` also passed. These diagnostics supplement the full count.

The command `python3 -B how-we-built-it/check_calibration.py` ended in `PASS`. Both programs agreed across every earlier row from 1 to 25 and all 400 diagnostic masks. I also generalized my independent search to each of those earlier widths. The set counts, number of distinct periods, maximum, multiplicity and least-mask witness onset all matched `how-we-built-it/CALIBRATION.txt`. For each earlier width I checked the least-mask winner’s onset and period with the saved OEIS program. The maxima at 23, 24 and 25 were 3,570, 3,680 and 4,104. The 673 histogram rows for 23 matched `inputs/A389690_23.txt` byte for byte and the digest quoted in `REPRODUCE.md`.

I rebuilt each supplied program with `c++ -std=c++17 -O3` and ran each with `26 0 33554432` in a single interval as specified in `REPRODUCE.md`. Each returned the exact header `26 0 33554432 33554432 10400 10048978 2` followed by the same 1,316 histogram rows byte for byte. Changing the interval size left the result unchanged.

## Scope

I matched the byte sizes and SHA-256 values of all seven saved sources to `the-record-we-beat/RECORD.md` and ran `python3 -B inputs/inspect_status.py`. The entry and b-file contain the same 22 terms ending at 4,464. The four saved history pages cover revisions 36 down to 1 without a gap. Their single DATA edit contains those 22 terms. The candidate value is absent from the saved entry data, b-file and history.

This review establishes the finite count and consistency of the saved evidence. I did not access live sources. I cannot establish publication priority, authenticity of the original downloads, historical execution order or current external status from these files alone.

pass: true
