import DoubleGap.Moment
import DoubleGap.LogLower

/-! The logarithmic moment contradiction at large scales. -/

noncomputable section
namespace LonelyRunner.DoubleGap

private theorem log_average {T : Finset ℕ} {w f : ℕ → ℝ} {B : ℝ} (hB : 0 < B)
    (hw : ∀ x ∈ T, 0 ≤ w x) (hf : ∀ x ∈ T, 0 < f x)
    (hs : (∑ x ∈ T, w x * f x) ≤ (∑ x ∈ T, w x)*B) :
    (∑ x ∈ T, w x * Real.log (f x)) ≤ (∑ x ∈ T, w x)*Real.log B := by
  have hh (x : ℕ) (hx : x ∈ T) : w x * Real.log (f x) ≤
      w x * Real.log B + w x * f x / B - w x := by
    have hl := Real.log_le_sub_one_of_pos (div_pos (hf x hx) hB)
    rw [Real.log_div (hf x hx).ne' hB.ne'] at hl
    rw [mul_div_assoc]
    linarith only [mul_le_mul_of_nonneg_left hl (hw x hx)]
  have ha := Finset.sum_le_sum hh
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_div] at ha
  linarith only [ha,(div_le_iff₀ hB).mpr hs]

private theorem log_ratio {s : ℝ} (hs : 0.8 ≤ s) : Real.log (5/(2*s)) ≤ 1.2 := by
  have hs0 : 0 < s := by linarith
  rw [Real.log_le_iff_le_exp (by positivity)]
  refine le_trans ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 1.2) 5)
  norm_num [Finset.sum_range_succ, Nat.factorial]
  rw [div_le_iff₀ (by linarith : 0 < 2*s)]
  linarith

theorem energy_upper {n : ℝ} {X : ℕ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hX : ∀ x ∈ T, x ≤ X) (hXL : (X:ℝ) ≤ 5*M/2) (hE : EulerBound) :
    4.5*(energy (freq n M T) (primesTo X) X / mass n M T) ≤
      Real.log (M/n) + 1.2 + 5.26 + 0.3*energy (freq n M T) (primesTo X) X := by
  let s := mass n M T
  let q := freq n M T
  let P := primesTo X
  let u := muted q
  let C := ∏ p ∈ P, euler u X p
  let B := (M/n) * (5/(2*s)) * C
  have hp : ∀ p ∈ P, p.Prime := fun p h => prime_of_mem h
  have hq : ∀ p ∈ P, ∀ j, 0 ≤ q p j ∧ q p j ≤ primeCap p :=
    fun p h => freq_bounds hn hb (hp p h)
  have hu : ∀ p ∈ P, ∀ j, 0 ≤ u p j ∧ u p j ≤ primeCap p :=
    fun p h => mute_bounds (hq p h)
  have hm := hb.pos
  have hs : 0 < s := lt_of_lt_of_le (by norm_num) hb.good
  have hc : 0 < C := Finset.prod_pos fun p h =>
    zero_lt_one.trans_le (LocalEuler.euler_one (hp p h) (hu p h) X)
  have hB : 0 < B := by unfold B; positivity
  have hpos := moment_pos hp (fun p h j => (hu p h j).1) X
  have hsub : T ⊆ Finset.Icc 1 X := fun x hx => Finset.mem_Icc.mpr ⟨hb.speed x hx, hX x hx⟩
  have hsum : (∑ x ∈ T, wt M x) = s * n := by unfold s mass; field_simp
  have hbound : (∑ x ∈ T, wt M x * moment u X P x) ≤ (∑ x ∈ T, wt M x) * B := by
    have h₁ : (∑ x ∈ T, wt M x * moment u X P x) ≤ ∑ x ∈ T, moment u X P x :=
      Finset.sum_le_sum fun x _ => mul_le_of_le_one_left (hpos x).le (weight_le_one M x)
    apply le_trans h₁
    refine le_trans (Finset.sum_le_sum_of_subset_of_nonneg hsub (fun x _ _ => (hpos x).le)) ?_
    refine le_trans (moment_sum u X P hp hu X) ?_
    rw [hsum, show s * n * B = 5*M/2*C by unfold B; field_simp]
    exact mul_le_mul_of_nonneg_right hXL hc.le
  have hav := log_average hB (fun x _ => weight_nonneg hm x) (fun x _ => hpos x) hbound
  rw [hsum, weighted_moment_log hn hb hp] at hav
  have hup : 4.5*(energy u P X / s) ≤ Real.log B := by
    field_simp
    apply (mul_le_mul_iff_right₀ (by positivity : (0:ℝ) < n)).mp
    unfold u q; linarith only [hav]
  have hdiff : 4.5*(energy q P X / s) ≤ 4.5*(energy u P X / s) +
      (∑ p ∈ P, firstCost p * Real.log p) := by
    field_simp
    exact mute_loss hp hq hb.good X
  have he := hE q P X hp hq
  have hlo : Real.log B = Real.log (M/n) + Real.log (5/(2*s)) + Real.log C := by
    unfold B
    rw [Real.log_mul (by positivity) hc.ne', Real.log_mul (by positivity) (by positivity)]
  rw [hlo] at hup
  change 4.5*(energy q P X / s) ≤ Real.log (M/n) + 1.2 + 5.26 + 0.3*energy q P X
  change Real.log C + _ ≤ _ at he
  have hratio : Real.log (5/(2*s)) ≤ 1.2 := log_ratio hb.good
  linarith only [hup,hdiff,he,hratio]

theorem close_large {n : ℝ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hl : 210 ≤ M/n) (hE : EulerBound) : False := by
  let X := ⌊5*M/2⌋₊
  have hm := hb.pos
  have ht : ∀ x ∈ T, x ≤ X := fun x hx => Nat.le_floor (hb.cap x hx)
  have hX : (X:ℝ) ≤ 5*M/2 := Nat.floor_le (by positivity)
  have hL := log210.trans (Real.log_le_log (by norm_num) hl)
  have lower := energy_lower hn hb ht hL
  have upper := energy_upper hn hb ht hX hE
  have he : 0 ≤ energy (freq n M T) (primesTo X) X :=
    Finset.sum_nonneg fun p hp => Finset.sum_nonneg fun j _ =>
      mul_nonneg (sq_nonneg _) (log_prime_nonneg (prime_of_mem hp))
  have hs : 0 < mass n M T := lt_of_lt_of_le (by norm_num) hb.good
  have hi : energy (freq n M T) (primesTo X) X ≤
      1.02 * (energy (freq n M T) (primesTo X) X / mass n M T) := by
    rw [← mul_div_assoc,le_div_iff₀ hs,mul_comm]
    exact mul_le_mul_of_nonneg_right (mass_cap hn hb) he
  linarith only [hL, lower, upper, hi]

end LonelyRunner.DoubleGap
