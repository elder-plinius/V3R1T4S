# A Lean proof of N(1,8,3) ≤ 656

## What

Every subset of {0,1} × {0,1,2}⁸ with Hamming distance at least three between distinct words has at most 656 elements.

**PROVED-HERE.** [MixedBound.bound](object/MixedBound.lean) quantifies over every finite set of words. A word is a bit and a function from eight positions to three letters. The [statement check](verify-it-yourself/Audit.lean) counts differing coordinates explicitly. The proof needs neither linearity nor symmetry.

## Check it yourself

From this directory with Python 3.10+, Git, a C toolchain, Elan and network access, run

```sh
sh verify-it-yourself/run_checks.sh
```

Expect `PASS` on the last line. Allow roughly 5–15 minutes on a laptop with a good connection. The [recorded Linux run](verify-it-yourself/RECEIPTS.md) took 65.27 seconds with the toolchain installed. [Rebuild instructions](RUN_IT_YOURSELF.md) include direct Lean commands.

## Compared to

**KNOWN.** [A. E. Brouwer’s mixed table](https://aeb.win.tue.nl/codes/23codes.html#d3) gave 486–666 at distance 3, row 1 (binary), column 8 (ternary), [fetched at 2026-12-14T19:00:32Z](the-record-we-beat/record.json). The upper endpoint drops by ten. [Draft #1462](https://github.com/elder-plinius/V3R1T4S/pull/1462) announced the same inequality and gave the written argument. This submission supplies the machine-checked proof for that one improvement.

## Not claimed

The exact maximum, a construction attaining 656, an additional record beyond the same claim in #1462, priority and adoption by the table maintainer remain outside this claim.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)). The definition and original tables are due to [A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane (1998)](https://doi.org/10.1109/18.651001). Brouwer maintains the comparison table, which incorporates later work including [Bart Litjens’s semidefinite bounds](https://arxiv.org/abs/1606.06930). The proof uses [Lean](https://github.com/leanprover/lean4/releases/tag/v4.35.0) and [Mathlib’s Hamming distance](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/InformationTheory/Hamming.lean).

## AI disclosure

OpenAI Codex wrote the Lean proof, checker and package. Google Gemini reviewed the proof internally. Three fresh Codex contexts conducted the internal reproduction, novelty and criterion reviews. Claude orchestrated the work. Craig Vander Galien takes responsibility for the submission.
