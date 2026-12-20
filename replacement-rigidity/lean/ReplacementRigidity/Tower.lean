module

public import ReplacementRigidity.Equality
import Mathlib.Analysis.Complex.ExponentialBounds

/-! The factorial increments preserve divisibility at all earlier holes.
Iterated logarithms lie between the earlier term and its cube. -/

public section
open Finset Real
namespace ReplacementRigidity
variable {i j r d n g : ℕ}

theorem tower_succ (i : ℕ) : tower (i + 1) = tower i + Nat.factorial (2 * tower i) :=
  Function.iterate_succ_apply' step i 4

theorem tower_mono : StrictMono tower :=
  strictMono_nat_of_lt_succ fun i ↦ by rw [tower_succ]; exact Nat.lt_add_of_pos_right (Nat.factorial_pos _)

theorem tower_base (i : ℕ) : 4 ≤ tower i := tower_mono.monotone (Nat.zero_le i)

theorem fac_power (hd : 4 ≤ d) : d ^ d ≤ Nat.factorial (2 * d) := by
  have h := Nat.factorial_mul_pow_sub_le_factorial (show d ≤ 2 * d by omega)
  rw [show 2 * d - d=d by omega] at h
  exact (Nat.le_mul_of_pos_left _ (Nat.factorial_pos _)).trans h

theorem tower_far (hi : i < r) : 4 * tower i < tower r := by
  apply lt_of_lt_of_le _ (tower_mono.monotone (show i + 1 ≤ r from hi))
  rw [tower_succ]
  have hd := tower_base i
  have h : tower i ^ 2 ≤ Nat.factorial (2 * tower i) :=
    (Nat.pow_le_pow_right (by omega) (by omega : 2 ≤ tower i)).trans (fac_power hd)
  nlinarith

theorem tower_multiple (hi : i ≤ r) :
    Nat.factorial (2 * tower i) ∣ tower r - tower i := by
  induction r, hi using Nat.le_induction with
  | base => simp
  | succ r hir ih =>
    rw [tower_succ, show tower r + (2 * tower r).factorial - tower i =
      tower r - tower i + (2 * tower r).factorial by have := tower_mono.monotone hir; omega]
    exact dvd_add ih (Nat.factorial_dvd_factorial
      (Nat.mul_le_mul_left 2 (tower_mono.monotone hir)))

theorem tower_card (r : ℕ) : (towerHoles r).card = r := by
  unfold towerHoles
  refine (card_image_of_injOn ?_).trans (card_range r)
  intro i hi j hj he
  have hi' := tower_mono (mem_range.mp hi)
  have hj' := tower_mono (mem_range.mp hj)
  exact tower_mono.injective (by dsimp at he; omega)

theorem tower_pairs (r : ℕ) :
    Paired (tower r) (towerHoles r) (fun _ ↦ 2) ∧
      ∀ q ∈ towerHoles r, 4 * (tower r - q) < tower r ∧ Gap (tower r) q 2 := by
  constructor
  · intro q hq
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hq
    have := tower_far (mem_range.mp hi)
    dsimp only
    have := tower_base i
    omega
  intro q hq
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hq
  have hl := mem_range.mp hi
  have he : tower r - (tower r - tower i) = tower i := by have := tower_mono hl; omega
  refine ⟨by rw [he]; exact tower_far hl,?_⟩
  intro F hF hc
  rw [he, mem_Ico] at hF
  have hd := tower_base i
  have h := (Nat.dvd_factorial (by omega : 0 < F) hF.2.le).trans (tower_multiple hl.le)
  have := hc.eq_one_of_dvd h
  omega

theorem tower_family (r : ℕ) (hg : 0 < g) :
    let n := tower r
    let D := towerHoles r
    let W := pairs g D (fun _ ↦ 2)
    D.card = r ∧ W.card = r ∧ Disjoint W (template n g) ∧
      Clear n (race n g D W) (1 / ((g : ℝ) * n)) ∧ Exact n (race n g D W) := by
  obtain ⟨hp, hd⟩ := tower_pairs r
  refine ⟨tower_card r,?_,?_,?_, paired_exact (tower_base r) hg hp (fun q hq ↦ (hd q hq).2)⟩
  · unfold pairs
    rw [card_image_of_injective _ (fun _ _ e ↦ Nat.mul_left_cancel (by decide : 0 < 2)
      (Nat.mul_left_cancel hg e)), tower_card]
  · apply disjoint_left.mpr
    intro v hv ht
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hv
    obtain ⟨m, hm, he⟩ := mem_image.mp ht
    have : m = 2 * q := Nat.mul_left_cancel hg he
    have := (hd q hq).1
    have := (mem_Ico.mp hm).2
    omega
  · apply lattice_clear (tower_base r) hg
    intro v hv
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hv
    exact ⟨2 * q, rfl, mult_nodiv (hp q hq).2.1 (by decide : 0 < 2) (by have := (hd q hq).1; omega)⟩

