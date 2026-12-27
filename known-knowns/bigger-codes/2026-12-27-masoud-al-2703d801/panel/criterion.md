context: fresh independent agent (criterion)

I decoded each line of object/code.txt as hexadecimal and verified that all 8,892 words are distinct, fit in 25 bits and have weight 11. Counting the set bits of the XOR for all 39,529,386 unordered pairs gave minimum Hamming distance 6. This code therefore witnesses the claimed lower bound on the maximum size A(25,6,11).

[Brouwer’s live table](https://aeb.win.tue.nl/codes/Andw.html) lists a lower bound of 8,847 at distance 6, length 25, weight 11. The increase is 8,892 − 8,847 = 45.

confirmed_scope: The explicit code in object/code.txt establishes A(25,6,11) ≥ 8,892, improving the checked Brouwer lower bound of 8,847 by 45.

pass: true
