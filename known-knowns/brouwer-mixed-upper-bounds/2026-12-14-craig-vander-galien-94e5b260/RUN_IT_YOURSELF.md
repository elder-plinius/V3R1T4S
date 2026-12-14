# Rebuild and check

Use a fresh shell in this directory with Python 3.10 or newer, Git, a C toolchain, curl, tar and [Elan](https://github.com/leanprover/elan) on PATH. Allow several GB of temporary disk space and network access to download Lean, Git dependencies and Mathlib cache files. The checker reads the stored table record. It makes no request to the table.

```sh
sh verify-it-yourself/run_checks.sh
```

The script builds from source in a new temporary directory. It verifies the three dependency files before invoking Lake and checks all nine Git revisions. Lean 4.35.0 and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` are pinned. The build produces the proof object from the supplied Lean text. No search, solver, secret input or previous build directory is required.

The [audit](verify-it-yourself/Audit.lean) applies the theorem to a direct count of the mismatches, including the binary position. Expect these lines among the output, then a final `PASS` and exit zero.

```text
'MixedBound.bound' depends on axioms: [propext, Classical.choice, Quot.sound]
Matched 29524 Lean distances to direct coordinate counts.
Negative control: Lean rejected the same proof with 655 (omega, exit 1).
```

The distances cover all ordered pairs at ternary lengths 0 through 3 and two rows at length 8. This is a diagnostic. The proof covers the full space. The final test recompiles a copy of the theorem with 656 changed to 655 and requires an arithmetic error. This tests the proof, without deciding whether a different proof could give 655. A changed manifest also produces a nonzero exit and a final `FAIL`, before any dependency download.

## Direct replay

For a manual build, use a disposable copy of this directory. These commands leave Lake products in the copy.

```sh
cd object
lake exe cache get $(awk '/^public import Mathlib[.]/ {print $3}' MixedBound/*.lean | sort -u)
lake build
lake env lean ../verify-it-yourself/Audit.lean
lake env leanchecker MixedBound.Distance MixedBound.Kernel MixedBound.Shell MixedBound
```

## Reconstruct the coefficients

From the package root, run `python3 how-we-built-it/reconstruct.py` with the standard library. The last line is `20 M <= 13122, so M <= 656`. This reconstructs the choice of coefficients for the written argument. The theorem was authored directly in Lean.

## Check the comparison

Open [Brouwer’s distance-three table](https://aeb.win.tue.nl/codes/23codes.html#d3). Find the second block by its column headings, row 1 and column 8. Check the notes for revisions. The [snapshot](the-record-we-beat/record.json) records the complete response digest and the extracted interval. Later changes can affect the comparison without affecting the theorem.
