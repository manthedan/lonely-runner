module

public import ReplacementRigidity.Active
public import ReplacementRigidity.Avoid
public import Mathlib.Analysis.Convex.SpecificFunctions.Basic

/-! The odd prime product controls the totient loss. Convexity gives the
separate lift loss 4^B for active denominator weight at most B. -/

@[expose] public section
open Finset
namespace ReplacementRigidity
noncomputable section

theorem odd_product (s : Finset ℕ) (hs : ∀ p ∈ s, 2 < p ∧ p % 2 = 1) :
    1 ≤ (2 * (s.card : ℝ) + 1) * (∏ p ∈ s, factor p) ^ 2 := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert p s hmax ih =>
    have hp : p ∉ s := fun h ↦ (hmax p h).false
    have ht : ∀ x ∈ s, 2 < x ∧ x % 2 = 1 := fun x h ↦ hs x (mem_insert_of_mem h)
    obtain ⟨hp2, hodd⟩ := hs p (mem_insert_self _ _)
    have hc : s.card ≤ p / 2 - 1 := by
      apply le_trans _ (card_range (p / 2 - 1)).le
      apply card_le_card_of_injOn fun x ↦ x / 2 - 1
      · intro x hx
        obtain ⟨h1, h2⟩ := ht x hx
        have := hmax x hx
        exact mem_range.mpr (by dsimp; omega)
      · intro x hx y hy e
        obtain ⟨_, _⟩ := ht x hx
        obtain ⟨_, _⟩ := ht y hy
        dsimp at e
        omega
    have h : 2 * (s.card : ℝ) + 3 ≤ p := by
      exact_mod_cast (by omega : 2 * s.card + 3 ≤ p)
    rw [card_insert_of_notMem hp, Nat.cast_add, Nat.cast_one, prod_insert hp, mul_pow,← mul_assoc]
    refine (ih ht).trans (mul_le_mul_of_nonneg_right ?_ (sq_nonneg _))
    let a : ℝ := 2 * s.card + 3
    have ha : 0 < a := by unfold a; positivity
    have h1 : 1 - 1 / a ≤ factor p :=
      sub_le_sub_left (one_div_le_one_div_of_le ha h) _
    have h2 : 0 ≤ 1 - 1 / a := by
      have hh : 1 ≤ a := by unfold a; linarith [Nat.cast_nonneg (α := ℝ) s.card]
      rw [sub_nonneg, div_le_iff₀ ha, one_mul]
      exact hh
    rw [show 2 * ((s.card : ℝ) + 1) + 1 = a by unfold a; ring]
    apply le_trans _ (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h2 h1 2) ha.le)
    field_simp
    unfold a
    nlinarith

def density (s : Finset ℕ) : ℝ := ∏ p ∈ s, factor p

theorem density_pos {s : Finset ℕ} (hs : ∀ p ∈ s, Nat.Prime p) : 0 < density s :=
  prod_pos fun p hp ↦ (Real.exp_pos _).trans_le (factor_exp (hs p hp).two_le)

theorem factor_four {d : ℕ} (hd : 2 ≤ d) :
    Real.exp (-(2 * Real.log 2) * (1 / (d : ℝ))) ≤ factor d := by
  have h : (2 : ℝ) ≤ d := by exact_mod_cast hd
  have h1 := one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 2) h
  have he := convexOn_exp.2 (Set.mem_univ (-Real.log 2)) (Set.mem_univ 0)
    (by positivity : 0 ≤ 2 * (1 / (d : ℝ)))
    (by linarith : 0 ≤ 1 - 2 * (1 / (d : ℝ))) (by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, Real.exp_neg, Real.exp_log (by norm_num :
    (0 : ℝ) < 2), Real.exp_zero] at he
  rw [show -(2 * Real.log 2) * (1 / (d : ℝ)) = 2 * (1 / (d : ℝ)) * (-Real.log 2) by ring]
  unfold factor
  linarith

namespace Race
variable (R : Race)

abbrev usable (q F : ℕ) := lifts R.g q F (R.active q) R.den

def LiftCost (q : ℕ) (P : ℝ) : Prop :=
  1 ≤ P ∧ ∀ F : ℕ, F.Coprime q → (R.g : ℝ) ≤ P * (R.usable q F).card

variable {R} {q : ℕ}

theorem weighted_cost (hq : q ∈ R.H) {B : ℝ} (hb : R.weight q ≤ B) :
    R.LiftCost q (Real.exp (2 * Real.log 2 * B)) := by
  have hB := (R.weight_nonneg q).trans hb
  have hlog := Real.log_pos (by norm_num : (1 : ℝ) < 2)
  refine ⟨Real.one_le_exp_iff.mpr (by positivity), fun F hf ↦ ?_⟩
  have h1 : Real.exp (-(2 * Real.log 2 * B)) ≤ ∏ v ∈ R.active q, factor (R.den v) := by
    apply le_trans (b := Real.exp (-(2 * Real.log 2) * R.weight q))
      (Real.exp_le_exp.mpr (by nlinarith [mul_le_mul_of_nonneg_left hb hlog.le]))
    rw [weight, mul_sum, Real.exp_sum]
    exact prod_le_prod₀ (fun _ _ ↦ (Real.exp_pos _).le) fun v hv ↦
      factor_four (den_large (mem_active.mp hv).1)
  rw [Real.exp_neg] at h1
  rw [mul_comm,← div_le_iff₀ (Real.exp_pos _), div_eq_mul_inv]
  exact (mul_le_mul_of_nonneg_left h1 (by positivity)).trans
    (lift_bound R.hg (mem_holes.mp hq).1 hf _ _ fun _ _ ↦ R.den_dvd _)
