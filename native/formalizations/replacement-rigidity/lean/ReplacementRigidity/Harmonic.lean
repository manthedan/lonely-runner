module

public import ReplacementRigidity.Wings
public import ReplacementRigidity.Sieve
import Mathlib.Analysis.Complex.ExponentialBounds

/-! Telescope logarithms around the reciprocal sum. The omitted nonunits
cost at most one each in the sum weighted by n − q. -/

@[expose] public section
open Finset Real
namespace ReplacementRigidity
noncomputable section
variable {n q d : ℕ}

theorem log_step (hd : 0 < d) :
    1 / ((d : ℝ) + 1) ≤ log (d + 1 : ℕ) - log d ∧ log (d + 1 : ℕ) - log d ≤ 1 / (d : ℝ) := by
  have h1 := log_le_sub_one_of_pos (show (0 : ℝ) < (d + 1 : ℝ) / d by positivity)
  have h2 := log_le_sub_one_of_pos (show (0 : ℝ) < d / (d + 1 : ℝ) by positivity)
  rw [log_div (by positivity) (by positivity)] at h1 h2
  push_cast
  constructor
  · linarith [show (d : ℝ) / (d + 1) + 1 / (d + 1) = 1 by field_simp]
  · linarith [show ((d : ℝ) + 1) / d = 1 + 1 / d by field_simp]

theorem reciprocals (hd : 0 < d) (hdn : d ≤ n) :
    log ((n : ℝ) / d) ≤ ∑ i ∈ Ico d n, 1 / (i : ℝ) ∧
    ∑ i ∈ Ico d n, 1 / (i : ℝ) ≤ log ((n : ℝ) / d) + 1 / d := by
  have hn := hd.trans_le hdn
  have h1 := sum_le_sum (s := Ico d n) fun i hi ↦
    (log_step (hd.trans_le (mem_Ico.mp hi).1)).2
  have h2 := sum_le_sum (s := Ico d n) fun i hi ↦
    (log_step (hd.trans_le (mem_Ico.mp hi).1)).1
  have h3 := sum_Ico_sub (fun i ↦ 1 / (i : ℝ)) hdn
  have he := sum_Ico_sub (fun i ↦ log i) hdn
  rw [log_div (by positivity) (by positivity)]
  rw [he] at h1 h2
  rw [sum_sub_distrib] at h3
  simp only [Nat.cast_add, Nat.cast_one] at h3
  exact ⟨h1, by linarith [one_div_pos.mpr (show (0 : ℝ) < n by positivity)]⟩

theorem units_card (hqn : q ≤ n) : (units n q).card = q.totient := by
  unfold units
  simpa only [Nat.sub_add_cancel hqn, Nat.coprime_comm (m := q)] using
    Nat.filter_coprime_Ico_eq_totient q (n - q)

theorem unit_sum_bounds (hqn : q < n) :
    ↑(n - q : ℕ) * log ((n : ℝ) / ↑(n - q : ℕ)) - ((q : ℝ) - q.totient) ≤
      ∑ F ∈ units n q, ↑(n - q : ℕ) / (F : ℝ) ∧
    ∑ F ∈ units n q, ↑(n - q : ℕ) / (F : ℝ) ≤
      ↑(n - q : ℕ) * log ((n : ℝ) / ↑(n - q : ℕ)) + 1 := by
  let d := n - q
  have hd : 0 < d := by unfold d; omega
  have hdn : d ≤ n := Nat.sub_le _ _
  obtain ⟨h1, h2⟩ := reciprocals hd hdn
  have hl := mul_le_mul_of_nonneg_left h1 (Nat.cast_nonneg (α := ℝ) d)
  have hu := mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg (α := ℝ) d)
  rw [mul_add, mul_one_div_cancel (by positivity : (d : ℝ) ≠ 0)] at hu
  simp only [mul_sum, mul_one_div] at hl hu
  have hs : units n q ⊆ Ico d n := filter_subset _ _
  have hm : ∑ i ∈ Ico d n \ units n q, (d : ℝ) / i ≤ (q : ℝ) - q.totient := by
    apply le_trans (sum_le_sum (g := fun _ ↦ (1 : ℝ)) fun i hi ↦ ?_) ?_
    · have hc := card_le_card hs
      rw [sum_const, nsmul_eq_mul, card_sdiff_of_subset hs, Nat.cast_sub hc, units_card hqn.le,
        Nat.card_Ico, show n - d = q by unfold d; omega, mul_one]
    · have hdi := (mem_Ico.mp (mem_sdiff.mp hi).1).1
      exact div_le_one_of_le₀ (by exact_mod_cast hdi) (by positivity)
  have ha := sum_sdiff (f := fun i : ℕ ↦ (d : ℝ) / i) hs
  refine ⟨?_, (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ ↦ by positivity)).trans hu⟩
  change (d : ℝ) * _ - _ ≤ ∑ F ∈ units n q, (d : ℝ) / F
  linarith

