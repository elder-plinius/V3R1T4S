# Independent reproduction

context: fresh independent agent (reproduction)

I independently verified **A(26,6,12) ≥ 15773** from `object/code.txt` (SHA-256 `104f747b8ff2f001fb33437cfb3db8b5d7386512b5bbb13f1132c5f3b4d391b9`).

I parsed each eight-digit hexadecimal line as an integer and confirmed that all 15,773 values were distinct, below 2²⁶ and had exactly 12 set bits. I enumerated every 10-element subset of each word’s set-bit positions and inserted its bit mask into a set, checking for repeats before each insertion. All 1,041,018 masks were distinct. Thus any two supports intersect in at most nine positions, giving Hamming distance at least 2(12 − 9) = 6. The words `01121B8F` and `0132312F` attain distance six.

I reviewed the supplied checker and wrapper. They use the stated parameters, reject malformed words, out-of-range bits, incorrect weights, duplicates and incorrect cardinality, and compute the minimum XOR population count over every unordered pair. This directly tests the distance requirement.

Running `sh verify-it-yourself/run_checks.sh` returned PASS after 124,385,878 pairs and identified the same distance-six pair on lines 1 and 31.

pass: true
