module

public import MediantHybrid.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.IntervalCases

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

theorem distance_formula (x : ℝ) :
    distToInt x = Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) := by
  apply le_antisymm
  · rw [Metric.le_infDist (Set.range_nonempty _)]
    rintro _ ⟨z, rfl⟩
    rw [Real.dist_eq]
    exact round_le x z
  · simpa only [Real.dist_eq, distToInt] using
      (Metric.infDist_le_dist_of_mem (x := x)
        (Set.mem_range_self (f := ((↑) : ℤ → ℝ)) (round x)))


lemma measurable_free (N : ℕ) (V : Finset ℕ) : MeasurableSet (free N V) := by
  have hc : Continuous distToInt := by
    simp_rw [funext distance_formula]
    exact Metric.continuous_infDist_pt _
  rw [show free N V = ⋂ v ∈ V, {t : ℝ | 1 / (N : ℝ) ≤ distToInt (v * t)} by ext; simp [free]]
  exact (isClosed_iInter fun v => isClosed_iInter fun _ =>
    isClosed_le continuous_const (hc.comp (continuous_const.mul continuous_id))).measurableSet

lemma clear_iff (N : ℕ) (V : Finset ℕ) (t : ℝ) :
    t ∈ free N V ↔ ∀ v ∈ V, ∀ k : ℤ, 1 / (N : ℝ) ≤ |v * t - k| :=
  ⟨fun h v hv k => (h v hv).trans (round_le _ k), fun h v hv => h v hv _⟩

variable {N a q b r v : ℕ} {t : ℝ}

lemma coordinates (hq : 0 < q) (hr : 0 < r) (hqn : q < N) (hrn : r < N)
    (hd : b * q = a * r + 1) (hv : 0 < v) (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r))
    (k : ℤ) (hk : |v * t - k| < 1 / (N : ℝ)) :
    ∃ x y : ℕ, v = x * q + y * r ∧ k = (x : ℤ) * a + y * b := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hq.trans hqn
  obtain ⟨hl, hu⟩ := ht
  rw [div_lt_iff₀ (by positivity)] at hl
  rw [lt_div_iff₀ (by positivity)] at hu
  obtain ⟨h₁, h₂⟩ := abs_lt.mp hk
  have hq' : (q : ℝ) * (1 / N) < 1 := by rw [← mul_div_assoc, div_lt_iff₀ hn]; simpa using hqn
  have hr' : (r : ℝ) * (1 / N) < 1 := by rw [← mul_div_assoc, div_lt_iff₀ hn]; simpa using hrn
  have hx : k * r < (v : ℤ) * b + 1 := by
    have : (k : ℝ) * r < (v : ℝ) * b + 1 := by
      nlinarith [mul_lt_mul_of_pos_left hu (show (0 : ℝ) < v by positivity),
        mul_lt_mul_of_pos_left h₁ (show (0 : ℝ) < r by positivity)]
    exact_mod_cast this
  have hy : (v : ℤ) * a < k * q + 1 := by
    have : (v : ℝ) * a < (k : ℝ) * q + 1 := by
      nlinarith [mul_lt_mul_of_pos_left hl (show (0 : ℝ) < v by positivity),
        mul_lt_mul_of_pos_left h₂ (show (0 : ℝ) < q by positivity)]
    exact_mod_cast this
  have hd' : (b : ℤ) * q = a * r + 1 := by exact_mod_cast hd
  refine ⟨((v : ℤ) * b - k * r).toNat, (k * q - v * a).toNat, ?_, ?_⟩
  · apply Int.ofNat_inj.mp
    push_cast
    rw [Int.toNat_of_nonneg (by omega), Int.toNat_of_nonneg (by omega)]
    linear_combination -(v : ℤ) * hd'
  · rw [Int.toNat_of_nonneg (by omega), Int.toNat_of_nonneg (by omega)]
    linear_combination -k * hd'

lemma only_double {V : Finset ℕ} (h : top N V q r) (hv : v ∈ V)
    (hd : b * q = a * r + 1) (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r))
    (k : ℤ) (hk : |v * t - k| < 1 / (N : ℝ)) :
    (v = 2 * q ∧ k = 2 * (a : ℤ)) ∨ (v = 2 * r ∧ k = 2 * (b : ℤ)) := by
  obtain ⟨hq, hr, hqn, hrn, _, _, nq, nr, ns, hV⟩ := h
  obtain ⟨hp, h1, h2⟩ := hV v hv
  obtain ⟨x, y, e, f⟩ := coordinates hq hr hqn hrn hd hp ht k hk
  have ht' : x + y < 3 := by
    by_contra! he
    rcases le_total q r with h|h
    · nlinarith [Nat.mul_le_mul_right q he, Nat.mul_le_mul_left y h]
    · nlinarith [Nat.mul_le_mul_right r he, Nat.mul_le_mul_left x h]
  have nv : v ≠ q := by rintro rfl; contradiction
  have nw : v ≠ r := by rintro rfl; contradiction
  have nu : v ≠ q + r := by rintro rfl; contradiction
  have : (x = 2 ∧ y = 0) ∨ (x = 0 ∧ y = 2) := by
    have hx : x < 3 := by omega
    have hy : y < 3 := by omega
    interval_cases x <;> interval_cases y <;> simp at e ⊢ <;> omega
  rcases this with ⟨rfl, rfl⟩|⟨rfl, rfl⟩ <;> simp_all

lemma primitive_coordinates (hq : 0 < q) (hr : 0 < r) (hqn : q < N) (hrn : r < N)
    (hd : b * q = a * r + 1) (hv : 0 < v) (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r))
    (k : ℤ) (hk : |v * t - k| < 1 / (N : ℝ)) :
    ∃ d x y : ℕ, 0 < d ∧ x.Coprime y ∧ v = d * (x * q + y * r) ∧ k = ↑(d * (x * a + y * b)) := by
  obtain ⟨x, y, hv', hk'⟩ := coordinates hq hr hqn hrn hd hv ht k hk
  have hp : 0 < x.gcd y := by
    by_cases e : x = 0
    · subst x
      simp at hv'
      rw [Nat.gcd_zero_left]
      exact Nat.pos_of_ne_zero (by intro h; simp [h] at hv'; omega)
    exact Nat.gcd_pos_of_pos_left _ (Nat.pos_of_ne_zero e)
  refine ⟨x.gcd y, _, _, hp, Nat.coprime_div_gcd_div_gcd hp,?_,?_⟩
  · rwa [mul_add, ← mul_assoc, ← mul_assoc (x.gcd y) (y / _),
      Nat.mul_div_cancel' (Nat.gcd_dvd_left x y), Nat.mul_div_cancel' (Nat.gcd_dvd_right x y)]
  · rw [mul_add, ← mul_assoc, ← mul_assoc (x.gcd y) (y / _),
      Nat.mul_div_cancel' (Nat.gcd_dvd_left x y), Nat.mul_div_cancel' (Nat.gcd_dvd_right x y)]
    push_cast
    exact hk'
