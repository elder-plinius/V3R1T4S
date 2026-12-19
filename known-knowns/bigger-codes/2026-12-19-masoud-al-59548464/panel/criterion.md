# Criterion review

context: This was an independent fresh session, reviewing only this claim package and its cited sources.

## Claim and definition

The package claims `A(26,6,12) ≥ 15,132`. In the standard notation used by Brouwer’s constant-weight table, `A(n,d,w)` is the largest size of a binary constant-weight code of length `n`, minimum Hamming distance at least `d`, and weight `w`. The claim follows from exhibiting a set meeting those parameters; it does not require proving maximality.

## Witness check

The cited verification script reads each hexadecimal line as a binary integer, rejects bits above position 25, enforces weight 12, and rejects duplicates. It checks the number of words and computes every unordered pair’s Hamming distance via `(left ^ right).bit_count()`. I ran the package command `sh verify-it-yourself/run_checks.sh`: it reported 15,132 distinct length-26 words of weight 12, checked 114,481,146 pairs, found minimum distance 6, and printed `PASS`. Thus the witness establishes the stated lower bound.

## Brouwer comparison and complement

The package’s archived receipt identifies the Brouwer table URL, fetch date/status and page digest, and transcribes the `d=6`, `n=26`, `w=12` entry as lower bound 15,128 and upper bound 50,169. The stated comparison is arithmetically sound: 15,132 exceeds the table’s listed lower bound by four. This updates the known lower bound if the receipt accurately records the cited table; it does not improve the upper bound.

Complementing every word in length 26 maps weight 12 to weight 14. For any two words, complementing both preserves their Hamming distance, so the complementary code has the same size and distance, and the two cells have the same bounds. The package does not claim a weight-13 complement.

## Scope and sources

The package expressly limits its conclusion to a lower bound for this cell and says it does not establish the exact maximum. That scope is justified by the witness check, which proves existence but not optimality. Search logs and provenance explain how the candidate was found but are not needed for the proof.

Sources reviewed: `README.md`; `the-record-we-beat/RECORD.md` (Brouwer table receipt); `verify-it-yourself/RECEIPTS.md`; `verify-it-yourself/check_code.py`; `verify-it-yourself/run_checks.sh`; `object/code.txt`; cited Brouwer table: https://aeb.win.tue.nl/codes/Andw.html.

pass: true
