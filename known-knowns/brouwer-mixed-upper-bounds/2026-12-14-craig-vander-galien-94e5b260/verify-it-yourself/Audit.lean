module

import MixedBound

/-!
Check the type independently of the project's abbreviations. This signature
specifies every alphabet, both endpoints, the mismatch count and the quantifiers.
An extra condition on the code, or a different numerical bound, fails to typecheck.
-/
example (C : Finset (Fin 2 × (Fin 8 → Fin 3)))
    (h : ∀ x ∈ C, ∀ y ∈ C, x ≠ y →
      3 ≤ (if x.1 = y.1 then 0 else 1) +
        (Finset.univ.filter fun i : Fin 8 => x.2 i ≠ y.2 i).card) :
    C.card ≤ 656 :=
  MixedBound.bound C h

#check MixedBound.bound
#print MixedBound.distance
#print axioms MixedBound.bound
