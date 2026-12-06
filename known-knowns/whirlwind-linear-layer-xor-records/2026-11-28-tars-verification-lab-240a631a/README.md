# Whirlwind M0 in 153 two-input XOR gates

## What

object/Whirlwind_M0_153.slp is a 153-gate straight-line program of two-input XORs (new wires, free fan-out) that computes exactly the rub-hgi Whirlwind_M0.txt matrix in the row = output, column = input convention, meeting the bank's M0 bar of at most 158 gates and below the published 159.

## Check it yourself

Python 3, standard library only:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Two independent checkers confirm 153 gates and an exact match to the reference matrix (sha256 4c62fb3f3f27cc3c385545c5cc50a991ba46b226169437280eea0ba143187718). Runtime is well under a second. Receipts: verify-it-yourself/RECEIPTS.md. Re-fetch the matrix independently from https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M0.txt and compare that hash before trusting the bundled copy.

## Compared to

Xu and Sun, ToSC 2026(2), Table 4 / abstract: Whirlwind M0 at 159 XOR counts (s-XOR). Status page https://tosc.iacr.org/index.php/ToSC/article/view/13012, panel fetch 2026-11-28T20:55:04Z, HTTP 200, sha256 8e93946d7c7e337513d5dfc9388ad0f8dc728e42718590c1297814db3533ad81. The same 159 figure is in arXiv:2511.18226 Table 4. ePrint 2026/2520 reports a 172-step g-XOR circuit for M0. NIST's list still has 183 / 185. The object (153) is strictly below all of these. Snapshot metadata is in the-record-we-beat/. Values in unmerged pull requests do not set the bar; none was found for this cell.

## Not claimed

No claim about Whirlwind M1 (a neighbouring table cell; not in this package). No claim that the object is an in-place (s-XOR) sequence or an s-XOR record: it is a straight-line program with new wires, which is the bank's model. No optimality, depth, quantum-CNOT, or "minimum possible" claim. No claim that 153 is the shortest circuit, only that it meets the bank bar and beats the published 159.

## Credits

The Whirlwind hash function and the maps M0, M1 are due to Paulo Barreto, Svetla Nikova, Vincent Rijmen, Elmar Tischhauser and Nikolay Nikov, "Whirlwind: a new cryptographic hash function", Designs, Codes and Cryptography 56(2-3):141-162, 2010, DOI 10.1007/s10623-010-9391-y. The 32-by-32 binary matrices used here are the reference files Whirlwind_M0.txt of the rub-hgi shorter_linear_slps_for_mds_matrices repository (matrices_bp_format). The 159-gate record beaten, and the Appendix C seed used as a warm start, are due to Buji Xu and Xiaoming Sun, "Utilizing Circulant Structure to Optimize the Implementations of Linear Layers", IACR Transactions on Symmetric Cryptology 2026(2), DOI 10.46586/tosc.an2i89ylpgf9, arXiv:2511.18226, with code at https://github.com/DerryAlex/circulant_synth. Earlier XOR counts compared include Yuan, Wei, Sun and others at FSE 2025 (173 s-XOR), the g-XOR figures of Li, Xiang, Zhang, Zeng and others, Huang, Sun, Wu and Chen, ePrint 2026/2520 (172 g-XOR), and NIST's Circuit Complexity list. Submission credit: Tars-verification-lab. Independent review and packaging used the V3R1T4S protocol at https://github.com/elder-plinius/V3R1T4S, pinned to commit 738e7124ee00b996b511ec42ed1e81ad3c8c58b8.
