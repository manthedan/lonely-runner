module

public import Replacement.Active
public import Replacement.Avoid

@[expose] public section
open Finset
namespace Replacement
noncomputable section

theorem odd_product (s : Finset ℕ) (hs : ∀ p ∈ s, 2 < p ∧ p % 2 = 1) :
    1 ≤ (2 * (s.card : ℝ) + 1) * (∏ p ∈ s, factor p)^2 := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert p s hmax ih =>
    have hp : p ∉ s := fun h ↦ (hmax p h).false
    have ht : ∀ x ∈ s, 2 < x ∧ x % 2 = 1 := fun x h ↦ hs x (mem_insert_of_mem h)
    obtain ⟨hp2,hodd⟩ := hs p (mem_insert_self _ _)
    have hc : s.card ≤ p / 2 - 1 := by
      apply le_trans _ (card_range (p / 2 - 1)).le
      apply card_le_card_of_injOn fun x ↦ x / 2 - 1
      · intro x hx
        obtain ⟨h1,h2⟩ := ht x hx
        have := hmax x hx
        exact mem_range.mpr (by dsimp; omega)
      · intro x hx y hy e
        obtain ⟨_,_⟩ := ht x hx
        obtain ⟨_,_⟩ := ht y hy
        dsimp at e
        omega
    have h : 2 * (s.card : ℝ) + 3 ≤ p := by
      exact_mod_cast (by omega : 2 * s.card + 3 ≤ p)
    rw [card_insert_of_notMem hp,Nat.cast_add,Nat.cast_one,prod_insert hp,mul_pow,← mul_assoc]
    refine (ih ht).trans (mul_le_mul_of_nonneg_right ?_ (sq_nonneg _))
    let a : ℝ := 2 * s.card + 3
    have ha : 0 < a := by unfold a; positivity
    have h1 : 1 - 1 / a ≤ factor p :=
      sub_le_sub_left (one_div_le_one_div_of_le ha h) _
    have h2 : 0 ≤ 1 - 1 / a := by
      have hh : 1 ≤ a := by unfold a; linarith [Nat.cast_nonneg (α := ℝ) s.card]
      rw [sub_nonneg,div_le_iff₀ ha,one_mul]
      exact hh
    rw [show 2 * ((s.card : ℝ) + 1) + 1 = a by unfold a; ring]
    apply le_trans _ (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h2 h1 2) ha.le)
    field_simp
    unfold a
    nlinarith

def sieveCost (k : ℕ) : ℝ := 2 * Real.sqrt (2 * k + 1)

theorem cost_one (k : ℕ) : 1 ≤ sieveCost k := by
  have hl := Real.sqrt_le_sqrt (show (1 : ℝ) ≤ 2 * k + 1 by
    linarith [Nat.cast_nonneg (α := ℝ) k])
  rw [Real.sqrt_one] at hl
  unfold sieveCost
  linarith

theorem cost_sq (k : ℕ) : sieveCost k ^ 2 = 4 * (2 * k + 1) := by
  rw [sieveCost,mul_pow,Real.sq_sqrt (by positivity)]
  norm_num

def density (s : Finset ℕ) : ℝ := ∏ p ∈ s, factor p

theorem density_pos {s : Finset ℕ} (hs : ∀ p ∈ s, Nat.Prime p) : 0 < density s :=
  prod_pos fun p hp ↦ (Real.exp_pos _).trans_le (factor_exp (hs p hp).two_le)

