# How we found it (contributor text, unverified)

Method: leave the basin of the earlier codes by an orbit search under a small group, fill and polish the new basin by ruin and recreate, then use exact one-orbit refills and a longer exchange search where single-word moves had stopped.

After the 8867-word code of pull request #1567, ruin and recreate from it gave 8876, 8882, 8884 and two 8885-word codes of our own, with each step smaller than the last; those stay close to the 8867-word code (our two 8885-word codes share 8366 and 8363 words with it). The public 8894-word code of pull request #1624 grew from the same 8867-word code and shares 8306 and 8287 words with our two 8885-word codes.

To reach a different basin, a search was started from our 8882-word code, our 8125-word G-invariant code and two other codes of ours, with no other code as input. An orbit search under the order-25 group <T, L> reached 8825 invariant words, and filling and ruin and recreate from there gave 8902 in a few thousand rounds. Exact scans on that 8902-word code found no improving exchange that removes at most 3 words. A <T>-invariant version of it, filled and polished, allowed a one-orbit refill to 8904, and an exchange search over outside words with at most five conflicts found a 72-for-71 exchange: 8905 words. The steps and seeds are in how-we-built-it/COMMANDS.md.

The result is a new basin, not a polish of the earlier codes: it shares 7613 words with its 8882-word start, 7638 with the 8867-word code and 7627 with the 8894-word code of #1624.

## What was not established

- Not optimal: the table's upper bound is 24630.
- Whether the code is maximal (no further word can be added) was not checked.
- No end-to-end replay of the search was run (how-we-built-it/COMMANDS.md, last section).
