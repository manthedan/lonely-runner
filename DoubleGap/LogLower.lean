import DoubleGap.Factors

/-! The endpoint cost forces a large logarithmic gcd on most of the weighted pairs. -/

noncomputable section
namespace LonelyRunner.DoubleGap

theorem log210 : 5.25 ≤ Real.log 210 := by
  have he : Real.exp 1 ≤ 11/4 := by
    refine le_trans (Real.exp_bound' (by norm_num : (0:ℝ) ≤ 1) le_rfl (n := 5) (by decide)) ?_
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hh := pow_le_pow_left₀ (Real.exp_pos _).le he 21
  rw [← Real.exp_nat_mul] at hh
  have ht : (21:ℝ) ≤ Real.log ((210:ℝ)^4) := by
    rw [Real.le_log_iff_exp_le (by norm_num)]
    norm_num at hh
    linarith
  rw [Real.log_pow] at ht
  push_cast at ht
  linarith

private theorem weighted_log {a b t : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : 0 < t) (h : a+b ≤ 2*t) : a*b-(a+b)/2 ≤ a*b*Real.log t := by
  have h₁ := Real.log_le_sub_one_of_pos (inv_pos.mpr ht)
  rw [Real.log_inv] at h₁
  have h₂ : a*b*t⁻¹ ≤ (a+b)/2 := by
    rw [← div_eq_mul_inv, div_le_iff₀ ht]
    nlinarith only [sq_nonneg (a-b), mul_le_mul_of_nonneg_left h (add_nonneg ha hb)]
  linarith only [mul_le_mul_of_nonneg_left h₁ (mul_nonneg ha hb), h₂]

private theorem log_gap {A L : ℝ} (hL : 5.25 ≤ L) (ha : 0 < A) (hb : A < 16) :
    Real.log A ≤ L * (2.01) * gap A := by
  by_cases h : 3/4 ≤ A ∧ A ≤ 5/4
  case neg =>
    have ht : Real.log A ≤ 4 := by
      rw [Real.log_le_iff_le_exp ha]
      refine hb.le.trans ((le_trans ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 4) 5)))
      norm_num [Finset.sum_range_succ, Nat.factorial]
    linarith only [ht, gap_outside h, mul_le_mul_of_nonneg_right hL (gap_nonneg A)]
  have h₁ := Real.log_le_sub_one_of_pos ha
  have h₂ : 2*(A-1) ≤ gap A := by
    unfold gap
    simp only [ite_eq_left h]
    exact le_max_right _ _
  nlinarith only [h₁,h₂, gap_nonneg A, mul_le_mul_of_nonneg_right hL (gap_nonneg A)]

private theorem pair_log_lower {n : ℝ} {x y : ℕ} {M : ℝ} (hn : 0 < n) (hm : 0 < M)
    (hL : 5.25 ≤ Real.log (M/n)) (hx : 0 < x) :
    Real.log (M/n) * (wt M x * wt M y) -
      (Real.log (M/n) * (2.01)) * (wt M x * wt M y * gap (parA n x y)) +
      (wt M x * wt M y - (wt M x + wt M y)/2) ≤ wt M x * wt M y * Real.log (x.gcd y) := by
  have h₁ := weight_nonneg hm x
  have h₂ := weight_nonneg hm y
  have hw := mul_nonneg h₁ h₂
  have hg := Nat.gcd_pos_of_pos_left y hx
  have hp : (0:ℝ) < parA n x y := by rw [par_formula]; positivity
  rcases lt_or_ge (parA n x y) 16 with h|h
  · let t := ((x:ℝ)+y)/(2*M)
    have ht : 0 < t := by unfold t; positivity
    have hdt : wt M x + wt M y ≤ 2*t := by
      apply le_trans (add_le_add (min_le_right (1:ℝ) ((x:ℝ)/M)) (min_le_right _ ((y:ℝ)/M)))
      exact le_of_eq (by unfold t; field_simp)
    have hlog : Real.log (x.gcd y) =
        Real.log (M/n) + Real.log t - Real.log (parA n x y) := by
      rw [← Real.log_mul (by positivity) ht.ne', ← Real.log_div (by positivity) hp.ne']
      congr 1
      unfold t
      rw [par_formula]
      field_simp
    rw [hlog]
    linarith only [weighted_log h₁ h₂ ht hdt, mul_le_mul_of_nonneg_left (log_gap hL hp h) hw]
  · have hmx := mul_le_mul_of_nonneg_right (weight_le_one M x) h₂
    have hmy := mul_le_mul_of_nonneg_left (weight_le_one M y) h₁
    have hg' : (1:ℝ) ≤ x.gcd y := by exact_mod_cast hg
    have h' : ¬ (3/4 ≤ parA n x y ∧ parA n x y ≤ 5/4) := by intro hi; linarith [hi.2]
    rw [gap, ite_eq_right h', ite_eq_left h]
    linarith only [hmx,hmy,mul_nonneg hw (Real.log_nonneg hg'),
      mul_nonneg (show 0 ≤ Real.log (M/n) by linarith) hw]

private theorem summed_log_lower {n : ℝ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hL : 5.25 ≤ Real.log (M/n)) :
    (n:ℝ)^2 * (Real.log (M/n) * ((mass n M T)^2 - 2.01*pairCost n T M)
      - mass n M T * negJ n T M) ≤ ∑ x ∈ T, ∑ y ∈ T, wt M x * wt M y * Real.log (x.gcd y) := by
  have h := Finset.sum_le_sum (s := T) fun x hx => Finset.sum_le_sum (s := T) fun y _ =>
    pair_log_lower (y := y) hn hb.pos hL (hb.speed x hx)
  refine le_trans (le_of_eq ?_) h
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_div,
    Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum]
  unfold mass pairCost negJ
  rw [← Finset.sum_mul]
  have he := weight_sum M T
  rw [he]
  field_simp
  ring

theorem energy_lower {n : ℝ} {X : ℕ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hX : ∀ x ∈ T, x ≤ X) (hL : 5.25 ≤ Real.log (M/n)) :
    0.563 * Real.log (M/n) - 0.15 ≤ energy (freq n M T) (primesTo X) X / mass n M T := by
  have h := (summed_log_lower hn hb hL).trans (log_gcd_upper hn hb hX)
  have he := (mul_le_mul_iff_right₀ (by positivity : 0 < (n:ℝ)^2)).mp h
  have hs := hb.good
  have hs' : 0 < mass n M T := by linarith
  have hm : 0.563*mass n M T ≤ (mass n M T)^2 - (2.01)*pairCost n T M := by
    nlinarith only [hs, hb.cost, sq_nonneg (mass n M T - 0.8)]
  rw [le_div_iff₀ hs']
  linarith only [he, mul_le_mul_of_nonneg_left hm (show 0 ≤ Real.log (M/n) by linarith),
    mul_le_mul_of_nonneg_left hb.loss hs'.le]

end LonelyRunner.DoubleGap
