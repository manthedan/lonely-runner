module

public import ReplacementRigidity.Strips
import Mathlib.Tactic.IntervalCases

/-! For 2q < n both signs approach phase 1/2. The common index there and
a long enough interval exclude all but two exceptional insertions. -/

public section
open Finset
namespace ReplacementRigidity
variable {n q g m F h : ℕ}

theorem neg_one_unit (hq : 0 < q) : (q - 1).Coprime q :=
  (Nat.coprime_self_sub_left hq).mpr (Nat.coprime_one_left q)

/-- At x = 1 / 2 every unit must use the same h, since 2q < n.
The two opposite units then force q to divide 2h. -/
theorem common_index (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hs : 2 * q < n)
    (hm : n ≤ m) (hb : ¬ Strict n (race n g {q} {g * m})) :
    ∃ h : ℕ, 0 < h ∧ q ∣ 2 * h ∧ m ≡ h [MOD q] ∧
      2 * n * h ≤ m + 2 * q ∧ m ≤ 2 * n * h + 2 * q ∧
      ∀ F ∈ units n q, m * (n - q) ≤ (n * h + q) * F := by
  have hqn : q < n := by omega
  obtain ⟨F, hf, hi⟩ := inv_unit hq hqn (Nat.coprime_one_left q)
  rw [one_mul] at hi
  obtain ⟨h, hc, hl, _⟩ := forced_bounds hn hg hq hqn hb hf
  have hc' : m ≡ h [MOD q] := (hc.trans (hi.mul_left h)).trans (by rw [mul_one])
  rw [cutoff, ite_eq_left hs, abs_le] at hl
  have hlo : 2 * n * h ≤ m + 2 * q := by
    exact_mod_cast (show (2 : ℝ) * n * h ≤ m + 2 * (q : ℝ) by linarith)
  have hhi : m ≤ 2 * n * h + 2 * q := by
    exact_mod_cast (show (m : ℝ) ≤ 2 * n * h + 2 * (q : ℝ) by linarith)
  have hp : 0 < h := by
    by_contra! he
    rw [show h = 0 by omega, mul_zero] at hhi
    omega
  have hu (G : ℕ) (hG : G ∈ units n q) :
      m ≡ h * G [MOD q] ∧ m * (n - q) ≤ (n * h + q) * G := by
    obtain ⟨j, hj, hl',hr⟩ := forced_bounds hn hg hq hqn hb hG
    rw [cutoff, ite_eq_left hs, abs_le] at hl'
    have h1 : (2 : ℝ) * q < n := by exact_mod_cast hs
    have he : j = h := by
      rcases lt_trichotomy j h with hlt|he|hgt
      · have ht : (j : ℝ) + 1 ≤ h := by exact_mod_cast hlt
        nlinarith
      · exact he
      · have ht : (h : ℝ) + 1 ≤ j := by exact_mod_cast hgt
        nlinarith
    subst j
    have hgp := (unit_bounds hqn hG).1
    have ht := (abs_le.mp hr).2
    rw [top,← mul_div_assoc, sub_le_iff_le_add, div_le_iff₀ (by positivity), add_comm (q : ℝ)] at ht
    exact ⟨hj, by exact_mod_cast ht⟩
  obtain ⟨G, hG, hgi⟩ := inv_unit hq hqn (neg_one_unit hq)
  have hmod : h * (q - 1) ≡ h [MOD q] := by
    apply Nat.ModEq.trans (hc'.symm.mul_right (q - 1))
    apply Nat.ModEq.trans ((hu G hG).1.mul_right (q - 1))
    rw [mul_assoc, mul_comm G]
    simpa using hgi.mul_left h
  have he := hmod.add_right h
  rw [← Nat.mul_succ, show (q - 1).succ = q by omega,← two_mul] at he
  exact ⟨h, hp, he.dvd_iff (dvd_refl q) |>.mp (dvd_mul_left _ _), hc',hlo, hhi,
    fun G hG ↦ (hu G hG).2⟩

/-- A single sufficiently long wing rules out all positive half - integral
central indices. -/
theorem long_wing (hn : 4 ≤ n) (hq : 2 ≤ q) (hs : 2 * q < n)
    (he : ¬ (q = 2 ∧ (n = 5 ∨ n = 6))) :
    ∃ F ∈ units n q, (n - 2) * (2 * (n - q)) > (n + 2) * F := by
  by_cases hlarge : 2 * q + 4 ≤ n
  · obtain ⟨F, hf, _⟩ := inv_unit (by omega : 0 < q) (by omega : q < n) (Nat.coprime_one_left q)
    have hf' := (unit_bounds (by omega : q < n) hf).2.2
    refine ⟨F, hf,?_⟩
    have ht : n + 4 ≤ 2 * (n - q) := by omega
    have h1 := Nat.mul_le_mul_left (n - 2) ht
    have h2 := Nat.mul_le_mul_left (n + 2) (show F ≤ n - 1 by omega)
    have hn' : 8 ≤ n := by omega
    zify [show 2 ≤ n by omega, show 1 ≤ n by omega] at *
    nlinarith
  by_cases heq : n = 2 * q + 1
  · have hc : (q + 1).Coprime q := Nat.coprime_self_add_left.mpr (Nat.coprime_one_left _)
    refine ⟨q + 1, mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega, by omega⟩, hc⟩,?_⟩
    rw [show n - q = q + 1 by omega,← mul_assoc]
    exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  by_cases hle : n - q ≤ 2 * q - 1
  · have hc : (2 * q - 1).Coprime q := by
      rw [show 2 * q - 1 = q + (q - 1) by omega, Nat.coprime_self_add_left]
      exact neg_one_unit (by omega)
    refine ⟨2 * q - 1, mem_filter.mpr ⟨mem_Ico.mpr ⟨hle, by omega⟩, hc⟩,?_⟩
    have ht : q + 2 ≤ n - q := by omega
    have h1 := Nat.mul_le_mul_left (n - 2) (Nat.mul_le_mul_left 2 ht)
    have h2 : 2 * q + 2 ≤ n := by omega
    zify [show 2 ≤ n by omega, show 1 ≤ 2 * q by omega] at *
    nlinarith
  have hc : (q = 2 ∧ n = 7) ∨ (q = 3 ∧ n = 9) := by omega
  rcases hc with ⟨rfl, rfl⟩|⟨rfl, rfl⟩
  · exact ⟨5, by decide⟩
  · exact ⟨7, by decide⟩

theorem small_law (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hs : 2 * q < n)
    (hm : n ≤ m) (hb : ¬ Strict n (race n g {q} {g * m})) :
    SingleLaw n g q (g * m) := by
  obtain ⟨h, hp, hd, hc, hl, _, hu⟩ := common_index hn hg hq hs hm hb
  by_cases he : q = 2 ∧ (n = 5 ∨ n = 6)
  · obtain ⟨rfl, he⟩ := he
    change m % 2 = h % 2 at hc
    rcases he with rfl|rfl
    · have hh := hu 3 (by decide)
      norm_num at hh hl
      have hh1 : h = 1 := by omega
      subst h
      exact Or.inr (Or.inl ⟨rfl, rfl, by rw [show m = 7 by omega]⟩)
    · have hh := hu 5 (by decide)
      norm_num at hh hl
      have hh1 : h = 1 := by omega
      subst h
      exact Or.inr (Or.inr ⟨rfl, rfl, by rw [show m = 9 by omega]⟩)
  exfalso
  by_cases h1 : q = 1
  · subst q
    have hf : n - 1 ∈ units n 1 :=
      mem_filter.mpr ⟨mem_Ico.mpr ⟨le_rfl, by omega⟩, Nat.coprime_one_right _⟩
    have ht := (mul_le_mul_iff_left₀ (show 0 < n - 1 by omega)).mp (hu _ hf)
    nlinarith
  obtain ⟨F, hf, hw⟩ := long_wing hn (by omega) hs he
  have hq' := Nat.le_of_dvd (show 0 < 2 * h by omega) hd
  have hm' : (n - 2) * q ≤ m := by
    rw [Nat.sub_mul]
    apply Nat.sub_le_iff_le_add.mpr
    nlinarith [Nat.mul_le_mul_left n hq']
  have ht : F ≤ 2 * (n - q) := by have := (unit_bounds (by omega : q < n) hf).2.2; omega
  have hu' := hu F hf
  have hw' := Nat.mul_lt_mul_of_pos_right hw hq
  have hl' := Nat.mul_le_mul_right F hl
  have he' : m * (2 * (n - q) - F) + m * F = m * (2 * (n - q)) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel ht]
  have he'' : (n - 2) * q * (2 * (n - q) - F) + (n - 2) * q * F = (n - 2) * q * (2 * (n - q)) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel ht]
  have hle := Nat.mul_le_mul_right (2 * (n - q) - F) hm'
  have heq : n + 2 = (n - 2) + 4 := by omega
  rw [heq] at hw'
  linarith only [hle, he',he'',hw',hu',hl']
