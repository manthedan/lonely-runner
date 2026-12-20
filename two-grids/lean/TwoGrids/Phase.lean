module

public import TwoGrids.Basic
public import Mathlib.Tactic.LinearCombination

/-! Work in units of the target distance. The period is now D. -/
@[expose] public section

namespace TwoGrids

/-- No index up to m brings this phase within one unit of a multiple of D. -/
def Safe (m D : ℕ) (y : ℝ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ m → ∀ k : ℤ, 1 ≤ |j * y - k * (D : ℝ)|

/-- One scaled time x is safe for both grids with period D. -/
def Win (a b m n D : ℕ) : Prop :=
  ∃ x : ℝ, Safe m D (a * x) ∧ Safe n D (b * x)

variable {a b m n D q : ℕ}

theorem Win.swap (h : Win a b m n D) : Win b a n m D := by
  obtain ⟨x, h₁, h₂⟩ := h
  exact ⟨x, h₂, h₁⟩

theorem safe_window {y : ℝ} (hl : 1 ≤ y) (hu : m * y + 1 ≤ D) : Safe m D y := by
  intro j hj jm k
  have h₁ : (1 : ℝ) ≤ j := by exact_mod_cast hj
  have h₂ : (j : ℝ) ≤ m := by exact_mod_cast jm
  rcases le_or_gt k 0 with hk | hk
  · have hk' : (k : ℝ) ≤ 0 := by exact_mod_cast hk
    apply le_trans _ (le_abs_self _)
    nlinarith [mul_nonpos_of_nonpos_of_nonneg hk'
      (Nat.cast_nonneg (α := ℝ) D)]
  · have hk' : (1 : ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
    apply le_trans _ (neg_le_abs _)
    nlinarith [mul_le_mul_of_nonneg_right hk'
      (Nat.cast_nonneg (α := ℝ) D)]

theorem safe_shift {y : ℝ} (h : Safe m D y) (i : ℤ) : Safe m D (y + i * (D : ℝ)) := by
  intro j hj jm k
  convert h j hj jm (k - j * i) using 2
  push_cast
  ring

/-- A rotated mesh hits a closed window of length at least one mesh spacing. -/
theorem win_lift (ha : 0 < a) (hc : a.Coprime b) (hm : m < D)
    (hl : n * D + a * (n + 1) ≤ a * D) : Win a b m n D := by
  have hp : (0 : ℝ) < a := by positivity
  have hd : (0 : ℝ) < D := by exact_mod_cast (show 0 < D by omega)
  let z := ((a : ℝ) - b) / D
  let r := ⌈z⌉
  let y := ((b : ℝ) + r * D) / a
  have hy : Safe n D y := by
    apply safe_window
    · have h := (div_le_iff₀ hd).mp (show z ≤ (r : ℝ) from Int.le_ceil z)
      apply (le_div_iff₀ hp).mpr
      linarith
    · have h : (r : ℝ) - 1 < z := by linarith [show (r : ℝ) < z + 1 from Int.ceil_lt_add_one z]
      have e := (lt_div_iff₀ hd).mp h
      have h' : (n : ℝ) * D + a * (n + 1 : ℝ) ≤ a * (D : ℝ) := by exact_mod_cast hl
      unfold y
      field_simp
      nlinarith [mul_le_mul_of_nonneg_left e.le (Nat.cast_nonneg (α := ℝ) n)]
  let i := b.gcdA a * r
  let k := -(b.gcdB a * r)
  have bez : (b : ℝ) * i = r + (a : ℝ) * k := by
    have e := Nat.gcd_eq_gcd_ab b a
    rw [hc.symm.gcd_eq_one] at e
    have e' : (1 : ℝ) = (b : ℝ) * b.gcdA a + a * (b.gcdB a : ℝ) := by exact_mod_cast e
    unfold i k
    push_cast
    linear_combination - (r : ℝ) * e'
  refine ⟨(1 + (i : ℝ) * D) / a, ?_, ?_⟩
  · rw [mul_div_cancel₀ _ hp.ne']
    apply safe_shift
    apply safe_window le_rfl
    simpa using (show (m : ℝ) + 1 ≤ D by exact_mod_cast hm)
  · have e : (b : ℝ) * ((1 + (i : ℝ) * D) / a) = y + k * (D : ℝ) := by
      unfold y
      field_simp
      linear_combination (D : ℝ) * bez
    rw [e]
    exact safe_shift hy k

/-- No index up to m produces zero modulo q at step a. -/
def Avoid (q a m : ℕ) : Prop := ∀ j : ℕ, 1 ≤ j → j ≤ m → ¬q ∣ a * j

theorem avoid_coprime (hc : q.Coprime a) (hm : m < q) : Avoid q a m := by
  intro j hj jm h
  exact (not_lt.mpr (Nat.le_of_dvd hj (hc.dvd_of_dvd_mul_left h))) (jm.trans_lt hm)

theorem safe_ratio (hq : 0 < q) (hd : q ≤ D) (h : Avoid q a m) :
    Safe m D (a * ((D : ℝ) / q)) := by
  intro j hj jm k
  have ne : ((a : ℤ) * j - q * k) ≠ 0 := by
    intro he
    apply h j hj jm
    rw [← Int.natCast_dvd_natCast, Nat.cast_mul]
    exact ⟨k, sub_eq_zero.mp he⟩
  have he : (1 : ℝ) ≤ |(a : ℝ) * j - q * (k : ℝ)| := by exact_mod_cast Int.one_le_abs ne
  rw [show (j : ℝ) * (a * ((D : ℝ) / q)) - k * (D : ℝ) =
    ((a : ℝ) * j - q * (k : ℝ)) * (D / (q : ℝ)) by field_simp, abs_mul,
    abs_of_nonneg (show 0 ≤ (D : ℝ) / q by positivity)]
  exact one_le_mul_of_one_le_of_one_le he (by
    rw [one_le_div (by positivity : (0 : ℝ) < q)]
    exact_mod_cast hd)

/-- The unscaled time 1/q works when neither grid contains a multiple of q. -/
theorem win_ratio (hq : 0 < q) (hd : q ≤ D) (h : Avoid q a m) (h' : Avoid q b n) :
    Win a b m n D :=
  ⟨_, safe_ratio hq hd h, safe_ratio hq hd h'⟩

theorem win_unit (hn : n ≤ m) (hm : m < q) (hd : q ≤ D) (hc : q.Coprime (a*b)) :
    Win a b m n D := by
  rw [Nat.coprime_mul_iff_right] at hc
  exact win_ratio (by omega) hd (avoid_coprime hc.1 hm) (avoid_coprime hc.2 (by omega))

end TwoGrids
