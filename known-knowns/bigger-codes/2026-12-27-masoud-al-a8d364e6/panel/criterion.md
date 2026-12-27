context: fresh independent agent (criterion)

I decoded each line of object/code.txt as hexadecimal and verified that all 13,928 words are distinct, fit in 26 bits and have weight 11. Counting the set bits of the XOR for all 96,987,628 unordered pairs gave minimum Hamming distance 6. This code therefore witnesses the claimed lower bound on the maximum size A(26,6,11).

[Brouwer’s live table](https://aeb.win.tue.nl/codes/Andw.html) lists a lower bound of 13,926 at distance 6, length 26, weight 11. The increase is 13,928 − 13,926 = 2.

confirmed_scope: The explicit code in object/code.txt establishes A(26,6,11) ≥ 13,928, improving the checked Brouwer lower bound of 13,926 by 2.

pass: true
