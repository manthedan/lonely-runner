module

public import TwoGroups.Basic
public import Mathlib.GroupTheory.Sylow
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

public section
open Finset

namespace TwoGroups
variable {G : Type*} [Group G] [DecidableEq G]

theorem cubic_identity (x y : ℕ) :
    ((x : ℤ) + y) * cubic x y = (x : ℤ)^3 + (y : ℤ)^3 := by
  unfold cubic
  ring

theorem schur_sum (A : Finset G) :
    schur A = ∑ x ∈ A, ∑ y ∈ A, if x * y ∈ A then (1 : ℤ) else 0 := by
  unfold schur
  rw [← sum_boole, sum_product]

theorem schur_map {H : Type*} [Group H] [DecidableEq H] (f : G ↪ H)
    (hf : ∀ x y, f (x * y) = f x * f y) (A : Finset G) :
    schur (A.map f) = schur A := by
  simp only [schur_sum, sum_map, ← hf, mem_map']

@[expose] def flag (A : Finset G) (x : G) : ℤ := if x ∈ A then 1 else 0

variable [Fintype G]

omit [Group G] in
theorem sum_flag (A : Finset G) : ∑ x, flag A x = (A.card : ℤ) := by
  simp [flag]

omit [Group G] in
theorem sum_flag_mul (A : Finset G) (f : G → ℤ) :
    ∑ x, flag A x * f x = ∑ x ∈ A, f x := by
  simp [flag, ite_mul, sum_ite_mem]

theorem schur_flag (A : Finset G) :
    schur A = ∑ x, ∑ y, flag A x * flag A y * flag A (x * y) := by
  simp_rw [mul_assoc, ← mul_sum, sum_flag_mul]
  exact schur_sum A

private theorem expand (A : Finset G) (x y : G) :
    flag A x * flag A y * flag A (x * y) +
    flag Aᶜ x * flag Aᶜ y * flag Aᶜ (x * y) =
    1 - flag A x - flag A y - flag A (x * y) +
      flag A x * flag A y + flag A x * flag A (x * y) + flag A y * flag A (x * y) := by
  have c (z : G) : flag Aᶜ z = 1 - flag A z := by
    by_cases hz : z ∈ A <;> simp [flag, hz]
  simp only [c]
  ring

/-- Inclusion–exclusion. Fixing either factor permutes the possible products. -/
theorem complement (A : Finset G) :
    schur A + schur Aᶜ = cubic A.card Aᶜ.card := by
  have left (x : G) : ∑ y, flag A (x * y) = (A.card : ℤ) :=
    (Equiv.sum_comp (Equiv.mulLeft x) (flag A)).trans (sum_flag A)
  have right (y : G) : ∑ x, flag A (x * y) = (A.card : ℤ) :=
    (Equiv.sum_comp (Equiv.mulRight y) (flag A)).trans (sum_flag A)
  have cross : ∑ x, ∑ y, flag A y * flag A (x * y) = (A.card : ℤ) * A.card := by
    rw [sum_comm]
    simp_rw [← mul_sum, right, ← sum_mul, sum_flag]
  rw [schur_flag, schur_flag, ← sum_add_distrib]
  simp_rw [← sum_add_distrib, expand]
  simp only [sum_add_distrib, sum_sub_distrib, cross, ← mul_sum, left, sum_flag,
    sum_const, card_univ, nsmul_eq_mul, ← sum_mul, cubic, card_compl, Nat.cast_sub A.card_le_univ]
  ring

theorem lower_of_upper (A : Finset G) (h : schur Aᶜ ≤ maximum Aᶜ.card) :
    minimum (Fintype.card G) A.card ≤ schur A := by
  have e := complement A
  rw [card_compl] at e h
  unfold minimum
  dsimp only
  split
  · rename_i hz
    have he : A.card = Fintype.card G := by have := A.card_le_univ; omega
    rw [hz, he] at e
    simp [hz, maximum] at h
    simp [cubic] at e
    linarith
  · linarith

theorem minimum_of_maximum (A : Finset G) (h : schur Aᶜ = maximum Aᶜ.card) :
    schur A = minimum (Fintype.card G) A.card := by
  have e := complement A
  rw [h, card_compl] at e
  unfold minimum
  dsimp only
  split
  · rename_i hz
    have he : A.card = Fintype.card G := by have := A.card_le_univ; omega
    rw [hz, he] at e
    simpa [maximum, cubic] using e
  · linarith

end TwoGroups
