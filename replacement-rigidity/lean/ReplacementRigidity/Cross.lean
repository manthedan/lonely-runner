module

public import ReplacementRigidity.Equality

/-! A unit in the missing interval opens a full range of phases. At every
phase a different inserted speed must pass both blocking tests. -/

public section

open Finset
namespace ReplacementRigidity
variable {n q j g a b F e : ℕ} {D : Finset ℕ} {k : ℕ → ℕ} {x : ℝ}

theorem block_order (hq : q < n) (hj : j < n) (ha : a * (n - q) < n)
    (he : a * q = b * j) : a ≤ b := by
  by_contra! h
  have ht : a * q + a * (n - q) = a * n := by rw [← Nat.mul_add, Nat.add_sub_of_le hq.le]
  linarith [Nat.mul_le_mul_right n (show b + 1 ≤ a by omega), Nat.mul_le_mul_left b hj.le]

theorem cross_positive (hq : q ∈ D) (hj : j ∈ D) (hp : Paired n D k)
    (hl : 1 / (k q : ℝ) < x) (hc : k j * j ≡ e * F [MOD q])
    (hh : |↑(k j * j : ℕ) * x - n * (e : ℝ)| ≤ q) : 0 < e := by
  by_contra! he
  rw [show e = 0 by omega, zero_mul] at hc
  obtain ⟨l, heq⟩ := Nat.modEq_zero_iff_dvd.mp hc
  rw [mul_comm q l] at heq
  obtain ⟨hqp, hqn, hk, hd⟩ := hp q hq
  obtain ⟨_, hjn, hk',hd'⟩ := hp j hj
  have hk0 : (0 : ℝ) < k q := by exact_mod_cast (show 0 < k q by omega)
  have hq0 : (0 : ℝ) < q := by positivity
  rw [show e = 0 by omega, Nat.cast_zero, mul_zero, sub_zero, heq, Nat.cast_mul] at hh
  rw [div_lt_iff₀ hk0] at hl
  have hx : 0 < x := by by_contra! h; nlinarith
  have hlt : l < k q := by
    by_contra! h
    have hr : (k q : ℝ) ≤ l := by exact_mod_cast h
    linarith [(abs_le.mp hh).2, mul_lt_mul_of_pos_right hl hq0,
      mul_le_mul_of_nonneg_right hr (mul_pos hq0 hx).le]
  have hd1 := (Nat.mul_le_mul_right (n - q) hlt.le).trans_lt (paired_big hqn hk hd).2.1
  have h1 := block_order hqn hjn hd1 heq.symm
  have h2 := block_order hjn hqn (paired_big hjn hk' hd').2.1 heq
  have eq : l = k j := by omega
  rw [eq] at heq
  have : j = q := Nat.mul_left_cancel (by omega : 0 < k j) heq
  subst j
  omega

