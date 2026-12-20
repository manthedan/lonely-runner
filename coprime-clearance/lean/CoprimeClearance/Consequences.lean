module

public import CoprimeClearance.Sparsity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! Specialize the density theorem to coprime sets, prime speeds and three rational constants. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set

theorem coprime_result (c : ℝ) (hc : c < 3 / 4) :
    ∃ N : ℕ, ∃ δ : ℝ, 2 ≤ N ∧ 0 < δ ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  rcases le_or_gt c 0 with h | h
  · refine ⟨2, 1, le_rfl, zero_lt_one, fun V _ hv _ => ?_⟩
    have hm := nonpositive_measure hv h
    exact ⟨hm, strict_witness zero_lt_one hm⟩
  obtain ⟨T, ε, δ, hT, hε, hδ, H⟩ := general c hc
  obtain ⟨N, hN, hsp⟩ := sparse h hT hε
  exact ⟨N, δ, hN, hδ, fun V hn hv hco => H V (hN.trans hn) hv (hsp V hn hv hco)⟩

theorem prime_result (c : ℝ) (hc : c < 3 / 4) :
    ∃ N : ℕ, ∃ δ : ℝ, 2 ≤ N ∧ 0 < δ ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, Nat.Prime v) →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  obtain ⟨N, δ, hN, hδ, H⟩ := coprime_result c hc
  exact ⟨N, δ, hN, hδ, fun V hn hv => H V hn (fun v h => (hv v h).pos)
    (fun u hu v hv' => (Nat.coprime_primes (hv u hu) (hv v hv')).mpr)⟩

theorem numeric_finite (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (7 / 10) 25000 ≤ 1 / 100000) :
    (1 : ℝ) / 20000000 ≤ volume.real (uncovered V (7 / 10)) := by
  have h := finite_bound hv hn (c := 7 / 10) (p := 1 / 100) (L := 1000)
    (T := 25000) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) hb
  norm_num at h
  linarith

theorem numeric_finite_074 (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (37 / 50) 100000 ≤ 1 / 100000) :
    (1 : ℝ) / 4000000 ≤ volume.real (uncovered V (37 / 50)) := by
  have h := finite_bound hv hn (c := 37 / 50) (p := 1 / 100) (L := 500)
    (T := 100000) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) hb
  norm_num at h
  linarith

theorem numeric_finite_0749 (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (749 / 1000) 10000000 ≤ 1 / 10000000) :
    (1 : ℝ) / 4000000000 ≤ volume.real (uncovered V (749 / 1000)) := by
  have h := finite_bound hv hn (c := 749 / 1000) (p := 1 / 1000) (L := 5000)
    (T := 10000000) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) hb
  norm_num at h
  linarith

theorem numeric_result {c T ε δ : ℝ}
    (h : ∀ V : Finset ℕ, 2 ≤ V.card → (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
      δ ≤ volume.real (uncovered V c))
    (hc : 0 < c) (hT : 0 < T) (hε : 0 < ε) (hδ : 0 < δ) :
    ∃ N : ℕ, 2 ≤ N ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  obtain ⟨N, hN, H⟩ := sparse hc hT hε
  refine ⟨N, hN, fun V hn hv hco => ?_⟩
  have hm := h V (hN.trans hn) hv (H V hn hv hco)
  exact ⟨hm, strict_witness hδ hm⟩

end CoprimeClearance
