import DoubleGap.Scale

/-! A telescoping estimate for the Euler tail, using the prime residue classes modulo six. -/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace LocalEuler

private theorem log_power {x : ℝ} (hx : 1 ≤ x) :
    Real.log x ≤ 3.09 * x ^ (0.12 : ℝ) := by
  have he : 2.7 ≤ Real.exp 1 := by
    refine le_trans ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 1) 6)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have h := Real.add_one_le_exp (Real.log x * 0.12 - 1)
  rw [sub_add_cancel, Real.exp_sub, ← Real.rpow_def_of_pos (zero_lt_one.trans_le hx)] at h
  have hp := (le_div_iff₀ (Real.exp_pos _)).mp h
  nlinarith only [hp, mul_le_mul_of_nonneg_left he (Real.log_nonneg hx), Real.log_nonneg hx]

private theorem tail_power {x : ℝ} (hx : 2000 ≤ x) :
    Real.log x / (x ^ (1.62 : ℝ) - 1) ≤ 3.10 * x ^ (-1.5 : ℝ) := by
  have hx1 : 1 ≤ x := by linarith
  have hx0 := zero_lt_one.trans_le hx1
  have h : 2000 ≤ x ^ (1.62 : ℝ) := by
    refine hx.trans ?_
    simpa using Real.rpow_le_rpow_of_exponent_le hx1 (by norm_num : (1:ℝ) ≤ 1.62)
  apply (div_le_iff₀ (by linarith : 0 < x ^ (1.62 : ℝ) - 1)).mpr
  have hmul : x ^ (0.12 : ℝ) = x ^ (-1.5 : ℝ) * x ^ (1.62 : ℝ) := by
    rw [← Real.rpow_add hx0]
    norm_num
  refine (log_power hx1).trans ?_
  rw [hmul]
  have h0 := (Real.rpow_pos_of_pos hx0 (-1.5)).le
  nlinarith only [h0, mul_le_mul_of_nonneg_left h h0]

private theorem power_drop {x : ℝ} (hx : 6 < x) :
    3 * x ^ (-1.5 : ℝ) ≤ (x - 6) ^ (-0.5 : ℝ) - x ^ (-0.5 : ℝ) := by
  have hx0 : 0 < x := by linarith
  have hy := sub_pos.mpr hx
  have h := Real.log_le_sub_one_of_pos (div_pos hy hx0)
  rw [Real.log_div hy.ne' hx0.ne', sub_div, div_self hx0.ne'] at h
  let z := (Real.log (x - 6) - Real.log x) * (-0.5)
  have hz : 3 / x + 1 ≤ Real.exp z := by
    refine le_trans ?_ (Real.add_one_le_exp z)
    unfold z
    simp only [div_eq_mul_inv] at h ⊢
    linarith
  have hpow : x ^ (-0.5 : ℝ) * Real.exp z = (x - 6) ^ (-0.5 : ℝ) := by
    rw [Real.rpow_def_of_pos hx0, Real.rpow_def_of_pos hy, ← Real.exp_add]
    unfold z
    ring_nf
  have hmul := mul_le_mul_of_nonneg_left hz (Real.rpow_pos_of_pos hx0 (-0.5)).le
  rw [hpow] at hmul
  rw [show (-1.5 : ℝ) = -0.5 - 1 by norm_num, Real.rpow_sub_one hx0.ne']
  simp only [div_eq_mul_inv] at hmul ⊢
  linarith only [hmul]


private theorem tail_residue {P : Finset ℕ} {r : ℕ} (hP : ∀ k ∈ P, 2000 < k)
    (hr : ∀ k ∈ P, k % 6 = r) {B : ℝ} (hb : 0 < B) (hle : ∀ k ∈ P, B ≤ (k:ℝ) - 6) :
    (∑ k ∈ P, Real.log k / ((k:ℝ)^(1.62:ℝ) - 1)) ≤ 1.04 * B ^ (-0.5 : ℝ) := by
  induction P using Finset.induction_on_min generalizing B with
  | empty =>
    rw [Finset.sum_empty]
    positivity
  | insert p P hmin ih =>
    have hp : (2000:ℝ) < p := by exact_mod_cast hP p (Finset.mem_insert_self _ _)
    have hp0 : (0:ℝ) < p := by linarith
    have hp6 : ∀ k ∈ P, (p:ℝ) ≤ k - 6 := by
      intro k hk
      have h := hmin k hk
      have h1 := hr k (Finset.mem_insert_of_mem hk)
      have h2 := hr p (Finset.mem_insert_self _ _)
      apply le_sub_iff_add_le.mpr
      exact_mod_cast (by omega : p + 6 ≤ k)
    have hsum := ih (fun k hk => hP k (Finset.mem_insert_of_mem hk))
      (fun k hk => hr k (Finset.mem_insert_of_mem hk)) hp0 hp6
    have hbn := Real.rpow_le_rpow_of_nonpos hb (hle p (Finset.mem_insert_self _ _))
      (by norm_num : (-0.5:ℝ) ≤ 0)
    rw [Finset.sum_insert (fun hm => (lt_irrefl p) (hmin p hm))]
    linarith only [hsum, hbn, tail_power hp.le, power_drop (by linarith : (6:ℝ) < p),
      Real.rpow_pos_of_pos hp0 (-1.5)]

private theorem tail_part {P : Finset ℕ} {r : ℕ} (hP : ∀ k ∈ P, 2000 < k)
    (hr : ∀ k ∈ P, k % 6 = r) :
    (∑ k ∈ P, Real.log k / ((k:ℝ)^(1.62:ℝ) - 1)) ≤ 0.024 := by
  have hle (k) (hk : k ∈ P) : (1994:ℝ) ≤ (k:ℝ) - 6 := by
    have h : (2000:ℝ) < k := by exact_mod_cast hP k hk
    linarith
  refine (tail_residue hP hr (by norm_num) hle).trans ?_
  have h : 44 ≤ (1994:ℝ) ^ (0.5:ℝ) := by
    apply (pow_le_pow_iff_left₀ (by norm_num) (by positivity) (by decide : 2 ≠ 0)).mp
    rw [← Real.rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 1994)]
    norm_num
  rw [Real.rpow_neg (by norm_num : (0:ℝ) ≤ 1994), ← div_eq_mul_inv]
  exact (div_le_iff₀ (by positivity : (0:ℝ) < 1994 ^ (0.5:ℝ))).mpr (by linarith)

end LocalEuler

open LocalEuler in
theorem tailBound : TailBound := by
  intro P hp hl
  rw [← Finset.sum_filter_add_sum_filter_not P (fun k => k % 6 = 1)]
  have h1 := tail_part (P := P.filter fun k => k % 6 = 1) (r := 1)
    (fun k hk => hl k (Finset.mem_filter.mp hk).1) (fun _ hk => (Finset.mem_filter.mp hk).2)
  have h5 : ∀ k ∈ P.filter (fun k => ¬ k % 6 = 1), k % 6 = 5 := by
    intro k hk
    obtain ⟨hk, hne⟩ := Finset.mem_filter.mp hk
    have h := hl k hk
    have h2 := (hp k hk).dvd_iff_eq (by decide : 2 ≠ 1)
    have h3 := (hp k hk).dvd_iff_eq (by decide : 3 ≠ 1)
    omega
  have h5' := tail_part (fun k hk => hl k (Finset.mem_filter.mp hk).1) h5
  linarith only [h1, h5']

end LonelyRunner.DoubleGap
