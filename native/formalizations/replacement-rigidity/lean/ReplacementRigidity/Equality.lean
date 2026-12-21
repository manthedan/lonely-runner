module

public import ReplacementRigidity.Pigeon
public import Mathlib.Data.Nat.Log

/-! A power of two in each gap forces every hole to be even. The inverse
representative is then retained and bounds the possible phase. -/

public section

open Finset
namespace ReplacementRigidity
variable {n q g m F p k : ℕ} {x t : ℝ} {D W : Finset ℕ}

theorem Gap.even (h : Gap n q k) (hqn : q < n) (hk : 2 ≤ k) : 2 ∣ q := by
  by_contra ho
  have hc := Nat.prime_two.coprime_iff_not_dvd.mpr ho
  have h1 : 1 < n - q := by
    by_contra! hle
    exact h 1 (mem_Ico.mpr ⟨hle, by nlinarith [Nat.sub_pos_of_lt hqn]⟩) (Nat.coprime_one_left _)
  let a := Nat.clog 2 (n - q)
  have ha : 0 < a := (Nat.lt_clog_iff_pow_lt (by decide : 1 < 2)).mpr (by simpa)
  have hb : 2 ^ a < k * (n - q) := by
    have hl : 2 ^ (a - 1) < n - q := Nat.pow_pred_clog_lt_self 2 h1
    rw [show a = (a - 1) + 1 by omega, pow_succ]
    nlinarith
  exact h _ (mem_Ico.mpr ⟨Nat.le_pow_clog (by decide : 1 < 2) (n - q), hb⟩) (hc.pow_left a)

theorem Gap.lower (h : Gap n q k) (hf : F ∈ units n q) : k * (n - q) ≤ F := by
  by_contra! hlt
  exact h _ (mem_Ico.mpr ⟨(mem_Ico.mp (mem_filter.mp hf).1).1, hlt⟩) (mem_filter.mp hf).2

theorem paired_big (hqn : q < n) (hk : 2 ≤ k) (hd : 2 * k * (n - q) ≤ n) :
    3 * n ≤ 4 * q ∧ k * (n - q) < n ∧ k ≤ n / 2 := by
  have h1 := Nat.mul_le_mul_right (n - q) hk
  have h2 := Nat.mul_le_mul_left k (show 1 ≤ n - q by omega)
  rw [mul_assoc] at hd
  omega

theorem member_clear (hn : 4 ≤ n) (hg : 0 < g) (hp : 0 < m) (hm : m < n) :
    1 / (n : ℝ) ≤ distance (↑(g * m : ℕ) * (1 / ((g : ℝ) * n))) :=
  explicit_clearance (by omega) hg (Nat.not_dvd_of_pos_of_lt hp hm)

theorem mult_nodiv (hqn : q < n) (hk : 0 < k) (hd : k * (n - q) < n) :
    ¬ n ∣ k * q := by
  intro h
  have h1 : n ∣ k * (n - q) := by rw [Nat.mul_sub]; exact Nat.dvd_sub (dvd_mul_left _ _) h
  exact Nat.not_dvd_of_pos_of_lt (Nat.mul_pos hk (by omega)) hd h1

theorem lattice_clear (hn : 4 ≤ n) (hg : 0 < g)
    (hw : ∀ w ∈ W, ∃ m, w = g * m ∧ ¬ n ∣ m) :
    Clear n (race n g D W) (1 / ((g : ℝ) * n)) := by
  intro v hv
  rcases mem_union.mp hv with h|h
  · obtain ⟨m, hm, rfl⟩ := mem_image.mp h
    exact member_clear hn hg (mem_grid.mp hm).1.1 (mem_grid.mp hm).1.2
  · obtain ⟨m, rfl, hnd⟩ := hw v h
    exact explicit_clearance (by omega) hg hnd

theorem multiple_blocks (hq : 0 < q) (hqn : q < n)
    (hx : 0 ≤ x) (ht : Phase n q p x t) (h : k * x ≤ 1) :
    distance (↑(k * q : ℕ) * t) ≤ 1 / (n : ℝ) := by
  apply (phase_block hq hqn hx ht).mpr
  refine ⟨0, Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left (dvd_mul_left _ _) _),?_⟩
  rw [Nat.cast_zero, mul_zero, sub_zero, abs_of_nonneg (by positivity)]
  push_cast
  linarith [mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α := ℝ) q)]

theorem gap_blocks (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (ht : Phase n q p x t) (hf : F ∈ units n q) (hi : p * F ≡ 1 [MOD q])
    (hs : 1 / (n : ℝ) < distance (F * t)) (hgap : Gap n q k) :
    distance (↑(k * q : ℕ) * t) ≤ 1 / (n : ℝ) := by
  have hu := phase_upper hq hqn hx hx1 ht hf hi hs
  have hfp := (unit_bounds hqn hf).1
  have hd := Nat.sub_pos_of_lt hqn
  rw [top, lt_div_iff₀ (by positivity)] at hu
  apply multiple_blocks hq hqn hx ht
  have h1 : (k : ℝ) * ↑(n - q : ℕ) ≤ F := by exact_mod_cast hgap.lower hf
  apply (mul_le_mul_iff_left₀ (by positivity : (0 : ℝ) < ↑(n - q : ℕ))).mp
  linarith [mul_le_mul_of_nonneg_right h1 hx]

theorem paired_exact {k : ℕ → ℕ} (hn : 4 ≤ n) (hg : 0 < g)
    (hp : Paired n D k) (hgap : ∀ q ∈ D, Gap n q (k q)) :
    Exact n (race n g D (pairs g D k)) := by
  constructor
  · refine ⟨_, lattice_clear hn hg ?_⟩
    intro w hw
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hw
    obtain ⟨_, hqn, hk, hd⟩ := hp q hq
    exact ⟨_, rfl, mult_nodiv hqn (by omega) (paired_big hqn hk hd).2.1⟩
  · rintro ⟨t, ht⟩
    change Free n (race n g D (pairs g D k)) t at ht
    obtain ⟨u, hu, hs, q, hq, hqp, hqn, p, _, F, hf, hi, x, hx, hx1, he⟩ :=
      orient hn ht.grid_time.fract ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩
    have h2 (j : ℕ) (hj : j ∈ D) : 2 ∣ j :=
      (hgap j hj).even (hp j hj).2.1 (hp j hj).2.2.1
    have hF : F ∉ D := by
      intro h
      exact Nat.prime_two.coprime_iff_not_dvd.mp
        ((mem_filter.mp hf).2.of_dvd_right (h2 q hq)).symm (h2 F h)
    obtain ⟨hf1, _, hf2⟩ := unit_bounds hqn hf
    have hb := gap_blocks hqp hqn hx hx1 he hf hi
      (hs F (mem_grid.mpr ⟨⟨hf1, hf2⟩, hF⟩)) (hgap q hq)
    have hv := ht _ (mem_union_right _ (show g * (k q * q) ∈ pairs g D k from
      mem_image_of_mem _ hq))
    rw [dist_dilate,← dist_fract] at hv
    rcases hu with rfl|rfl
    · exact hv.not_ge hb
    · rw [dist_flip] at hb
      exact hv.not_ge hb
