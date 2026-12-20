module
public import WindowForcing.Transfer

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma weak_eq (hV : Bounded V H) (N : ℕ) :
    miss N V = volume.real {t ∈ Set.Ioc (0 : ℝ) 1 | ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * t - round (v * t)|} := by
  have e : ∀ᵐ (t : ℝ) ∂volume, ∀ v : ℕ, ∀ k : ℤ, v ∈ V →
      |v * t - k| ≠ 1 / (N : ℝ) := by
    refine ae_all_iff.mpr fun v => ae_all_iff.mpr fun k => ?_
    filter_upwards [volume.ae_ne (((k : ℝ) + 1 / N) / v),
      volume.ae_ne (((k : ℝ) - 1 / N) / v)] with t p q
    intro hv h
    have pos := (hV v hv).1
    rcases le_total 0 ((v : ℝ) * t - k) with a|a
    · rw [abs_of_nonneg a] at h
      apply p
      rw [eq_div_iff (by positivity)]
      linarith
    · rw [abs_of_nonpos a] at h
      apply q
      rw [eq_div_iff (by positivity)]
      linarith
  apply measureReal_congr
  filter_upwards [e, volume.ae_ne (1 : ℝ)] with t ht ne
  simp only [Set.mem_Ioo, Set.mem_Ioc, distance_iff]
  exact ⟨fun h => ⟨⟨h.1.1, h.1.2.le⟩, fun v hv => (h.2 v hv).le⟩,
    fun h => ⟨⟨h.1.1, h.1.2.lt_of_ne ne⟩, fun v hv => (h.2 v hv).lt_of_ne (ht v _ hv).symm⟩⟩

lemma integer_test (hn : 0 < N) (hm : 0 < M) (V : Finset ℕ) (b : ℕ) :
    Clear N V (b / (M : ℝ)) ↔
      ∀ v ∈ V, ∀ k : ℤ, M < N * ((v : ℤ) * b - k * M).natAbs := by
  simp only [Clear, scaled hn hm, Nat.div_lt_iff_lt_mul hn, mul_comm N]
