module

public import MixedBound.Distance
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
We prove positivity one coordinate at a time. The two integer contrasts on
three letters implement the nonconstant part of the one-coordinate transform.
No eigenvalue or positivity assumption enters the theorem.
-/
namespace MixedBound

open Finset

theorem consecutive (z : ℤ) : 0 ≤ z * (z - 1) := by
  rcases le_or_gt z 0 with h | h
  · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact mul_nonneg h.le (by omega)

/-- Twice the kernel from the short proof when n = 8 and j = 0.
Here j counts the steps along the constant branch of the recursion. -/
def kernel (n : ℕ) (j : ℤ) (d : ℕ) : ℤ :=
  let b := 3 * j + (n : ℤ) - 7
  if d = 0 then b * (b - 1) + 2 * n - 2
  else if d = 1 then 2 * b
  else if d = 2 then 2 else 0

private theorem kernel_zero (j : ℤ) : 0 ≤ kernel 0 j 0 := by
  have e : kernel 0 j 0 = 9 * ((j - 2) * (j - 2 - 1)) := by
    simp [kernel]
    ring
  rw [e]
  exact mul_nonneg (by decide) (consecutive _)

private def u (a : Fin 3) : ℤ := if a = 0 then 1 else if a = 1 then -1 else 0
private def v (a : Fin 3) : ℤ := if a = 2 then -2 else 1

private theorem contrast : ∀ a b : Fin 3,
    3 * u a * u b + v a * v b = if a = b then 4 else -2 := by decide

-- A constant head gives K(d) + 2 K(d+1). Each contrast gives K(d) - K(d+1).
private theorem branches (n : ℕ) (j : ℤ) (d : ℕ) :
    kernel n (j + 1) d = kernel (n + 1) j d + 2 * kernel (n + 1) j (d + 1) ∧
    kernel n j d = kernel (n + 1) j d - kernel (n + 1) j (d + 1) := by
  match d with
  | 0 | 1 | 2 => constructor <;> simp [kernel] <;> ring
  | d + 3 => simp [kernel]

private theorem entry {n : ℕ} (j : ℤ) (x y : Ternary (n + 1)) (r s : ℤ) :
    6 * (r * s * kernel (n + 1) j (hammingDist x y)) =
      2 * (r * s * kernel n (j + 1) (hammingDist (rest x) (rest y))) +
      3 * ((r * u (x 0)) * (s * u (y 0)) * kernel n j (hammingDist (rest x) (rest y))) +
          (r * v (x 0)) * (s * v (y 0)) * kernel n j (hammingDist (rest x) (rest y)) := by
  obtain ⟨hp, hm⟩ := branches n j (hammingDist (rest x) (rest y))
  rw [dist_step, hp, hm]
  have hc := contrast (x 0) (y 0)
  split_ifs at hc ⊢ with h <;>
    linear_combination -r * s * (kernel (n + 1) j (hammingDist (rest x) (rest y)) -
      kernel (n + 1) j (hammingDist (rest x) (rest y) + 1)) * hc

variable {α : Type} {n : ℕ}

/-- The indices can repeat a projection. No assumption on the code is needed here. -/
def energy (S : Finset α) (j : ℤ) (x : α → Ternary n) (w : α → ℤ) : ℤ :=
  ∑ a ∈ S, ∑ b ∈ S, w a * w b * kernel n j (hammingDist (x a) (x b))

theorem energy_nonneg (S : Finset α) (j : ℤ) (x : α → Ternary n) (w : α → ℤ) :
    0 ≤ energy S j x w := by
  induction n generalizing j w with
  | zero =>
    have e : energy S j x w = (∑ a ∈ S, w a) ^ 2 * kernel 0 j 0 := by
      have hd (a b : α) : hammingDist (x a) (x b) = 0 :=
        hammingDist_eq_zero.mpr (Subsingleton.elim _ _)
      rw [pow_two, sum_mul_sum]
      simp only [energy, hd, sum_mul]
    rw [e]
    exact mul_nonneg (sq_nonneg _) (kernel_zero _)
  | succ n ih =>
    let t := fun a => rest (x a)
    let f := fun a => w a * u (x a 0)
    let g := fun a => w a * v (x a 0)
    have e : 6 * energy S j x w =
        2 * energy S (j + 1) t w + 3 * energy S j t f + energy S j t g := by
      simp only [energy, mul_sum, ← sum_add_distrib]
      refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
      exact entry j (x a) (x b) (w a) (w b)
    have hp := ih (j + 1) t w
    have hu := ih j t f
    have hv := ih j t g
    omega

end MixedBound
