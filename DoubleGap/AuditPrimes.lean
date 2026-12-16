import DoubleGap.AuditSieve

/-! Transferring the finite integer certificates to the real Euler product
and the three real sums. -/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace PrimeCert

lemma cap_nonneg (p : ℕ) : 0 ≤ primeCap p := by
  unfold primeCap
  split_ifs <;> positivity

lemma cap_le {p : ℕ} (hp : 2 ≤ p) : primeCap p ≤ (c p:ℝ)/1000000 := by
  have hp0 : 0 < p := by omega
  have hceil := Nat.lt_mul_div_succ (U+p-1) hp0
  rw [mul_add,mul_one] at hceil
  have hx : U ≤ p*((U+p-1)/p) := by omega
  have hx' : (1000000:ℝ) ≤ p * (((U+p-1)/p:ℕ):ℝ) := by
    change (U:ℝ) ≤ _
    exact_mod_cast hx
  have hr : (0:ℝ) < p := by exact_mod_cast hp0
  unfold primeCap c
  split_ifs <;> norm_num
  field_simp
  nlinarith only [hx']

lemma exponent_le {p : ℕ} (hp : p ∈ accepted 2000) :
    -1+4.5*primeCap p ≤ -(h p:ℝ)/100 := by
  have hx : 20000*(h p:ℝ)+9*(c p:ℝ) ≤ 2*1000000 := by
    change _ ≤ 2*(U:ℝ)
    exact_mod_cast (roots_check p hp).2.2.1
  linarith only [hx,cap_le (two_le hp)]

lemma root_bound {p : ℕ} (hp : p ∈ accepted 2000) :
    (p:ℝ)^(-1+4.5*primeCap p) ≤ (t p:ℝ) / U := by
  have hp1 := two_le hp
  have hp2 : (1:ℝ) ≤ p := by exact_mod_cast (show 1 ≤ p by omega)
  have hp0 : (0:ℝ) < p := by linarith
  have hu : (0:ℝ) < U := by norm_num [U]
  apply le_trans (Real.rpow_le_rpow_of_exponent_le hp2 (exponent_le hp))
  apply (pow_le_pow_iff_left₀ (Real.rpow_nonneg hp0.le _) (by positivity)
    (by decide : (100:ℕ) ≠ 0)).mp
  rw [← Real.rpow_mul_natCast hp0.le, show -(h p:ℝ)/100 * ((100:ℕ):ℝ) = -(h p:ℝ)
    by norm_num, Real.rpow_neg hp0.le, Real.rpow_natCast, div_pow, inv_eq_one_div,
    div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  exact_mod_cast (roots_check p hp).2.1

lemma first_weight {p : ℕ} (hp : p ∈ accepted 2000) (h19 : p ≤ 19) :
    (p:ℝ)^(4.5*(primeCap p)^2/0.8 : ℝ) ≤ (w p:ℝ)/U := by
  have hp1 := two_le hp
  have hp2 : (1:ℝ) ≤ p := by exact_mod_cast (show 1 ≤ p by omega)
  have hp0 : (0:ℝ) < p := by linarith
  have hu : (0:ℝ) < U := by norm_num [U]
  obtain ⟨hexp,hpow⟩ := (roots_check p hp).2.2.2.2 h19
  have he : 4500*(c p:ℝ)^2 ≤ 8*1000000^2*(e p:ℝ) := by
    change _ ≤ 8*(U:ℝ)^2*(e p:ℝ)
    exact_mod_cast hexp
  have hE : 4.5*(primeCap p)^2/0.8 ≤ (e p:ℝ)/100 := by
    have hb := pow_le_pow_left₀ (cap_nonneg p) (cap_le hp1) 2
    rw [div_pow] at hb
    norm_num at hb ⊢
    linarith only [he,hb]
  apply le_trans (Real.rpow_le_rpow_of_exponent_le hp2 hE)
  apply (pow_le_pow_iff_left₀ (Real.rpow_nonneg hp0.le _) (by positivity)
    (by decide : (100:ℕ) ≠ 0)).mp
  rw [← Real.rpow_mul_natCast hp0.le, show (e p:ℝ)/100 * ((100:ℕ):ℝ) = (e p:ℝ)
    by norm_num, Real.rpow_natCast, div_pow, le_div_iff₀ (by positivity)]
  exact_mod_cast hpow

lemma den_pos {p : ℕ} (hp : p ∈ accepted 2000) : 0 < (den p:ℝ) := by
  have h : 0 < den p := Nat.mul_pos (lt_of_lt_of_le (by decide) (two_le hp))
    (Nat.sub_pos_of_lt (roots_check p hp).1)
  exact_mod_cast h

lemma denominator_pos {p : ℕ} (hp : p ∈ accepted 2000) :
    0 < (denominator p:ℝ) := by
  have hden := den_pos hp
  have hu : (0:ℝ) < U := by norm_num [U]
  have hp0 : (0:ℝ) < p := by
    exact_mod_cast (lt_of_lt_of_le (by decide : 0 < 2) (two_le hp))
  unfold denominator
  split_ifs <;> push_cast <;> positivity

lemma approx_ge {p : ℕ} (hp : p ∈ accepted 2000) : 1 ≤ approx p := by
  rw [approx, one_le_div (denominator_pos hp)]
  exact_mod_cast (roots_check p hp).2.2.2.1

lemma local_bound {p : ℕ} (hp : p ∈ accepted 2000) :
    0 ≤ localUpper p ∧ localUpper p ≤ (num p:ℝ)/den p := by
  have hp1 := two_le hp
  have h1 : (1:ℝ) ≤ p := by exact_mod_cast (show 1 ≤ p by omega)
  have h0 : (0:ℝ) < p := by linarith
  have hu : (0:ℝ) < U := by norm_num [U]
  have ht : (t p:ℝ) < U := by exact_mod_cast (roots_check p hp).1
  have hc : 0 < 1 - (t p:ℝ)/U := sub_pos.mpr ((div_lt_one hu).mpr ht)
  have hl := root_bound hp
  have hnum : 0 ≤ 1-1/(p:ℝ) := sub_nonneg.mpr ((div_le_one h0).mpr h1)
  unfold localUpper
  constructor
  · exact div_nonneg hnum (by linarith)
  apply le_trans (div_le_div_of_nonneg_left hnum hc (sub_le_sub_left hl 1))
  apply le_of_eq
  rw [num, den, Nat.cast_mul, Nat.cast_mul, Nat.cast_sub (show 1 ≤ p by omega),
    Nat.cast_sub (roots_check p hp).1.le, Nat.cast_one]
  have hz : (0:ℝ) < U - (t p:ℝ) := by linarith
  field_simp

lemma factor_bound {p : ℕ} (hp : p ∈ accepted 2000) :
    0 ≤ smallFactor p ∧ smallFactor p ≤ approx p := by
  obtain ⟨h0,hb⟩ := local_bound hp
  by_cases h19 : p ≤ 19
  · rw [smallFactor, ite_eq_left h19]
    have hp1 := two_le hp
    have h1 : (1:ℝ) ≤ p := by exact_mod_cast (show 1 ≤ p by omega)
    have hpos : (0:ℝ) < p := by linarith
    have hu : (0:ℝ) < U := by norm_num [U]
    have hd := den_pos hp
    have hfirst : 0 ≤ 1+(localUpper p-1)/p := by
      have hx : (-1:ℝ) ≤ (localUpper p-1)/p := (le_div_iff₀ hpos).mpr (by linarith)
      linarith only [hx]
    have hw := first_weight hp h19
    have hl : 1+(localUpper p-1)/p ≤ 1+((num p:ℝ)/den p-1)/p :=
      add_le_add le_rfl (div_le_div_of_nonneg_right (sub_le_sub_right hb _) hpos.le)
    refine ⟨mul_nonneg hfirst (by positivity),?_⟩
    apply (mul_le_mul hl hw (by positivity) (hfirst.trans hl)).trans_eq
    rw [approx,numerator,denominator,ite_eq_left h19,ite_eq_left h19]
    push_cast [Nat.cast_sub (show 1 ≤ p by omega)]
    field_simp
    ring
  · simpa only [smallFactor,approx,numerator,denominator,ite_eq_right h19] using
      (show 0 ≤ localUpper p ∧ localUpper p ≤ (num p:ℝ)/den p from ⟨h0,hb⟩)

lemma square_bound {N K : ℕ} (h : (∑ p ∈ accepted N, c p ^ 2) ≤ K) :
    (∑ p ∈ primesTo N, (primeCap p)^2) ≤ (K:ℝ) / 1000000^2 := by
  calc
    _ ≤ ∑ p ∈ accepted N, ((c p:ℝ)/1000000)^2 := by
      apply le_trans (Finset.sum_le_sum_of_subset_of_nonneg (subset N)
        (f:=fun p => (primeCap p)^2) (fun _ _ _ => sq_nonneg _))
      apply Finset.sum_le_sum
      intro p hp
      exact pow_le_pow_left₀ (cap_nonneg p) (cap_le (two_le hp)) 2
    _ ≤ _ := by
      simp only [div_pow, ← Finset.sum_div]
      apply div_le_div_of_nonneg_right _ (by norm_num)
      exact_mod_cast h

lemma exp_large : (83:ℝ) ≤ Real.exp 4.45 := by
  refine le_trans ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 4.45) 10)
  norm_num [Finset.sum_range_succ, Nat.factorial]

end PrimeCert
open PrimeCert

theorem primeSquares : PrimeSquares := by
  obtain ⟨h6,h16,h700⟩ := squares_check
  refine ⟨(square_bound h6).trans ?_,(square_bound h16).trans ?_,
    (square_bound h700).trans ?_⟩ <;> norm_num

theorem smallEulerBound : SmallEulerBound := by
  unfold SmallEulerBound
  calc
    _ ≤ ∏ p ∈ primesTo 2000, approx p := Finset.prod_le_prod₀
      (fun _ hp => (factor_bound (subset 2000 hp)).1)
      (fun _ hp => (factor_bound (subset 2000 hp)).2)
    _ ≤ ∏ p ∈ accepted 2000, approx p := Finset.prod_le_prod_of_subset_of_one_le₀
      (subset 2000) (fun _ hp => zero_le_one.trans (approx_ge (subset 2000 hp)))
      (fun _ hp _ => approx_ge hp)
    _ ≤ 83 := by
      unfold approx
      rw [Finset.prod_div_distrib, div_le_iff₀ (Finset.prod_pos (fun _ hp => denominator_pos hp))]
      exact_mod_cast product_check
    _ ≤ _ := exp_large

end LonelyRunner.DoubleGap
