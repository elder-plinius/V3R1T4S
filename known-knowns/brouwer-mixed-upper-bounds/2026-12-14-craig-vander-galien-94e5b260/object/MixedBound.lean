module

public import MixedBound.Kernel
public import MixedBound.Shell

@[expose] public section

/-! An upper bound for unrestricted codes with one bit and eight ternary letters. -/
namespace MixedBound

open Finset

private def sign (x : Word) : ℤ := if x.1 = 0 then 1 else -1

private def load (C : Finset Word) (z : Ternary 8) : ℤ := ∑ x ∈ C, shell x.2 z

private theorem total (C : Finset Word) :
    (∑ z, load C z) = 18 * (C.card : ℤ) := by
  unfold load
  rw [sum_comm]
  simp [shell_mass, mul_comm]

private theorem second (C : Finset Word) :
    (∑ z, load C z ^ 2) =
      ∑ x ∈ C, ∑ y ∈ C, overlap 8 (hammingDist x.2 y.2) := by
  simp only [load, pow_two, sum_mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun y _ => shell_overlap _ _

-- On a pair at ternary distance two the signs are opposite. Thus the two
-- off-diagonal contributions cancel. At larger distances both vanish.
private theorem combine (x y : Word) (h : x ≠ y → 3 ≤ distance x y) :
    overlap 8 (hammingDist x.2 y.2) +
      sign x * sign y * kernel 8 0 (hammingDist x.2 y.2) =
        if x = y then 34 else 0 := by
  by_cases e : x = y
  · subst y
    simp only [hammingDist_self, ite_true, sign]
    split <;> decide
  · specialize h e
    unfold distance at h
    simp only [e, ↓reduceIte]
    generalize hammingDist x.2 y.2 = d at h ⊢
    by_cases hd : d = 2
    · have hb : x.1 ≠ y.1 := by
        intro he
        simp only [he, ↓reduceIte] at h
        omega
      have opp : sign x * sign y = -1 := by
        unfold sign
        split_ifs <;> omega
      rw [opp, hd]
      decide
    · have h3 : 3 ≤ d := by split at h <;> omega
      have e0 : d ≠ 0 := by omega
      have e1 : d ≠ 1 := by omega
      simp [overlap, kernel, hd, e0, e1]

private theorem second_bound (C : Finset Word)
    (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → 3 ≤ distance x y) :
    (∑ z, load C z ^ 2) ≤ 34 * (C.card : ℤ) := by
  have hp := energy_nonneg C 0 Prod.snd sign
  have e : (∑ z, load C z ^ 2) + energy C 0 Prod.snd sign = 34 * (C.card : ℤ) := by
    rw [second]
    simp only [energy, ← sum_add_distrib]
    calc
      _ = ∑ x ∈ C, ∑ y ∈ C, if x = y then (34 : ℤ) else 0 :=
        sum_congr rfl fun x hx => sum_congr rfl fun y hy => combine x y (hC x hx y hy)
      _ = _ := by simp +contextual [mul_comm]
  omega

/-- Every mixed binary/ternary code with minimum Hamming distance at least
three has at most 656 words when it has one binary and eight ternary positions. -/
theorem bound (C : Finset (Fin 2 × (Fin 8 → Fin 3)))
    (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → 3 ≤ distance x y) :
    C.card ≤ 656 := by
  have h : ∑ z, 3 * load C z ≤ ∑ z, (load C z ^ 2 + 2) := by
    refine sum_le_sum fun z _ => ?_
    linarith only [consecutive (load C z - 1)]
  rw [← mul_sum, total, sum_add_distrib, sum_const, card_univ] at h
  have size : Fintype.card (Ternary 8) = 6561 := by
    simp [Ternary]
  rw [size, nsmul_eq_mul] at h
  have h₂ := second_bound C hC
  omega

end MixedBound
