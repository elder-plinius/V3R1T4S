module

public import MixedBound.Distance

@[expose] public section

/-! First and second moments for the integer weights 2, 1, 0, ... on distance shells. -/
namespace MixedBound

open Finset

variable {n : ℕ}

def shell (x z : Ternary n) : ℤ :=
  if hammingDist x z = 0 then 2 else if hammingDist x z = 1 then 1 else 0

private theorem shell_nil (x y : Ternary 0) : shell x y = 2 := by
  rw [Subsingleton.elim x y]
  simp [shell]

/-- Sum over the tail of a ternary center, then its first letter. -/
private theorem centers (F : Ternary (n + 1) → ℤ) :
    ∑ z, F z = ∑ t : Ternary n, ∑ c : Fin 3, F (Fin.cons c t) := by
  let e := Fin.consEquiv (fun _ : Fin (n + 1) => Fin 3)
  rw [← Equiv.sum_comp e F, Fintype.sum_prod_type_right]
  rfl

-- Changing the first letter uses up the only available mismatch.
private theorem shell_cons (x : Ternary (n + 1)) (t : Ternary n) (c : Fin 3) :
    shell x (Fin.cons c t) =
      if x 0 = c then shell (rest x) t else if rest x = t then 1 else 0 := by
  have ht : rest (Fin.cons c t) = t := by funext i; simp [rest]
  unfold shell
  rw [dist_step, ht, Fin.cons_zero]
  split <;> simp

private theorem one_head (a : Fin 3) (p q : ℤ) :
    (∑ c : Fin 3, if a = c then p else q) = p + 2 * q := by
  fin_cases a <;> simp [Fin.sum_univ_succ] <;> ring

private theorem two_heads (a b : Fin 3) (p q r s : ℤ) :
    (∑ c : Fin 3, (if a = c then p else q) * (if b = c then r else s)) =
      if a = b then p * r + 2 * (q * s) else p * s + q * r + q * s := by
  fin_cases a <;> fin_cases b <;> simp [Fin.sum_univ_succ] <;> ring

theorem shell_mass (x : Ternary n) : (∑ z, shell x z) = 2 + 2 * (n : ℤ) := by
  induction n with
  | zero =>
    rw [Fintype.sum_unique, shell_nil]
    simp
  | succ n ih =>
    rw [centers]
    simp only [shell_cons, one_head, sum_add_distrib, ← mul_sum, ih]
    simp
    ring

def overlap (n d : ℕ) : ℤ :=
  if d = 0 then 4 + 2 * (n : ℤ) else if d = 1 then 5 else if d = 2 then 2 else 0

private theorem overlap_step (x y : Ternary (n + 1)) :
    (∑ z, shell x z * shell y z) =
    if x 0 = y 0 then
      (∑ t, shell (rest x) t * shell (rest y) t) + 2 * (if rest x = rest y then 1 else 0)
    else shell (rest x) (rest y) + shell (rest y) (rest x) +
      (if rest x = rest y then 1 else 0) := by
  rw [centers]
  simp only [shell_cons, two_heads]
  by_cases h : x 0 = y 0 <;>
    simp [h, sum_add_distrib, ite_mul, mul_ite, eq_comm]

theorem shell_overlap (x y : Ternary n) :
    (∑ z, shell x z * shell y z) = overlap n (hammingDist x y) := by
  induction n with
  | zero =>
    rw [Fintype.sum_unique, shell_nil, shell_nil, Subsingleton.elim x y]
    simp [overlap]
  | succ n ih =>
    rw [overlap_step, dist_step, ih]
    simp only [shell, hammingDist_comm (rest y) (rest x), ← hammingDist_eq_zero]
    generalize hammingDist (rest x) (rest y) = d
    by_cases h : x 0 = y 0
    · simp only [h, ↓reduceIte]
      unfold overlap
      split_ifs <;> omega
    · simp only [h, ↓reduceIte]
      match d with
      | 0 | 1 | d + 2 => simp [overlap]

end MixedBound
