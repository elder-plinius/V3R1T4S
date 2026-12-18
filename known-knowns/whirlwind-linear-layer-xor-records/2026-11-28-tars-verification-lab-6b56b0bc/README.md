# Whirlwind M1 in 158 two-input XOR gates

## What

object/Whirlwind_M1_158.slp is a straight-line program of 158 two-input XOR gates that computes exactly the Whirlwind M1 map of the rub-hgi matrices_bp_format/Whirlwind_M1.txt (row r = output bit r, column c = input bit c, inputs xi = 1<<i), which meets the bank's M1 bar of at most 168 and is strictly below the published 169 of Xu and Sun (ToSC 2026(2), Table 4).

## Check it yourself

Python 3, standard library only:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Two independent checkers confirm 158 gates and an exact match to the reference matrix (sha256 d638403f3bef4606cdb323c285101cc2a2cf6146b128e6f40c81d3e64666140a). Runtime is well under a second. Receipts: verify-it-yourself/RECEIPTS.md. Re-fetch the matrix independently from https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M1.txt and compare that hash before trusting the bundled copy.

## Compared to

Xu and Sun, ToSC 2026(2), Table 4: Whirlwind M1 at 169 XOR counts (s-XOR, marked state of the art). The final PDF at https://tosc.iacr.org/index.php/ToSC/article/download/13012/12590 was fetched 2026-11-28T21:13:14Z, HTTP 200, sha256 b35ed346d291698e4756f32644457352060995805e98045970b5cea7a631ded9. The status landing page https://tosc.iacr.org/index.php/ToSC/article/view/13012 was fetched 2026-11-28T21:10:33Z, HTTP 200, sha256 5a01646a18ac6470305247a9a5b354bc5f4b699de286e91cb59a55dceaa3df7d, and does not itself print the M1 row. ePrint 2026/2520 reports a 170-step g-XOR circuit for M1. NIST's list still has 190 / 187. The object (158) is strictly below all of these. Snapshot metadata is in the-record-we-beat/. Values in unmerged pull requests do not set the bar; none was found for this cell.

## Not claimed

No claim about Whirlwind M0 (a neighbouring table cell with a different matrix; not in this package). No claim that the object is an in-place (s-XOR) sequence or an s-XOR record: it is a straight-line program with new wires, which is the bank's model. No optimality, depth, quantum-CNOT, or "minimum possible" claim. No claim that 158 is the shortest circuit, only that it meets the bank bar and beats the published 169.

## Credits

The Whirlwind hash function and the maps M0, M1 are due to Paulo Barreto, Svetla Nikova, Vincent Rijmen, Elmar Tischhauser and Nikolay Nikov, "Whirlwind: a new cryptographic hash function", Designs, Codes and Cryptography 56(2-3):141-162, 2010, DOI 10.1007/s10623-010-9391-y. The 32-by-32 binary matrix used here is the reference file Whirlwind_M1.txt of the rub-hgi shorter_linear_slps_for_mds_matrices repository (matrices_bp_format). The 169-gate record beaten, and the unpublished-in-the-PDF seed sequence used as a warm start, are due to Buji Xu and Xiaoming Sun, "Utilizing Circulant Structure to Optimize the Implementations of Linear Layers", IACR Transactions on Symmetric Cryptology 2026(2), DOI 10.46586/tosc.an2i89ylpgf9, arXiv:2511.18226, with code at https://github.com/DerryAlex/circulant_synth. Earlier XOR counts compared include Yuan, Wei, Sun and others at FSE 2025 (181 s-XOR), the g-XOR figures of Li, Xiang, Zhang, Zeng and others, Huang, Sun, Wu and Chen, ePrint 2026/2520 (170 g-XOR), and NIST's Circuit Complexity list. Submission credit: Tars-verification-lab. Independent review and packaging used the V3R1T4S protocol at https://github.com/elder-plinius/V3R1T4S, pinned to commit 738e7124ee00b996b511ec42ed1e81ad3c8c58b8.
