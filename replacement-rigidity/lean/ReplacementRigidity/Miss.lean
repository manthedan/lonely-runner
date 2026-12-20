module

public import ReplacementRigidity.Regular

/-! The distance to the nearest integer is 1-Lipschitz. Thus a strict time
gives an open subinterval of strict times in the unit period. -/

@[expose] public section

open MeasureTheory
namespace ReplacementRigidity
noncomputable section

def miss (n : ℕ) (V : Finset ℕ) : ℝ :=
  volume.real {t ∈ Set.Ioo (0 : ℝ) 1 | ∀ v ∈ V, 1 / (n : ℝ) < distance (v * t)}

theorem continuous_distance : Continuous distance := by
  have hl (x y : ℝ) : distance x - distance y ≤ |x - y| := by
    have h := abs_sub_abs_le_abs_sub (x - round y) (y - round y)
    rw [sub_sub_sub_cancel_right] at h
    exact le_trans (sub_le_sub_right (round_le x (round y)) _) h
  apply LipschitzWith.continuous (K := 1)
  apply LipschitzWith.of_dist_le_mul
  intro x y
  simp only [Real.dist_eq, NNReal.coe_one, one_mul, abs_le]
  exact ⟨by linarith [hl y x, abs_sub_comm x y], hl x y⟩

theorem strict_iff {n : ℕ} {V : Finset ℕ} : Strict n V ↔ 0 < miss n V := by
  let A := {t ∈ Set.Ioo (0 : ℝ) 1 | Free n V t}
  have hf : volume A < ⊤ := (measure_mono (Set.sep_subset _ _)).trans_lt measure_Ioo_lt_top
  have ho : IsOpen A := by
    have he : A = Set.Ioo (0 : ℝ) 1 ∩ ⋂ v ∈ V, {t : ℝ | 1 / (n : ℝ) < distance (v * t)} := by
      ext t
      simp [A, Free]
    rw [he]
    exact isOpen_Ioo.inter (isOpen_biInter_finset fun v _ ↦
      isOpen_lt continuous_const (continuous_distance.comp (continuous_const.mul continuous_id)))
  change Strict n V ↔ 0 < (volume A).toReal
  constructor
  · rintro ⟨t, ht⟩
    apply ENNReal.toReal_pos _ hf.ne
    apply (ho.measure_pos volume _).ne'
    rcases V.eq_empty_or_nonempty with h|⟨v, hv⟩
    · exact ⟨1 / 2, ⟨by norm_num, by norm_num⟩, by simp [Free, h]⟩
    change Free n V t at ht
    have h0 : 0 < Int.fract t := by
      by_contra! h
      have he := le_antisymm h (Int.fract_nonneg t)
      have hl := ht.fract v hv
      simp [he, distance] at hl
      exact (Nat.cast_nonneg (α := ℝ) n).not_gt hl
    exact ⟨_, ⟨h0, Int.fract_lt_one _⟩, ht.fract⟩
  · intro h
    by_contra hs
    have he : A = ∅ := Set.eq_empty_of_forall_notMem fun t ht ↦ hs ⟨t, ht.2⟩
    simp [he] at h
