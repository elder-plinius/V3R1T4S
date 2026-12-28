# Independent reproduction

context: fresh independent agent (reproduction)

I read the README and independently parsed all 8,894 lines of `object/code.txt` as hexadecimal masks. Each mask fits in 25 bits and has weight 11. I enumerated all 9-element subsets of each word’s occupied positions and found 8,894 × 55 = 489,170 distinct subsets with no repeats. Thus the words are distinct and any two share at most 8 occupied positions. Their Hamming distance is at least 2 × (11 − 8) = 6, confirming A(25,6,11) ≥ 8,894.

I inspected the wrapper and Python checker. The wrapper passes the claimed parameters and object path. The checker validates hexadecimal format, width, weight, uniqueness and count, then computes the minimum Hamming distance by counting set bits in the XOR of every unordered pair.

pass: true