theorem cross_bounds (hq : q ∈ D) (hj : j ∈ D) (hp : Paired n D k)
    (hf : F ∈ units n q) (hl : 1 / (k q : ℝ) < x) (hu : x < top n q F)
    (hc : k j * j ≡ e * F [MOD q]) (hh : |↑(k j * j : ℕ) * x - n * (e : ℝ)| ≤ q) :
    j ≠ q ∧ 1 ≤ e ∧ e ≤ k j ∧ k j * (n - q) ≡ e * F + k j * (n - j) [MOD q] ∧
    (k j * (n - q) = e * F + k j * (n - j) → n - j < n - q ∧ e < k j) := by
  obtain ⟨hqp, hqn, hk, hd⟩ := hp q hq
  obtain ⟨_, hjn, hk',_⟩ := hp j hj
  have he := cross_positive hq hj hp hl hc hh
  have h1 : x < 1 := hu.trans_le (top_bounds hqn hf).2
  have he' : e ≤ k j := by
    by_contra! h
    have h2 : (k j : ℝ) + 1 ≤ e := by exact_mod_cast h
    have h3 : (q : ℝ) < n := by exact_mod_cast hqn
    have h4 : (↑(k j * j : ℕ) : ℝ) ≤ k j * (n : ℝ) := by
      exact_mod_cast Nat.mul_le_mul_left (k j) hjn.le
    linarith [(abs_le.mp hh).1, mul_le_of_le_one_right (Nat.cast_nonneg (α := ℝ) (k j * j)) h1.le,
      mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg (α := ℝ) n)]
  refine ⟨?_, he, he',?_,?_⟩
  · rintro rfl
    have hdv := (hc.dvd_iff (dvd_refl j)).mp (dvd_mul_left _ _)
    have hle := Nat.le_of_dvd he ((mem_filter.mp hf).2.symm.dvd_of_dvd_mul_right hdv)
    have := paired_big hqn hk hd
    omega
  · apply Nat.ModEq.trans _ (hc.add_right (k j * (n - j)))
    rw [← Nat.mul_add, Nat.add_sub_of_le hjn.le]
    exact (Nat.modEq_sub_modulus_iff hqn.le).mpr (Nat.ModEq.refl _)|>.symm.mul_left _
  · intro h
    obtain ⟨hfp, hfd, _⟩ := unit_bounds hqn hf
    constructor
    · by_contra! hle
      linarith [Nat.mul_le_mul_left (k j) hle, Nat.mul_pos he hfp]
    · by_contra! hle
      linarith [Nat.mul_le_mul hle hfd, Nat.mul_pos (show 0 < k j by omega)
        (Nat.sub_pos_of_lt hjn)]

theorem cross_test (hg : 0 < g) (hp : Paired n D k)
    (hb : ¬ Strict n (race n g D (pairs g D k))) (hq : q ∈ D)
    (hf : F ∈ Ico (n - q) (k q * (n - q))) (hc : F.Coprime q)
    (hl : 1 / (k q : ℝ) < x) (hu : x < ↑(n - q : ℕ) / (F : ℝ)) :
    ∃ j ∈ D, ∃ e : ℕ, j ≠ q ∧ 1 ≤ e ∧ e ≤ k j ∧
      k j * (n - q) ≡ e * F + k j * (n - j) [MOD q] ∧
      (k j * (n - q) = e * F + k j * (n - j) → n - j < n - q ∧ e < k j) ∧
      |↑(k j * j : ℕ) * x - n * (e : ℝ)| ≤ q := by
  obtain ⟨hqp, hqn, hk, hd⟩ := hp q hq
  obtain ⟨hs, ht, _⟩ := paired_big hqn hk hd
  have hf' : F ∈ units n q := mem_filter.mpr ⟨mem_Ico.mpr
    ⟨(mem_Ico.mp hf).1, (mem_Ico.mp hf).2.trans ht⟩, hc⟩
  obtain ⟨p, hi⟩ := inverse_exists hc
  let t := ((p : ℝ) - x / n) / q
  have he : Phase n q p x t := sample_phase (by omega) hqp _ _
  have hx : 0 < x := lt_of_le_of_lt (by positivity) hl
  unfold Strict at hb
  push Not at hb
  obtain ⟨v, hv, hv'⟩ := hb (t / g)
  rcases mem_union.mp hv with h|h
  · obtain ⟨m, hm, rfl⟩ := mem_image.mp h
    rw [dist_div hg] at hv'
    have hm' := mem_grid.mp hm
    have hcut : cutoff n q < x := by rw [cutoff, ite_eq_right (by omega)]; exact hx
    exact ((retained_clear hqp hqn hf' hi he hcut hu
      (mem_one.mpr ⟨hm'.1, fun e ↦ hm'.2 (e.symm ▸ hq)⟩)).not_ge hv').elim
  obtain ⟨j, hj, rfl⟩ := mem_image.mp h
  rw [dist_div hg] at hv'
  obtain ⟨e, hm, hb'⟩ := (phase_hit hqp hqn hx.le he hi).mp hv'
  obtain ⟨hn, hl',hu',hm',he'⟩ := cross_bounds hq hj hp hf' hl hu hm hb'
  exact ⟨j, hj, e, hn, hl',hu',hm',he',hb'⟩