theorem normalized (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) (hs : n ≤ 2 * q) :
    (n : ℝ) * uncovered n {q} = 2 / (q : ℝ) * ∑ F ∈ units n q, ↑(n - q : ℕ) / (F : ℝ) := by
  have hn0 : 0 < n := by omega
  rw [one_formula hn hq hqn, cutoff, ite_eq_right (by omega)]
  simp only [sub_zero]
  field_simp

theorem singleton_small (hn : 4 ≤ n) (hq : 0 < q) (hs : 2 * q < n) :
    (n : ℝ) * uncovered n {q} ≤ 1 := by
  have hqn : q < n := by omega
  have hn0 : 0 < n := by omega
  rw [one_formula hn hq hqn, cutoff, ite_eq_left hs]
  have hu : ∑ F ∈ units n q, (↑(n - q : ℕ) / (F : ℝ) - 1 / 2) ≤ q / 2 := by
    apply le_trans (sum_le_sum (g := fun _ ↦ (1 / 2 : ℝ)) (fun F hf ↦
      show top n q F - 1 / 2 ≤ 1 / 2 by linarith [(top_bounds hqn hf).2]))
    rw [sum_const, nsmul_eq_mul, units_card hqn.le]
    linarith [show (q.totient : ℝ) ≤ q by exact_mod_cast Nat.totient_le q]
  generalize (∑ F ∈ units n q, (↑(n - q : ℕ) / (F : ℝ) - 1 / 2)) = s at hu ⊢
  field_simp
  linarith

theorem half_log (hd : 0 < d) (hdq : d ≤ q) :
    (d : ℝ) * log (((d : ℝ) + q) / d) ≤ q * log 2 := by
  have h := log_le_sub_one_of_pos (show 0 < ((d : ℝ) + q) / d / 2 by positivity)
  rw [log_div (by positivity) (by norm_num)] at h
  have h' := mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) d)
  have he : (d : ℝ) * (((d : ℝ) + q) / d / 2) = (d + q : ℝ) / 2 := by field_simp
  have hl : (d : ℝ) ≤ q := by exact_mod_cast hdq
  nlinarith [log_two_gt_d9]

theorem singleton_upper (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) :
    (n : ℝ) * uncovered n {q} ≤ 2 * log 2 + 4 / n := by
  rcases lt_or_ge (2 * q) n with hs|hs
  · linarith [singleton_small hn hq hs, log_two_gt_d9, show (0 : ℝ) ≤ 4 / n by positivity]
  rw [normalized hn hq hqn hs]
  have hh := half_log (Nat.sub_pos_of_lt hqn) (by omega : n - q ≤ q)
  rw [← Nat.cast_add, Nat.sub_add_cancel hqn.le] at hh
  have h1 : 2 / (q : ℝ) ≤ 4 / n := by
    have hn' : 0 < n := by omega
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith [show (n : ℝ) ≤ 2 * q by exact_mod_cast hs]
  apply le_trans _ (add_le_add_right h1 _)
  have h2 := (unit_sum_bounds hqn).2
  field_simp
  linarith
