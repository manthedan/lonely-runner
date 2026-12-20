module

public import ReplacementRigidity.Harmonic

/-! Specializations of the singleton sum to the last label and to a prime
above half. The prime estimate has an explicit uniform remainder. -/

public section
open Finset Real
namespace ReplacementRigidity
variable {n q : ℕ}

theorem top_formula (hn : 4 ≤ n) :
    uncovered n {n - 1} = 2 / (n * (↑(n - 1 : ℕ) : ℝ)) *
      ∑ F ∈ Ico 1 (n - 1) with Nat.Coprime F (n - 1), 1 / (F : ℝ) := by
  have he : units n (n - 1) = (Ico 1 (n - 1)).filter fun F ↦ Nat.Coprime F (n - 1) := by
    ext F
    simp only [units, mem_filter, mem_Ico]
    by_cases h : F = n - 1
    · subst F
      rw [Nat.coprime_self]
      omega
    omega
  rw [one_formula hn (by omega) (by omega), he, cutoff, ite_eq_right (by omega),
    show n - (n - 1) = 1 by omega, mul_comm (↑(n - 1 : ℕ) : ℝ)]
  simp

theorem prime_units (hp : Nat.Prime q) (hqn : q < n) (hs : n < 2 * q) :
    units n q = (Ico (n - q) n).erase q := by
  ext F
  rw [units, mem_filter, mem_erase, Nat.coprime_comm, hp.coprime_iff_not_dvd]
  constructor
  · exact fun h ↦ ⟨fun he ↦ h.2 (by rw [he]), h.1⟩
  · rintro ⟨hne, hm⟩
    obtain ⟨h1, h2⟩ := mem_Ico.mp hm
    exact ⟨hm, fun hd ↦ hne (Nat.eq_of_dvd_of_lt_two_mul (by omega) hd (by omega))⟩

theorem prime_formula (hn : 4 ≤ n) (hp : Nat.Prime q) (hqn : q < n) (hs : n < 2 * q) :
    uncovered n {q} = 2 * ↑(n - q : ℕ) / (q * n : ℝ) *
      ((∑ F ∈ Ico 1 (n - q), 1 / ((F : ℝ) + q)) + ∑ F ∈ Ico (n - q) q, 1 / (F : ℝ)) := by
  let f : ℕ → ℝ := fun i ↦ 1 / (i : ℝ)
  have hd : n - q ≤ q := by omega
  have he : ∑ F ∈ units n q, f F =
      (∑ F ∈ Ico 1 (n - q), 1 / ((F : ℝ) + q)) + ∑ F ∈ Ico (n - q) q, f F := by
    rw [prime_units hp hqn hs]
    have h1 := sum_erase_add (Ico (n - q) n) f (mem_Ico.mpr ⟨hd, hqn⟩)
    have h2 := sum_Ico_consecutive f hd hqn.le
    have h3 := sum_Ico_sub_bot f hqn
    have h4 := sum_Ico_add' f 1 (n - q) q
    rw [Nat.sub_add_cancel hqn.le, add_comm 1] at h4
    simp only [f, Nat.cast_add] at *
    linarith
  rw [one_formula hn hp.pos hqn, cutoff, ite_eq_right (by omega)]
  simp only [sub_zero]
  change _ = _ * (_ + ∑ F ∈ Ico (n - q) q, f F)
  rw [← he, mul_sum, mul_sum]
  apply sum_congr rfl
  intro i _
  unfold f
  ring

theorem prime_error (hn : 4 ≤ n) (hp : Nat.Prime q) (hqn : q < n) (hs : n < 2 * q) :
    |uncovered n {q} - 2 * ↑(n - q : ℕ) / (q * n : ℝ) * log ((n : ℝ) / ↑(n - q : ℕ))| ≤
      4 / (n : ℝ) ^ 2 := by
  have hq := hp.pos
  have hn0 : 0 < n := by omega
  obtain ⟨hl, hu⟩ := unit_sum_bounds hqn
  rw [Nat.totient_prime hp, Nat.cast_sub hq, Nat.cast_one] at hl
  rw [one_formula hn hq hqn, cutoff, ite_eq_right (by omega)]
  simp only [sub_zero]
  have h1 : (n : ℝ) < 2 * q := by exact_mod_cast hs
  generalize (∑ F ∈ units n q, ↑(n - q : ℕ) / (F : ℝ)) = s at hl hu ⊢
  rw [abs_le]
  constructor <;> field_simp <;>
    linarith [mul_le_mul_of_nonneg_right hl (Nat.cast_nonneg (α := ℝ) n),
      mul_le_mul_of_nonneg_right hu (Nat.cast_nonneg (α := ℝ) n)]
