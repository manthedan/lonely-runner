module

public import Replacement.Outliers

@[expose] public section
open Finset
namespace Replacement
noncomputable section

def endConstant := 4 * (72 * Real.exp 2 * outlierConstant + 1)

theorem end_one : 1 ≤ endConstant := by
  unfold endConstant
  linarith [mul_pos (Real.exp_pos 2) (zero_lt_one.trans_le outlier_one)]

namespace Race.Budget
variable {R : Race} {K q : ℕ} {W u : ℝ} (h : R.Budget K W u)
include h

theorem test_count (hq : q ∈ R.nearEnd K) :
    ((R.finalTests q K).card : ℝ) ≤ 72 * Real.exp 2 * outlierConstant * u := by
  obtain ⟨hg,hd⟩ := mem_filter.mp hq
  obtain ⟨⟨ht,_⟩,hb⟩ := mem_good.mp hg
  have hs : R.light K ⊆ R.H := fun _ hv ↦ (mem_good.mp (mem_filter.mp hv).1).1.1
  have ht' : ∀ t ∈ R.light K, R.Paired t ∧ R.mult t ≤ K := by
    intro t hv
    obtain ⟨hg,hk⟩ := mem_filter.mp hv
    exact ⟨(mem_good.mp hg).1.2,hk⟩
  rw [mul_assoc (72 * Real.exp 2)]
  exact (final_upper h.k ht hd hb hs ht').trans (mul_le_mul_of_nonneg_left h.outliers (by positivity))

theorem final_gap (hq : q ∈ R.nearEnd K) :
    R.gap q ≤ endConstant * sieveCost K * u * loss q := by
  have ht := (mem_good.mp (mem_filter.mp hq).1).1.1
  apply (final_lower ht K h.control).trans
  have h₁ := mul_le_mul_of_nonneg_right (h.test_count hq) (loss_pos q).le
  have h₂ := h.error.trans (le_mul_of_one_le_right h.u_pos.le (loss_one q))
  apply le_trans (mul_le_mul_of_nonneg_left (add_le_add h₁ h₂)
    (mul_nonneg (by norm_num) (zero_le_one.trans (cost_one K))))
  unfold endConstant
  exact le_of_eq (by ring)

/-- The remaining holes would have to fit in a variable terminal interval
of total cardinality O(sqrt(K) * u), while there are at least (K-10)u. -/
theorem squeeze : (K : ℝ) ≤ 10 + tailConstant * endConstant * sieveCost K := by
  have ha : W ≤ endConstant * sieveCost K * u :=
    h.uk.trans (le_mul_of_one_le_left h.u_pos.le
      (one_le_mul_of_one_le_of_one_le end_one (cost_one K)))
  have hc : ((R.nearEnd K).card : ℝ) ≤ tailConstant * (endConstant * sieveCost K * u) := by
    apply tail_count h.control ha
    intro q hq
    obtain ⟨hp,hqn,_⟩ := mem_holes.mp (mem_good.mp (mem_filter.mp hq).1).1.1
    exact ⟨hp,hqn.le,h.final_gap hq⟩
  apply (mul_le_mul_iff_left₀ h.u_pos).mp
  linarith [h.near_many,h.size]

end Race.Budget

theorem choose_cutoff : ∃ K : ℕ, 1 ≤ K ∧
    10 + tailConstant * endConstant * sieveCost K < K := by
  let c := tailConstant * endConstant
  obtain ⟨K,hK⟩ := exists_nat_gt (max 20 (48 * c^2))
  obtain ⟨h₁,h₂⟩ := max_lt_iff.mp hK
  have hp : (0 : ℝ) < K := by linarith
  refine ⟨K,by exact_mod_cast (show (1 : ℝ) ≤ K by linarith),?_⟩
  by_contra! hn
  have hl : (K : ℝ) < 2*c*sieveCost K := by unfold c; linarith
  have h := pow_lt_pow_left₀ hl hp.le (by decide : 2 ≠ 0)
  rw [mul_pow,cost_sq] at h
  have hs : 4 * (2 * (K : ℝ) + 1) ≤ 12 * K := by linarith
  have ht := h.trans_le (mul_le_mul_of_nonneg_left hs (sq_nonneg (2*c)))
  linarith [mul_lt_mul_of_pos_right h₂ hp]

/-- Fix K first. A single positive fraction pays for the large-n threshold
and both moment bounds. No choice depends on g or on the speed ceiling. -/
theorem rigidity : ∃ α : ℝ, 0 < α ∧ ∀ R : Race,
    (R.r : ℝ) ≤ α * R.n → Matched R.n R.g R.V := by
  obtain ⟨K,hk,hK⟩ := choose_cutoff
  let D := (K : ℝ) * 2^K
  have hk' : (1 : ℝ) ≤ K := by exact_mod_cast hk
  have hp := zero_lt_one.trans_le hk'
  have hd : 1 ≤ D := one_le_mul_of_one_le_of_one_le hk' (one_le_pow₀ (by norm_num))
  obtain ⟨N,hN,hlarge⟩ := controlled_exists (3000 * D^2)
    (by nlinarith [one_le_pow₀ hd (n := 2)])
  let B := (K : ℝ) * (scale K)^2 * momentConstant
  let C := (K : ℝ) * (100 * K * A)^2 * momentConstant
  let Z := max N (max B C)
  have hz : N ≤ Z := le_max_left _ _
  have hz' := (zero_lt_one.trans_le hN).trans_le hz
  refine ⟨1/Z,by positivity,?_⟩
  intro R hr
  by_contra hu
  have h₁ := Race.failed_pos (R := R) hu
  have h₂ : Z * R.r ≤ R.n := by
    rw [one_div,inv_mul_eq_div] at hr
    rw [mul_comm]
    exact (le_div_iff₀ hz').mp hr
  have hn : N ≤ R.n := hz.trans ((le_mul_of_one_le_right hz'.le h₁).trans h₂)
  obtain ⟨W,hw,hen⟩ := hlarge R.n hn
  have hs := Race.sparse_range (R := R) hu hw hd hen
  let u := (R.r : ℝ) / K
  have he : (R.r : ℝ) = K * u := (mul_div_cancel₀ _ hp.ne').symm
  have hb : R.Budget K W u := by
    refine ⟨hk,hw,he,?_,?_,?_⟩
    · apply (le_div_iff₀ hp).mpr
      unfold D at hs
      linarith
    · have hl : B ≤ Z := (le_max_left B C).trans (le_max_right _ _)
      exact (mul_le_mul_of_nonneg_right hl (by positivity)).trans h₂
    · have hl : C ≤ Z := (le_max_right B C).trans (le_max_right _ _)
      exact (mul_le_mul_of_nonneg_right hl (by positivity)).trans h₂
  exact hK.not_ge hb.squeeze
