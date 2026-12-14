module

public import Mathlib.InformationTheory.Hamming
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-! The bit contributes a single mismatch. Mathlib counts the ternary mismatches. -/
namespace MixedBound

abbrev Ternary (n : ℕ) := Fin n → Fin 3
abbrev Word := Fin 2 × Ternary 8

variable {n : ℕ}

def distance (x y : Fin 2 × Ternary n) : ℕ :=
  (if x.1 = y.1 then 0 else 1) + hammingDist x.2 y.2

def rest (x : Ternary (n + 1)) : Ternary n := fun i => x i.succ

theorem dist_step (x y : Ternary (n + 1)) :
    hammingDist x y =
      if x 0 = y 0 then hammingDist (rest x) (rest y)
      else hammingDist (rest x) (rest y) + 1 := by
  have count {m : ℕ} (u v : Ternary m) :
      hammingDist u v = ∑ i, if u i ≠ v i then 1 else 0 := by
    simp only [hammingDist, Finset.sum_boole, Nat.cast_id]
  rw [count, Fin.sum_univ_succ, count]
  unfold rest
  by_cases h : x 0 = y 0 <;> simp [h, Nat.add_comm]

end MixedBound
