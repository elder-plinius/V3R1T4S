# Independent reproduction

context: fresh independent agent (reproduction)

I read the README and independently parsed all 15,777 lines of `object/code.txt` as hexadecimal masks. Each mask fits in 26 bits and has exactly 12 occupied positions. Removing every pair of occupied positions gave 15,777 × 66 = 1,041,282 distinct subsets of size 10, with no repeats. This rules out duplicate words and limits pairwise intersections to 9 positions. The Hamming distance is therefore at least 2 × (12 − 9) = 6, confirming A(26,6,12) ≥ 15,777.

I inspected the wrapper and Python checker. The wrapper supplies the claimed parameters. The checker validates format, width, weight, uniqueness and count, then takes the minimum XOR bit count over every unordered pair.

pass: true
