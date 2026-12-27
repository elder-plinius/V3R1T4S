# Independent reproduction

context: fresh independent agent (reproduction)

I read the README and independently parsed all 13,928 lines of `object/code.txt` as hexadecimal masks. Each mask fits in 26 bits and has exactly 11 occupied positions. Removing every pair of occupied positions gave 13,928 × 55 = 766,040 distinct subsets of size 9, with no repeats. This rules out duplicate words and limits pairwise intersections to 8 positions. The Hamming distance is therefore at least 2 × (11 − 8) = 6, confirming A(26,6,11) ≥ 13,928.

I inspected the wrapper and Python checker. The wrapper supplies the claimed parameters. The checker validates format, width, weight, uniqueness and count, then takes the minimum XOR bit count over every unordered pair.

pass: true
