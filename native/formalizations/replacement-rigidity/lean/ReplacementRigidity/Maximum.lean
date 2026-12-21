module

public import ReplacementRigidity.Abundance

/-! Select any requested number of good labels and pass to a maximizer.
The estimate is uniform throughout a positive fraction of the grid. -/

@[expose] public section
open Finset Real
namespace ReplacementRigidity
noncomputable section

def Maximizes (n r : ℕ) (D : Finset ℕ) : Prop :=
  D ⊆ Ico 1 n ∧ D.card = r ∧
    ∀ E ⊆ Ico 1 n, E.card = r → uncovered n E ≤ uncovered n D

theorem maximum_range {ε : ℝ} (hε : 0 < ε) :
    ∃ C N : ℕ, 0 < C ∧ ∀ n ≥ N, ∀ r : ℕ, C * r ≤ n →
      ∃ D, Maximizes n r D ∧ (2 * log 2 - ε) * r ≤ n * uncovered n D ∧
        (n : ℝ) * uncovered n D ≤ 2 * r := by
  obtain ⟨B, hB⟩ := exists_nat_gt (max 2 (12 / ε))
  obtain ⟨hb, he⟩ := max_lt_iff.mp hB
  have hb' : 2 ≤ B := by exact_mod_cast hb.le
  have h0 : 0 < B := by omega
  have hc : 0 < 4 * stride B := Nat.mul_pos (by decide)
    (Nat.mul_pos (by omega) (Nat.factorial_pos _))
  have h1 : 12 / (B : ℝ) < ε := (div_lt_iff₀ (by positivity)).mpr
    (by linarith [(div_lt_iff₀ hε).mp he])
  refine ⟨4 * stride B, max 4 ((4 * B * stride B) ^ 2), hc,?_⟩
  intro n hn r hr
  obtain ⟨hn, hn'⟩ := max_le_iff.mp hn
  obtain ⟨S, hs, hl, hu⟩ := many_labels hb' hn hn'
  obtain ⟨T, ht, htr⟩ := exists_subset_card_eq (Nat.le_of_mul_le_mul_left (hr.trans hl) hc)
  have htn := ht.trans hs
  have hmem := mem_powersetCard.mpr ⟨htn, htr⟩
  obtain ⟨D, hd, hmax⟩ := exists_max_image _ (uncovered n) ⟨T, hmem⟩
  obtain ⟨hd',hdr⟩ := mem_powersetCard.mp hd
  refine ⟨D, ⟨hd',hdr, fun E he' her ↦ hmax E (mem_powersetCard.mpr ⟨he',her⟩)⟩,?_,?_⟩
  · have h2 : ∑ _q ∈ T, (2 * log 2 - ε) ≤ ∑ q ∈ T, (n : ℝ) * uncovered n {q} :=
      sum_le_sum fun q hq ↦ (sub_le_sub_left h1.le _).trans (hu q (ht hq))
    rw [sum_const, nsmul_eq_mul, htr, mul_comm,← mul_sum] at h2
    exact h2.trans (mul_le_mul_of_nonneg_left
      ((disjoint_lower hn htn).trans (hmax T hmem)) (by positivity))
  · have h2 := (universal hn hd').trans (min_le_right _ _)
    rw [hdr, le_div_iff₀ (by exact_mod_cast (show 0 < n by omega) : (0 : ℝ) < n)] at h2
    linarith

theorem singleton_limit {ε : ℝ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∃ q : ℕ, Maximizes n 1 {q} ∧
      |(n : ℝ) * uncovered n {q} - 2 * log 2| ≤ ε := by
  obtain ⟨C, N, _, h⟩ := maximum_range hε
  obtain ⟨M, hM⟩ := exists_nat_gt (4 / ε)
  refine ⟨max (max N C) (max M 4),?_⟩
  intro n hn
  obtain ⟨D, hd, hl, _⟩ := h n (by omega) 1 (by omega)
  obtain ⟨q, rfl⟩ := card_eq_one.mp hd.2.1
  obtain ⟨hq, hqn⟩ := mem_Ico.mp (hd.1 (mem_singleton_self q))
  have hu := singleton_upper (by omega : 4 ≤ n) hq hqn
  have h1 : 4 / (n : ℝ) ≤ ε := by
    rw [div_le_iff₀ (by exact_mod_cast (show 0 < n by omega))]
    linarith [mul_le_mul_of_nonneg_right (by exact_mod_cast (by omega : M ≤ n) :
      (M : ℝ) ≤ n) hε.le, (div_lt_iff₀ hε).mp hM]
  rw [Nat.cast_one] at hl
  exact ⟨q, hd, abs_le.mpr ⟨by linarith, by linarith⟩⟩
