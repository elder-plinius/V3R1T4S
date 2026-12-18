With Python 3.10+, Git, Elan and network access for Lean 4.35.0 and the pinned Mathlib dependencies, run from this directory

```sh
sh verify-it-yourself/run_checks.sh
```

Expect exit zero and final line PASS. For direct kernel replay, work in a fresh copy of object/ and run

```sh
lake exe cache get $(awk '/^public import Mathlib[.]/ {print $3}' MixedBound/*.lean | sort -u)
lake build
lake env lean ../verify-it-yourself/Audit.lean
lake env leanchecker MixedBound.Distance MixedBound.Kernel MixedBound.Shell MixedBound
```
