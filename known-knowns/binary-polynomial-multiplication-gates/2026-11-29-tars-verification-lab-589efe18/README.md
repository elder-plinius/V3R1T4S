# Binary polynomial multiplication, n = 18, in 433 AND/XOR gates

## What

The straight-line program object/binpolymult_n18_433.slp (sha256 589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1) uses only two-input AND and XOR gates with no constants, computes all 35 coefficients h0..h34 of the product of two 18-term polynomials over GF(2) exactly (symbolic check), and has 433 gates (162 AND + 271 XOR), strictly fewer than 438, the smallest n = 18 value found in the bank's listed sources and in the later literature checked here.

## Check it yourself

Python 3, standard library only, well under a second on a laptop:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Two independent checkers (symbolic monomial sets, and GF(2) coefficient matrices) confirm 433 gates (162 AND + 271 XOR) and all 35 output coefficients. Receipts: verify-it-yourself/RECEIPTS.md.

## Compared to

The n = 18 cell of M(n), the minimum number of two-input AND/XOR gates for multiplying two n-term binary polynomials:
- Find and Peralta 2019, Table 5 (s_K = 438), and their posted circuit s_18_m_1.opt.rem in BinPolMult.tar.gz (recounts to 438); Cenk and Hasan 2015 (438, the s_CH column of the same table).
- NIST Circuit Complexity list of circuits (bank status_source): 454. Bernstein, binary.cr.yp.to/m.html: 456.
- De Piccoli, Visconti and Rizzo 2020: no n = 18 value (Table 2 starts at n = 24; a human checked the ePrint PDF, a reviewer checked the author manuscript).
URLs, fetch times, HTTP status and sha256 are in the-record-we-beat/record.md. 433 is strictly below the minimum, 438.

## Not claimed

No other n (other n values found in the same run are not in this package). No optimality claim (M(18) is not shown to equal 433), no depth claim, no claim about modular (field) multiplication. Caveats kept by the gate: the publisher's version of record of De Piccoli-Visconti-Rizzo (JCEN 10 (2020) 197-210) was not read first-hand (the ePrint and the revised author manuscript were); not every 3-way or 9-way recombination of published circuits was enumerated independently (they are covered by the published 438 and 456).

## Credits

The seed circuit, top XOR layer and the 162 products are from Magnus Gaudal Find and René Peralta, "Better Circuits for Binary Polynomial Multiplication", IEEE Transactions on Computers 68(4):624-630, 2019, DOI 10.1109/TC.2018.2874662 (open text https://pmc.ncbi.nlm.nih.gov/articles/PMC6774206/; circuits https://www.cs.yale.edu/homes/peralta/CircuitStuff/CMT.html). Values compared: Daniel J. Bernstein, "Batch binary Edwards" (2009) and https://binary.cr.yp.to/m.html; Murat Cenk and M. Anwar Hasan, "Some new results on binary polynomial multiplication", ePrint 2015/094; Alessandro De Piccoli, Andrea Visconti and Ottavio Giulio Rizzo, "Polynomial multiplication over binary finite fields: new upper bounds", Journal of Cryptographic Engineering 10 (2020) 197-210, DOI 10.1007/s13389-019-00210-w (ePrint 2018/091); the NIST Circuit Complexity project, https://csrc.nist.gov/Projects/circuit-complexity. The bottom layer was re-synthesised with a randomised version of Christof Paar's common-subexpression heuristic ("Optimized arithmetic for Reed-Solomon encoders", ISIT 1997). Submission credit: Tars-verification-lab. Independent review and packaging used the V3R1T4S protocol at https://github.com/elder-plinius/V3R1T4S, pinned to commit 738e7124ee00b996b511ec42ed1e81ad3c8c58b8.