theorem step_log (hd : 4 ≤ d) :
    (d : ℝ) < log (step d) ∧ log ((step d : ℝ) ^ 3) ≤ (d : ℝ) ^ 3 := by
  have h4 : (4 : ℝ) ≤ d := by exact_mod_cast hd
  have hp : 0 < d := by omega
  have hs : 0 < step d := by unfold step; omega
  have he : (1 : ℝ) < log d := by
    rw [← log_exp 1]
    exact log_lt_log (exp_pos _) (by linarith [exp_one_lt_three])
  constructor
  · have ht : (d : ℝ) ^ d ≤ step d := by
      exact_mod_cast (fac_power hd).trans (Nat.le_add_left _ d)
    have hl := log_le_log (by positivity) ht
    rw [log_pow] at hl
    nlinarith
  have hu : (step d : ℝ) ≤ 2 * (2 * (d : ℝ)) ^ (2 * d) := by
    have h := Nat.self_le_factorial (2 * d)
    have h1 := Nat.factorial_le_pow (2 * d)
    unfold step
    exact_mod_cast (show d + (2 * d).factorial ≤ 2 * (2 * d) ^ (2 * d) by omega)
  have hlog := log_le_log (by positivity) hu
  rw [log_mul (by norm_num) (by positivity), log_pow, Nat.cast_mul, Nat.cast_ofNat] at hlog
  have h1 := log_le_sub_one_of_pos (by positivity : 0 < 2 * (d : ℝ) / 8)
  rw [log_div (by positivity) (by norm_num), show (8 : ℝ) = 2 ^ 3 by norm_num, log_pow] at h1
  norm_num at h1
  have h2 : log (2 * d) ≤ (d : ℝ) / 4 + 1.1 := by linarith [log_two_lt_d9]
  rw [log_pow]
  norm_num
  have h3 := mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg (α := ℝ) d)
  have h4' : 4 * (d : ℝ) ^ 2 ≤ (d : ℝ) ^ 3 := by
    linarith [mul_le_mul_of_nonneg_right h4 (sq_nonneg (d : ℝ))]
  nlinarith [log_two_lt_d9]

theorem log_sandwich (i r : ℕ) :
    (tower r : ℝ) ≤ log^[i] (tower (r + i)) ∧ log^[i] (tower (r + i)) ≤ (tower r : ℝ) ^ 3 := by
  induction i generalizing r with
  | zero =>
    simp only [Function.iterate_zero_apply, Nat.add_zero]
    exact ⟨le_rfl, le_self_pow₀ (by exact_mod_cast (show 1 ≤ tower r by have := tower_base r; omega))
      (by decide)⟩
  | succ i ih =>
    rw [Function.iterate_succ_apply',show r + i.succ = r + 1 + i by omega]
    obtain ⟨hl, hu⟩ := ih (r + 1)
    have h := step_log (tower_base r)
    have ht : tower (r + 1) = step (tower r) := tower_succ _
    rw [← ht] at h
    have hp : (0 : ℝ) < tower (r + 1) := by
      exact_mod_cast (show 0 < tower (r + 1) by have := tower_base (r + 1); omega)
    exact ⟨h.1.le.trans (log_le_log hp hl), (log_le_log (hp.trans_le hl) hu).trans h.2⟩

theorem log_height (r : ℕ) :
    (∀ j ≤ r + 1, 1 < log^[j] (tower r)) ∧ log^[r + 3] (tower r) ≤ 1 := by
  have h := log_sandwich r 0
  rw [zero_add, show tower 0 = 4 from rfl] at h
  norm_num at h
  have h1 : 1 < log (log^[r] (tower r)) := by
    rw [← log_exp 1]
    exact log_lt_log (exp_pos _) (by linarith [exp_one_lt_three])
  constructor
  · intro j hj
    rcases Nat.eq_or_lt_of_le hj with rfl|hlt
    · rw [Function.iterate_succ_apply']
      exact h1
    have hl := (log_sandwich j (r - j)).1
    rw [Nat.sub_add_cancel (show j ≤ r by omega)] at hl
    exact lt_of_lt_of_le (by exact_mod_cast (show 1 < tower (r - j) by have := tower_base (r - j); omega)) hl
  · rw [Function.iterate_succ_apply',Function.iterate_succ_apply',Function.iterate_succ_apply']
    have h2 := log_le_log (by linarith : 0 < log^[r] (tower r)) h.2
    rw [show (64 : ℝ) = 2 ^ 6 by norm_num, log_pow] at h2
    norm_num at h2
    have h3 := log_le_log (by linarith : 0 < log (log^[r] (tower r)))
      (by linarith [log_two_lt_d9] : log (log^[r] (tower r)) ≤ 8)
    rw [show (8 : ℝ) = 2 ^ 3 by norm_num, log_pow] at h3
    norm_num at h3
    exact (log_le_iff_le_exp (log_pos h1)).mpr (by linarith [log_two_lt_d9, exp_one_gt_d9])