/-- The loss from sieving out k distinct primes is at most 2 sqrt(2k+1). -/
theorem prime_product {s : Finset ℕ} {k : ℕ} (hs : ∀ p ∈ s, Nat.Prime p)
    (hc : s.card ≤ k) : 1 ≤ sieveCost k * density s := by
  let t := s.erase 2
  have ht : ∀ p ∈ t, 2 < p ∧ p % 2 = 1 := by
    intro p hp
    obtain ⟨hne,h⟩ := mem_erase.mp hp
    exact ⟨lt_of_le_of_ne (hs p h).two_le (Ne.symm hne), (hs p h).eq_two_or_odd.resolve_left hne⟩
  have he : density t ≤ 2 * density s := by
    by_cases h : 2 ∈ s
    · unfold density t
      rw [← mul_prod_erase s factor h]
      norm_num [factor]
      linarith
    · simp only [t,erase_eq_of_notMem h]
      linarith [density_pos hs]
  have ht' : 0 < density t := density_pos fun p hp ↦ hs p (mem_of_mem_erase hp)
  have h1 : (t.card : ℝ) ≤ k := by exact_mod_cast card_erase_le.trans hc
  have h2 : 1 ≤ (sieveCost k * density s) ^ 2 := by
    rw [mul_pow,cost_sq,show 4 * (2 * (k : ℝ) + 1) * density s ^ 2 =
      (2 * k + 1) * (2 * density s)^2 by ring]
    exact (odd_product t ht).trans (mul_le_mul (by linarith) (pow_le_pow_left₀ ht'.le he 2)
      (sq_nonneg _) (by positivity))
  nlinarith [mul_nonneg (le_trans zero_le_one (cost_one k)) (density_pos hs).le]

namespace Race
variable (R : Race)

abbrev usable (q F : ℕ) := lifts R.g q F (R.active q) R.den

def LiftCost (q : ℕ) (P : ℝ) : Prop :=
  1 ≤ P ∧ ∀ F : ℕ, F.Coprime q → (R.g : ℝ) ≤ P * (R.usable q F).card

variable {R} {q : ℕ}

theorem weighted_cost (hq : q ∈ R.H) {B : ℝ} (hb : R.weight q ≤ B) :
    R.LiftCost q (Real.exp (2 * B)) := by
  have hB := (R.weight_nonneg q).trans hb
  refine ⟨Real.one_le_exp_iff.mpr (by positivity), fun F hf ↦ ?_⟩
  have h1 : Real.exp (-(2 * B)) ≤ ∏ v ∈ R.active q, factor (R.den v) := by
    apply le_trans (b := Real.exp (-2 * R.weight q)) (Real.exp_le_exp.mpr (by linarith))
    rw [weight,mul_sum,Real.exp_sum]
    exact prod_le_prod₀ (fun _ _ ↦ (Real.exp_pos _).le) fun v hv ↦
      factor_exp (den_large (mem_active.mp hv).1)
  rw [Real.exp_neg] at h1
  rw [mul_comm,← div_le_iff₀ (Real.exp_pos _),div_eq_mul_inv]
  exact (mul_le_mul_of_nonneg_left h1 (by positivity)).trans
    (lift_bound R.hg (mem_holes.mp hq).1 hf _ _ fun _ _ ↦ R.den_dvd _)

/-- Avoid one prime factor per active denominator, keeping only distinct primes. -/
theorem sparse_cost (hq : q ∈ R.H) : R.LiftCost q (sieveCost R.r) := by
  let S := (R.active q).image (fun v ↦ Nat.minFac (R.den v))
  have hp : ∀ p ∈ S, Nat.Prime p := by
    intro p h
    obtain ⟨v,hv,rfl⟩ := mem_image.mp h
    have := den_large (mem_active.mp hv).1
    exact Nat.minFac_prime (by omega)
  have hd : ∀ p ∈ S, p ∣ R.g := by
    intro p h
    obtain ⟨v,_,rfl⟩ := mem_image.mp h
    exact (Nat.minFac_dvd _).trans (R.den_dvd _)
  have hc : S.card ≤ R.r :=
    card_image_le.trans (card_le_card fun _ h ↦ (mem_filter.mp (mem_active.mp h).1).1)
  refine ⟨cost_one _,fun F hf ↦ ?_⟩
  have ht : lifts R.g q F S id ⊆ R.usable q F := by
    intro U h
    obtain ⟨hu,hf',ha⟩ := mem_filter.mp h
    exact mem_filter.mpr ⟨hu,hf',fun v hv he ↦
      ha _ (mem_image_of_mem _ hv) ((Nat.minFac_dvd _).trans he)⟩
  calc
    (R.g : ℝ) ≤ R.g * (sieveCost R.r * density S) :=
      le_mul_of_one_le_right (by positivity) (prime_product hp hc)
    _ = sieveCost R.r * (R.g * density S) := mul_left_comm _ _ _
    _ ≤ _ := mul_le_mul_of_nonneg_left
      ((lift_bound R.hg (mem_holes.mp hq).1 hf S id hd).trans (by exact_mod_cast card_le_card ht))
      (zero_le_one.trans (cost_one _))
