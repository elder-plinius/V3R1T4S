module

import MixedBound.Distance
meta import MixedBound.Distance

/-! Emit distances in lexicographic order for comparison to a separate Python
enumeration. This file is never imported by the theorem. -/

private def word (n i : Nat) : Fin 2 × MixedBound.Ternary n :=
  (Fin.ofNat 2 (i / 3 ^ n), fun k => Fin.ofNat 3 (i / 3 ^ (n - 1 - k.val)))

private def row (n i : Nat) : IO Unit := do
  let x := word n i
  let ds := (List.range (2 * 3 ^ n)).map fun j =>
    toString (MixedBound.distance x (word n j))
  IO.println s!"{n} {i} {String.join ds}"

public def main : IO Unit := do
  for n in [0, 1, 2, 3] do
    for i in [:2 * 3 ^ n] do
      row n i
  row 8 0
  row 8 9876
