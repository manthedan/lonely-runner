module

public import PoissonGaps.Integration
public import PoissonGaps.Finite

@[expose] public section
open Finset MeasureTheory Filter Topology
namespace PoissonGaps
noncomputable section

variable {x : ℕ → ℝ} {G : ℝ}

def dist (x : ℕ → ℝ) (p : ℕ × ℕ) := x p.2 - x p.1

theorem dist_pos (h : StrictMono x) {n : ℕ} {p : ℕ × ℕ} (hp : p ∈ pairs n) :
    0 < dist x p := sub_pos.mpr (h (mem_pairs.mp hp).1)

/-- Positive differences between the first n+1 points, per point. -/
def empirical (x : ℕ → ℝ) (n : ℕ) (u : ℝ) :=
  countTo (pairs (n+1)) (dist x) u / (n + 1 : ℝ)

theorem empirical_mono (x : ℕ → ℝ) (n : ℕ) : Monotone (empirical x n) :=
  fun _ _ h ↦ div_le_div_of_nonneg_right (count_mono _ _ h) (by positivity)

theorem empirical_nonneg (x : ℕ → ℝ) (n : ℕ) (u : ℝ) : 0 ≤ empirical x n u :=
  div_nonneg (count_nonneg ..) (by positivity)

theorem empirical_limit (h : StrictMono x) (hp : PoissonPairs x) (u : ℝ) (hu : 0 ≤ u) :
    Tendsto (fun n ↦ empirical x n u) atTop (𝓝 u) := by
  have hl := (hp 0 u hu).comp (tendsto_add_atTop_nat 1)
  rw [sub_zero] at hl
  apply hl.congr'
  refine Eventually.of_forall fun n ↦ ?_
  simp only [Function.comp_apply, Nat.cast_add, Nat.cast_one, empirical, countTo, dist]
  rw [sum_pairs (n+1) (fun i j ↦ step (x j-x i) u)]
  congr 1
  refine sum_congr rfl fun i _ ↦ sum_congr rfl fun j _ ↦ ?_
  simp only [step, sub_pos, h.lt_iff_lt, ← ite_and]
  by_cases hij : i < j
  · simp [hij,hij.ne]
  · simp [hij]

def testMean (x : ℕ → ℝ) (G : ℝ) (n : ℕ) :=
  (∑ p ∈ pairs (n+1), test G (dist x p)) / (n + 1 : ℝ)

theorem test_limit (h : StrictMono x) (hp : PoissonPairs x) (hG : 3/2 ≤ G) :
    Tendsto (testMean x G) atTop (𝓝 (area G)) := by
  apply (transform_limit _ (empirical_mono x) (empirical_nonneg x)
    (empirical_limit h hp) hG).congr'
  refine Eventually.of_forall fun n ↦ ?_
  dsimp only [testMean]
  rw [test_sum _ _ hG (fun _ hm ↦ (dist_pos h hm).le)]
  exact transform_scale _ _ _

theorem tent_limit (h : StrictMono x) (hp : PoissonPairs x) {T : ℝ} (ht : 0 ≤ T) :
    Tendsto (fun n : ℕ ↦
      (∑ p ∈ pairs (n+1), max (T-dist x p) 0) / (n + 1 : ℝ)) atTop (𝓝 (T^2/2)) := by
  have hl := integral_limit _ (empirical_mono x) (empirical_nonneg x)
    (empirical_limit h hp) le_rfl ht
  simp only [id_eq, integral_id, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_pow, sub_zero] at hl
  apply hl.congr'
  refine Eventually.of_forall fun n ↦ ?_
  dsimp only [empirical]
  rw [intervalIntegral.integral_div, count_integral]
  congr 1
  refine sum_congr rfl fun p hm ↦ ?_
  rw [step_area ht, ramp, max_eq_right (sub_nonpos.mpr (dist_pos h hm).le), sub_zero]

