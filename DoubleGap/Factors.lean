import DoubleGap.Middle

/-! Prime power frequencies and the weighted logarithmic GCD energy. -/

noncomputable section
namespace LonelyRunner.DoubleGap

def freq (n : ℝ) (M : ℝ) (T : Finset ℕ) (p j : ℕ) : ℝ :=
  (∑ x ∈ T, wt M x * dividesInd (p^(j+1)) x) / n

theorem freq_bounds {n : ℝ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    {p : ℕ} (hp : p.Prime) (j : ℕ) :
    0 ≤ freq n M T p j ∧ freq n M T p j ≤ primeCap p := by
  unfold freq
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  constructor
  · exact div_nonneg (Finset.sum_nonneg fun x _ =>
      mul_nonneg (weight_nonneg hb.pos x) (divides_nonneg _ _)) hn'.le
  · rw [div_le_iff₀ hn']
    refine le_trans ?_ (hb.freq p hp)
    rw [← div_sum]
    apply Finset.sum_le_sum
    intro x _
    by_cases h : p^(j+1) ∣ x
    · have h' := (dvd_pow_self p (show j+1 ≠ 0 by omega)).trans h
      simpa [dividesInd,h,h'] using weight_le_one M x
    · rw [show dividesInd (p^(j+1)) x = 0 by simp [dividesInd,h], mul_zero]
      exact divides_nonneg _ _

theorem log_factor {g : ℕ} (hg : 0 < g) :
    Real.log g = ∑ p ∈ g.primeFactors, ∑ _j ∈ Finset.range (g.factorization p), Real.log p := by
  have h : (g:ℝ) = ∏ p ∈ g.primeFactors, (p:ℝ)^g.factorization p := by
    exact_mod_cast Nat.prod_primeFactors_pow_factorization hg.ne'
  have hp (p) (hm : p ∈ g.primeFactors) : (p:ℝ)^g.factorization p ≠ 0 := by
    have hpos := (Nat.mem_primeFactors.mp hm).1.pos
    positivity
  rw [h, Real.log_prod hp]
  simp only [Real.log_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul]

theorem prime_of_mem {p X : ℕ} (h : p ∈ primesTo X) : p.Prime := (Finset.mem_filter.mp h).2

theorem log_prime_nonneg {p : ℕ} (hp : p.Prime) : 0 ≤ Real.log p :=
  Real.log_nonneg (by exact_mod_cast hp.one_lt.le)

private def commonLog (x y p j : ℕ) : ℝ :=
  dividesInd (p^(j+1)) x * dividesInd (p^(j+1)) y * Real.log p

private theorem commonLog_nn (x y p j : ℕ) (hp : p.Prime) : 0 ≤ commonLog x y p j :=
  mul_nonneg (mul_nonneg (divides_nonneg _ _) (divides_nonneg _ _)) (log_prime_nonneg hp)

private theorem commonLog_bound {X x y : ℕ} (hx : 0 < x) (ht : x ≤ X) :
    Real.log (x.gcd y) ≤ ∑ p ∈ primesTo X, ∑ j ∈ Finset.range X, commonLog x y p j := by
  let g := x.gcd y
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hx
  have hX : g ≤ X := (Nat.gcd_le_left _ hx).trans ht
  have hs : g.primeFactors ⊆ primesTo X := by
    intro p hp
    obtain ⟨hpr,hpg,_⟩ := Nat.mem_primeFactors.mp hp
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr
      (Nat.lt_succ_of_le ((Nat.le_of_dvd hg hpg).trans hX)),hpr⟩
  rw [log_factor hg]
  apply le_trans _ (Finset.sum_le_sum_of_subset_of_nonneg hs fun p hp _ =>
    Finset.sum_nonneg fun j _ => commonLog_nn _ _ _ _ (prime_of_mem hp))
  apply Finset.sum_le_sum
  intro p hp
  have hpr := (Nat.mem_primeFactors.mp hp).1
  have hsub := Finset.range_mono ((Nat.factorization_lt p hg.ne').le.trans hX)
  apply le_trans _ (Finset.sum_le_sum_of_subset_of_nonneg hsub fun j _ _ => commonLog_nn _ _ _ _ hpr)
  apply Finset.sum_le_sum
  intro j hj
  have hd := (hpr.pow_dvd_iff_le_factorization hg.ne').mpr
    (show j+1 ≤ g.factorization p from Finset.mem_range.mp hj)
  simp [commonLog,dividesInd,hd.trans (Nat.gcd_dvd_left _ _),hd.trans (Nat.gcd_dvd_right _ _)]

private theorem factor_sum {n : ℝ} (hn : 0 < n) (T : Finset ℕ) (M : ℝ) (p j : ℕ) :
    (∑ x ∈ T, ∑ y ∈ T, wt M x * wt M y * commonLog x y p j) =
      (n:ℝ)^2 * ((freq n M T p j)^2 * Real.log p) := by
  have hh : (n:ℝ)^2 * ((freq n M T p j)^2 * Real.log p) =
      ((∑ x ∈ T, wt M x * dividesInd (p^(j+1)) x)^2 * Real.log p) := by
    unfold freq; field_simp
  rw [hh, sq, Finset.sum_mul_sum]
  simp_rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x _
  apply Finset.sum_congr rfl
  intro y _
  unfold commonLog; ring

private theorem swap_four {P J T : Finset ℕ} (f : ℕ → ℕ → ℕ → ℕ → ℝ) :
    (∑ x ∈ T, ∑ y ∈ T, ∑ p ∈ P, ∑ j ∈ J, f x y p j) =
      ∑ p ∈ P, ∑ j ∈ J, ∑ x ∈ T, ∑ y ∈ T, f x y p j := by
  simp_rw [← Finset.sum_product' P J, ← Finset.sum_product' T T]
  rw [Finset.sum_comm]

theorem log_gcd_upper {n : ℝ} {X : ℕ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hX : ∀ x ∈ T, x ≤ X) :
    (∑ x ∈ T, ∑ y ∈ T, wt M x * wt M y * Real.log (x.gcd y)) ≤
      (n:ℝ)^2 * energy (freq n M T) (primesTo X) X := by
  have hh := Finset.sum_le_sum (s := T) fun x hx => Finset.sum_le_sum (s := T) fun y _ =>
    mul_le_mul_of_nonneg_left (commonLog_bound (y := y) (hb.speed x hx) (hX x hx))
      (mul_nonneg (weight_nonneg hb.pos x) (weight_nonneg hb.pos y))
  simp_rw [Finset.mul_sum] at hh
  refine hh.trans (le_of_eq ?_)
  rw [swap_four (fun x y p j => wt M x * wt M y * commonLog x y p j)]
  simp_rw [factor_sum hn, ← Finset.mul_sum]
  rfl

end LonelyRunner.DoubleGap
