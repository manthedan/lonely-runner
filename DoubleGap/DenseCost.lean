import DoubleGap.DenseCredit

/-! The two weighted endpoint consequences in the geometry argument. -/
open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {n : ℝ} {v u : ℕ} {V S : Finset ℕ} {m T : ℝ} {w : ℕ → ℝ}

theorem mean_pos (hp : posSpeeds S) (he : S.Nonempty) (hm : m = avgSp S) : 0 < m := by
  rw [hm,avgSp]
  apply div_pos
  · exact Finset.sum_pos (fun v hv => by exact_mod_cast hp v hv) he
  · exact_mod_cast Finset.card_pos.mpr he

theorem mean_total (he : S.Nonempty) (hm : m = avgSp S) :
    (∑ v ∈ S, (v:ℝ)) = m*S.card := by
  have h : (0:ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr he
  exact (eq_div_iff h.ne').mp hm |>.symm

theorem weight_bounds (hm : 0 < m) (v : ℕ) : 0 ≤ wt m v ∧ wt m v ≤ 1 := by
  unfold wt
  exact ⟨le_min zero_le_one (by positivity), min_le_left _ _⟩

private theorem allowance_one (hn : 24 ≤ n) (he : S.Nonempty) (hm : m = avgSp S)
    (w : ℕ → ℝ) (v : ℕ) :
    (∑ u ∈ S, allowance n 1 w v u) =
      (1-alpha n S)/2 * (w v/n) * (1+m/v) := by
  have hn' : 0 < n := by linarith
  simp only [allowance,discount,ite_true,mul_one,
    ← Finset.sum_div, ← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_const,
    nsmul_eq_mul, mean_total he hm]
  unfold alpha fracN
  ring

theorem high_rows (hn : 24 ≤ n) (hp : posSpeeds S) (he : S.Nonempty)
    (hT : (T : UnitAddCircle) ∈ safeCircle S (rad n)) (ht : TentBound)
    (hm : m = avgSp S) :
    (∑ v ∈ S.filter (fun (v : ℕ) => m < (v:ℝ)),
      (alpha n S + (1 - alpha n S)/2 * (1 - m/v))) / n ≤ costC n S := by
  let w := fun v : ℕ => if m < (v:ℝ) then (1:ℝ) else 0
  have hw (v : ℕ) (_ : v ∈ S) : 0 ≤ w v ∧ w v ≤ 1 := by
    dsimp [w]
    split <;> norm_num
  have hc := weighted_credit hn hp he hT ht (k := 1) (Or.inl rfl) hw
  rw [one_mul] at hc
  simp_rw [allowance_one hn he hm] at hc
  apply le_trans _ (sub_le_iff_le_add.mpr hc)
  rw [Finset.sum_filter, Finset.sum_div, ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro v _
  dsimp [w]
  split <;> exact le_of_eq (by ring)

private theorem wt_id (hm : 0 < m) (hv : 0 < v) :
    wt m v = 1 - max (1 - (v:ℝ)/m) 0 ∧
    wt m v * (m/v - 1) = max (1 - (v:ℝ)/m) 0 - max (1 - m/v) 0 := by
  have hv' : (0:ℝ) < v := by exact_mod_cast hv
  unfold wt
  rcases le_total (v:ℝ) m with h|h
  · have h₁ := (div_le_one hm).mpr h
    have h₂ := (one_le_div hv').mpr h
    rw [min_eq_right h₁, max_eq_left (sub_nonneg.mpr h₁),
      max_eq_right (sub_nonpos.mpr h₂)]
    constructor
    · ring
    · field_simp
      ring
  · have h₁ := (one_le_div hm).mpr h
    have h₂ := (div_le_one hv').mpr h
    rw [min_eq_left h₁, max_eq_right (sub_nonpos.mpr h₁),
      max_eq_left (sub_nonneg.mpr h₂)]
    constructor <;> ring

private theorem broad_sum (hn : 24 ≤ n) (hp : posSpeeds S) (he : S.Nonempty)
    (hm : m = avgSp S) :
    (∑ v ∈ S, ∑ u ∈ S, allowance n 1 (wt m) v u) - (∑ v ∈ S, wt m v/n) =
      (1-alpha n S)/2 * (negJ n S m - posP n S m) -
        alpha n S * (1-alpha n S - negJ n S m) := by
  have hm' := mean_pos hp he hm
  have h₁ : (∑ v ∈ S, wt m v/n) = 1-alpha n S-negJ n S m := by
    have h : (∑ v ∈ S, wt m v) =
        ∑ v ∈ S, (1 - max (1 - (v:ℝ)/m) 0) :=
      Finset.sum_congr rfl fun v hv => (wt_id hm' (hp v hv)).1
    rw [← Finset.sum_div,h,Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul]
    unfold alpha fracN negJ
    ring
  have h₂ : (∑ v ∈ S, wt m v * (m/v - 1)/n) = negJ n S m - posP n S m := by
    rw [← Finset.sum_div, negJ,posP,← sub_div, ← Finset.sum_sub_distrib]
    exact congrArg (· / (n:ℝ)) (Finset.sum_congr rfl fun v hv => (wt_id hm' (hp v hv)).2)
  calc
    _ = (1-alpha n S)/2 * (∑ v ∈ S, wt m v * (m/v-1)/n) -
        alpha n S * (∑ v ∈ S, wt m v/n) := by
      rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro v _
      rw [allowance_one hn he hm]
      ring
    _ = _ := by rw [h₁,h₂]

private theorem pair_lower (hn : 24 ≤ n) (hm : 0 < m) (hv : 0 < v) (hu : 0 < u) :
    2 * (wt m v * wt m u * gap (parA n v u)/(n:ℝ)^2) ≤
      (allowance n 1 (wt m) v u - allowance n 2 (wt m) v u) +
      (allowance n 1 (wt m) u v - allowance n 2 (wt m) u v) := by
  have hv' : (0:ℝ) < v := by exact_mod_cast hv
  have hu' : (0:ℝ) < u := by exact_mod_cast hu
  have hn' : 0 < n := by linarith
  have hgap : 0 ≤ gap (parA n v u) := by
    unfold gap
    split
    · rcases le_total (parA n v u) 1 with h|h
      · exact le_max_of_le_left (sub_nonneg.mpr h)
      · exact le_max_of_le_right (mul_nonneg (by norm_num) (sub_nonneg.mpr h))
    · split <;> norm_num
  have hwv := weight_bounds hm v
  have hwu := weight_bounds hm u
  have h1 := mul_le_of_le_one_right hwv.1 hwu.2
  have h2 := mul_le_of_le_one_left hwu.1 hwv.2
  have hav : 2 ≤ (u:ℝ)/v + (v:ℝ)/u := by
    field_simp
    nlinarith [sq_nonneg ((u:ℝ)-v)]
  have h3 := mul_le_mul_of_nonneg_left hav (mul_nonneg hwv.1 hwu.1)
  have h4 := mul_le_mul_of_nonneg_right h1 (show 0 ≤ 1+(u:ℝ)/v by positivity)
  have h5 := mul_le_mul_of_nonneg_right h2 (show 0 ≤ 1+(v:ℝ)/u by positivity)
  have h6 : 4*(wt m v * wt m u) ≤
      wt m v * (1+(u:ℝ)/v) + wt m u * (1+(v:ℝ)/u) := by
    linarith only [h3,h4,h5]
  simp only [allowance,discount,ite_true,
    ite_eq_right (by norm_num : (2:ℝ) ≠ 1),parA_symm n u v]
  have h7 := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right h6 hgap)
    (show (0:ℝ) ≤ 2*(n:ℝ)^2 by positivity)
  linear_combination h7

theorem pair_cost (hn : 24 ≤ n) (hp : posSpeeds S) (he : S.Nonempty)
    (hT : (T : UnitAddCircle) ∈ safeCircle S (rad n)) (ht : TentBound)
    (hm : m = avgSp S) : pairCost n S m ≤ costK n S m := by
  have hm' := mean_pos hp he hm
  have hw (v) (_ : v ∈ S) := weight_bounds hm' v
  have hc := weighted_credit hn hp he hT ht (k := 2) (Or.inr rfl) hw
  have heq := broad_sum hn hp he hm
  have hs := Finset.sum_le_sum (s := S) fun v hv => Finset.sum_le_sum (s := S)
    fun u hu => pair_lower hn hm' (hp v hv) (hp u hu)
  simp_rw [← Finset.mul_sum,← Finset.sum_div, Finset.sum_add_distrib] at hs
  rw [Finset.sum_comm (s := S) (t := S)
    (f := fun v u => allowance n 1 (wt m) u v - allowance n 2 (wt m) u v)] at hs
  simp_rw [Finset.sum_sub_distrib] at hs
  unfold pairCost costK
  linarith only [hc,heq,hs]

end LonelyRunner.DoubleGap.Dense