theorem const_limit (c : ℝ) :
    Tendsto (fun n : ℕ ↦ c / (n + 1 : ℝ)) atTop (𝓝 0) := by
  simpa only [mul_one_div, mul_zero] using
    (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul c

theorem span_limit (hx : UnitSpacing x) :
    Tendsto (fun n : ℕ ↦ (x n - x 0) / (n + 1 : ℝ)) atTop (𝓝 1) := by
  simpa only [← sub_div, sub_zero] using hx.2.2.sub (const_limit (x 0))

theorem long_finite (h : StrictMono x) (hG : 3/2 ≤ G) (n : ℕ) :
    (x n-x 0) / (n + 1 : ℝ) - (n : ℝ)/(n+1)/2 - testMean x G n/4176 ≤ longMass x G n := by
  have ha := finite_bound h hG n
  have e : (∑ i ∈ range n, debit G (gap x i)) =
      4176 * (x n-x 0 - n/2 -
        ∑ i ∈ range n, if G < gap x i then gap x i - 1/2 else 0) := by
    have es : (∑ i ∈ range n, (gap x i - 1/2)) = x n-x 0 - n/2 := by
      rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul]
      unfold gap
      rw [sum_range_sub]
      ring
    rw [← es, ← sum_sub_distrib, mul_sum]
    refine sum_congr rfl fun i _ ↦ ?_
    unfold debit
    split_ifs <;> linarith
  rw [e] at ha
  unfold testMean longMass dist
  have hd : (0 : ℝ) < n+1 := by positivity
  rw [div_right_comm (n : ℝ), div_right_comm (∑ p ∈ pairs (n+1), test G (x p.2-x p.1)),
    ← sub_div, ← sub_div]
  apply div_le_div_of_nonneg_right _ hd.le
  linarith

def margin (G : ℝ) := 1/2 - (G-1/2)^2/2 + 2023/(48*4176)

theorem mass_eventually (hx : UnitSpacing x) (hp : PoissonPairs x) (hG : 3/2 ≤ G)
    {a : ℝ} (ha : a < margin G) : ∀ᶠ n in atTop, a < longMass x G n := by
  have hl := ((span_limit hx).sub ((tendsto_natCast_div_add_atTop (1 : ℝ)).div_const 2)).sub
    ((test_limit hx.2.1 hp hG).div_const 4176)
  have he : 1 - (1 : ℝ)/2 - area G/4176 = margin G := by unfold margin area; ring
  rw [he] at hl
  filter_upwards [hl.eventually_const_lt ha] with n hn
  exact hn.trans_le (long_finite hx.2.1 hG n)

theorem mass_bound (hx : UnitSpacing x) (hp : PoissonPairs x) (hG : 3/2 ≤ G) :
    margin G ≤ liminf (longMass x G) atTop := by
  have hu : IsBoundedUnder (· ≤ ·) atTop (longMass x G) := by
    apply isBoundedUnder_of_eventually_le (a := (2 : ℝ))
    filter_upwards [hx.2.2.eventually_lt_const (by norm_num : (1:ℝ) < 2)] with n hn
    apply le_trans _ hn.le
    apply div_le_div_of_nonneg_right _ (by positivity)
    calc
      _ ≤ ∑ i ∈ range n, gap x i := by
        exact sum_le_sum fun i _ ↦ by split <;> linarith [gap_pos hx.2.1 i]
      _ ≤ x n := by unfold gap; rw [sum_range_sub]; linarith [hx.1 0]
  have hl : IsBoundedUnder (· ≥ ·) atTop (longMass x G) := by
    apply isBoundedUnder_of_eventually_ge (a := (0 : ℝ))
    refine Eventually.of_forall fun n ↦ div_nonneg (sum_nonneg ?_) (by positivity)
    intro i _
    split <;> linarith
  exact (le_liminf_iff hu.isCoboundedUnder_ge hl).mpr fun _ ↦ mass_eventually hx hp hG

end
end PoissonGaps
