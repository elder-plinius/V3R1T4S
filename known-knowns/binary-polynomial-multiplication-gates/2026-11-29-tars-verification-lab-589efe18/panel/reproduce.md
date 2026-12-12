# REPRODUCE review: binary-polynomial-multiplication-gates n=18 (433 gates)
context: fresh independent subagent (knowledgeWork), given only the claim/ copy and this role brief

## Definition used (quoted from the bank)
"M(n) = minimum number of two-input AND and XOR gates multiplying two n-term polynomials over GF(2), all 2n-1 coefficients h_k = sum_{i+j=k} f_i g_j."

## Own checker (written before the author's code was read or run)
`panel-work/reproduce/my_checker.py` (kept outside claim/). It does exact symbolic evaluation: each wire is stored as
its algebraic normal form over GF(2), meaning a set of monomials, with each monomial a bitmask over f0..f17, g0..g17. XOR is
symmetric difference. AND is the full product with x^2 = x. Each output h_k must equal exactly {f_i g_{k-i}}.
No random testing is involved. The checker also enforces the following:
- each gate line is `AND|XOR out in1 in2` with exactly two operands. The SLP format has no constant or NOT gate.
- every operand is an input or a wire defined on an earlier line. Undefined names and constants are rejected.
- no wire, input or output is defined twice.
- `x = y` lines are free aliases, and the target may only be an output name h_k.
- all 35 outputs h0..h34 are present and exact.
- lines that cannot be parsed cause a failure.
- the AND and XOR counts are reported.
For Find-Peralta `.rem` files it reads `T = X x Y` as AND and `T = X + Y` as XOR, and renames A->f, B->g, C->h.

## Calibration (run from claim/)
```
$ for f in object/binpolymult_n18_433.slp published/fp_s18_438_converted.slp published/nist_Bin-poly-mult-18_454.slp; do python3 ../my_checker.py $f 18; done; python3 ../my_checker.py published/s_18_m_1.opt.rem 18 rem
object/binpolymult_n18_433.slp: AND=162 XOR=271 gates=433 aliases=6 errors=0 -> OK
published/fp_s18_438_converted.slp: AND=162 XOR=276 gates=438 aliases=35 errors=0 -> OK
published/nist_Bin-poly-mult-18_454.slp: AND=195 XOR=259 gates=454 aliases=0 errors=0 -> OK
published/s_18_m_1.opt.rem: AND=162 XOR=276 gates=438 aliases=35 errors=0 -> OK
```
The counter gives 438 on the converted file and 454 on the NIST file. It also gives 438 on the original Find-Peralta file, which
I parsed directly without using the author's converter. These match the header tallies: NIST says "454 gates, 195 AND, 259 XOR", and the .rem file says "438 gates".

## Negative controls (the checker must reject broken variants)
```
../mut/m1.slp: AND=162 XOR=271 gates=433 aliases=6 errors=1 -> FAIL      (h3 operand changed)
   WRONG h3: diff 4 monomials
../mut/m2.slp: AND=161 XOR=272 gates=433 aliases=6 errors=3 -> FAIL      (first AND turned into XOR)
   WRONG h9: diff 8 monomials
   WRONG h12: diff 8 monomials
   WRONG h15: diff 8 monomials
../mut/m3.slp: AND=162 XOR=271 gates=433 aliases=5 errors=1 -> FAIL      (h34 alias removed)
   missing output h34
../mut/m4.slp: AND=162 XOR=270 gates=432 aliases=6 errors=2 -> FAIL      (undefined operand)
   undefined/constant operand ['zz'] at line 359
   missing output h4
```

## Object structure
- `awk '{print $1}' | sort | uniq -c` on the object gives 162 AND and 271 XOR lines, 4 `#` lines, the Inputs: and Outputs: lines, and 6 alias lines.
  The aliases are h0=T163, h1=u179, h2=u190, h32=u171, h33=u185 and h34=T339. Outputs h3..h31 are gate outputs.
- The maximum AND-depth is 1, which matches the header. There are no dead gates, so every gate output is used.
- object/binpolymult_n18_433.slp has sha256 589efe187f4d1537978fc11c235b3fed1da23936aa4c8502bf5b41d77d66e4d1.

## Determinism
I ran my checker twice and got the same output both times (md5 of stdout cf284cfb5daa0f3ec64c23f4f75b722c on both runs). The evaluation is deterministic and exact.

## Author's checker (run only after the checks above)
```
$ python3 check_polymult.py object/binpolymult_n18_433.slp 18
n=18 AND=162 XOR=271 gates=433 OK
$ python3 check_polymult.py object/binpolymult_n18_433.slp 18
n=18 AND=162 XOR=271 gates=433 OK
```
This agrees with my result.

## Reasoning / verdict
The saved object is a valid straight-line program. It uses only two-input AND and XOR gates, has no constants, and every operand
is defined before it is used. My exact symbolic check shows that it computes all 35 coefficients h0..h34 of the product of two
18-term GF(2) polynomials. The gate count is 433 (162 AND + 271 XOR). That is 5 fewer than the 438-gate Find-Peralta circuit
and 21 fewer than the 454-gate NIST circuit, and the same counter reproduces both of those published figures.
The claim is an upper bound found by construction, not an exhaustive search, so checking the single object fully is enough.
In scope for REPRODUCE: I did not independently confirm that 438 is the best previously published value for n=18. Another reviewer should check that.
pass: true
