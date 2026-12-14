# Checker output

Clean build on Linux x86-64, 2026-12-14 UTC. The Lean toolchain was installed before timing. The following is the full output of `sh verify-it-yourself/run_checks.sh` (exit zero).

```text
Snapshot N(1,8,3): 486 <= 656 < 666
ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c lean-toolchain
5062e785a20d10c1d3d12be1a30c90779ecbb5c09baca1564bbee790b1251b09 lakefile.toml
2962e749961eecd3ad9817b32150e6b49ee418c4f9f4f51c2462def8e63ad98f lake-manifest.json
2e2072094d5fd15fd618d4d4908400ae666d74a22e15cf499cb15e3fa487c3fc MixedBound/Distance.lean
d190d750fb2a37bf68e04f993e2e6678590b32a931186bf4a7087a5f88d50d33 MixedBound/Kernel.lean
8b3f9ca6231bb0056542f03adb9a080a645d510ce112a09c73c97df32578cf30 MixedBound/Shell.lean
94e5b2601d1d1b06f5683fabdfbfcf5e3324472c35d32bc922c6dc1df3ec1337 MixedBound.lean
LEAN_NUM_THREADS = 12
$ lean --version
Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)
exit 0 in 0.04 s
$ lake --version
Lake version 5.0.0-src+eb6cafb (Lean version 4.35.0)
exit 0 in 0.04 s
$ lake exe cache get Mathlib.Algebra.BigOperators.Fin Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Data.Fintype.BigOperators Mathlib.InformationTheory.Hamming Mathlib.Tactic.FinCases Mathlib.Tactic.Linarith Mathlib.Tactic.LinearCombination Mathlib.Tactic.Ring
exit 0 in 40.93 s
$ git -C .lake/packages/mathlib rev-parse HEAD
56a005855ea17e0b0958f73ec801ae140b0a1679
exit 0 in 0.00 s
$ git -C .lake/packages/plausible rev-parse HEAD
dfa4f38190d07c37e315953e08b90fe2d95b3c24
exit 0 in 0.00 s
$ git -C .lake/packages/LeanSearchClient rev-parse HEAD
d6b4c7be5be75ec4917c873ac50c756dc1436372
exit 0 in 0.00 s
$ git -C .lake/packages/importGraph rev-parse HEAD
a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93
exit 0 in 0.00 s
$ git -C .lake/packages/proofwidgets rev-parse HEAD
df72b022e558978a1c50264cfc4d7fec86fa8e04
exit 0 in 0.00 s
$ git -C .lake/packages/aesop rev-parse HEAD
4a174c490d8707121c4a9290800489f105d85e07
exit 0 in 0.00 s
$ git -C .lake/packages/Qq rev-parse HEAD
dce0ad79c486cb1fb504af04f953c3466b0c6db8
exit 0 in 0.00 s
$ git -C .lake/packages/batteries rev-parse HEAD
66e469188fe07963e5cf666c7d4433f45b8131c5
exit 0 in 0.00 s
$ git -C .lake/packages/Cli rev-parse HEAD
c24fe6078c630e89b489bffe59b3e20ac30d12c8
exit 0 in 0.00 s
$ lake build
✔ [1376/1380] Built MixedBound.Distance (1.0s)
✔ [1377/1380] Built MixedBound.Kernel (1.3s)
✔ [1378/1380] Built MixedBound.Shell (1.6s)
✔ [1379/1380] Built MixedBound (1.1s)
Build completed successfully (1380 jobs).
exit 0 in 5.09 s
$ lake env lean Audit.lean
MixedBound.bound (C : Finset (Fin 2 × (Fin 8 → Fin 3))) (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → 3 ≤ MixedBound.distance x y) :
  C.card ≤ 656
def MixedBound.distance : {n : ℕ} → Fin 2 × MixedBound.Ternary n → Fin 2 × MixedBound.Ternary n → ℕ :=
fun {n} x y => (if x.1 = y.1 then 0 else 1) + hammingDist x.2 y.2
'MixedBound.bound' depends on axioms: [propext, Classical.choice, Quot.sound]
exit 0 in 1.98 s
$ lake env leanchecker MixedBound.Distance MixedBound.Kernel MixedBound.Shell MixedBound

exit 0 in 12.67 s
$ lake env lean --run Sample.lean
exit 0 in 2.35 s
Matched 29524 Lean distances to direct coordinate counts.
Negative control: Lean rejected the same proof with 655 (omega, exit 1).
Total elapsed 65.27 s
PASS
```
