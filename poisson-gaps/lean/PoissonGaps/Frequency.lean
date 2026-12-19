module

public import PoissonGaps.Cover

@[expose] public section
open Finset Filter Topology
namespace PoissonGaps
noncomputable section

variable {x : ℕ → ℝ} {T : ℝ}

/-- Choose the asymptotically optimal multiplier 1+T. -/
theorem tail_eventually (hx : UnitSpacing x) (hp : PoissonPairs x) (ht : 0 < T)
    {a : ℝ} (ha : 1/(1+T) < a) : ∀ᶠ n in atTop, tail x T n < a := by
  have hl := (((span_limit hx).add (const_limit T)).const_mul ((1+T)^2)).add
    ((tent_limit hx.2.1 hp ht.le).const_mul 2)
  have hb : (1+T)^2 * (1+0) + 2 * (T^2/2) < (1+T)^2 * a + 2*(1+T)*T - T := by
    have hh := (div_lt_iff₀ (by linarith : 0 < 1+T)).mp ha
    linarith [mul_lt_mul_of_pos_left hh (by linarith : 0 < 1+T)]
  filter_upwards [hl.eventually_lt_const hb] with n hn
  have hd : (0 : ℝ) < n+1 := by positivity
  have hn' := (div_lt_iff₀ hd).mp (show
    ((1+T)^2 * (x n-x 0 + T) + 2 * ∑ p ∈ pairs (n+1), max (T-dist x p) 0) /
      (n + 1 : ℝ) < (1+T)^2 * a + 2*(1+T)*T - T by
        rw [add_div, mul_div_assoc, add_div, mul_div_assoc]
        exact hn)
  unfold tail
  apply (div_lt_iff₀ hd).mpr
  apply lt_of_mul_lt_mul_left _ (sq_nonneg (1+T))
  linarith only [hn', cs hx.2.1 ht.le n (1+T)]

theorem tail_bound (hx : UnitSpacing x) (hp : PoissonPairs x) (ht : 0 < T) :
    limsup (tail x T) atTop ≤ 1/(1+T) := by
  have hu : IsBoundedUnder (· ≤ ·) atTop (tail x T) :=
    isBoundedUnder_of_eventually_le
      ((tail_eventually hx hp ht (lt_add_one (1/(1+T)))).mono fun _ h ↦ h.le)
  have hl : IsBoundedUnder (· ≥ ·) atTop (tail x T) := by
    apply isBoundedUnder_of_eventually_ge (a := (0 : ℝ))
    exact Eventually.of_forall fun _ ↦ div_nonneg
      (sum_nonneg fun _ _ ↦ le_max_right _ _) (by positivity)
  exact (limsup_le_iff hl.isCoboundedUnder_le hu).mpr fun _ ↦ tail_eventually hx hp ht

theorem mass_split (x : ℕ → ℝ) (n : ℕ) :
    longMass x (151/100) n ≤
      (50000-1/2) * frequency x (151/100) n + tail x 50000 n := by
  unfold longMass frequency tail
  rw [← mul_div_assoc, ← add_div, mul_sum, ← sum_add_distrib]
  apply div_le_div_of_nonneg_right _ (by positivity)
  refine sum_le_sum fun i _ ↦ ?_
  split <;> linarith [le_max_left (gap x i-50000) 0, le_max_right (gap x i-50000) 0]

theorem freq_bound (hx : UnitSpacing x) (hp : PoissonPairs x) :
    (1/25000 - 1/50001)/(50000-1/2) < liminf (frequency x (151/100)) atTop := by
  have hu : IsBoundedUnder (· ≤ ·) atTop (frequency x (151/100)) := by
    apply isBoundedUnder_of_eventually_le (a := (1 : ℝ))
    refine Eventually.of_forall fun n ↦ (div_le_iff₀ (by positivity : (0:ℝ) < n+1)).mpr ?_
    calc
      _ ≤ ∑ _ ∈ range n, (1 : ℝ) := sum_le_sum fun i _ ↦ by split <;> norm_num
      _ ≤ _ := by simp
  have hl : IsBoundedUnder (· ≥ ·) atTop (frequency x (151/100)) := by
    apply isBoundedUnder_of_eventually_ge (a := (0 : ℝ))
    refine Eventually.of_forall fun _ ↦ div_nonneg (sum_nonneg ?_) (by positivity)
    intro i _
    split <;> norm_num
  apply lt_of_lt_of_le (b := (1/25000 - 1/50001)/(50000-1/2) + 1/10^14) (by norm_num)
  apply (le_liminf_iff hu.isCoboundedUnder_ge hl).mpr
  intro b hb
  filter_upwards [mass_eventually hx hp (by norm_num : (3:ℝ)/2 ≤ 151/100)
      (show 1/25000 + 1/10^9 < margin (151/100) by norm_num [margin]),
    tail_eventually hx hp (by norm_num : (0:ℝ) < 50000)
      (show 1/(1+50000 : ℝ) < 1/50001 + 1/10^10 by norm_num)] with n hm ht
  linarith only [hb,hm,ht,mass_split x n]

end
end PoissonGaps
