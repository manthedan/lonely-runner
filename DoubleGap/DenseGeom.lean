import DoubleGap.DenseCover
import DoubleGap.DenseCost

/-! Endpoint costs and the upper bound on the gain from expansion. -/
open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap
namespace Dense

variable {n : ℝ} {s : ℕ} {F U V : Finset ℕ} {T : ℝ}

theorem gain_intersection (hn : 24 ≤ n)
    (he : F ∪ U = V) (hh : upper F U) (hf : posSpeeds F) (hu : posSpeeds U) :
    volume.real (covered F (rad n) ∩ covered U (rad n)) =
      excess n V - excess n F - excess n U := by
  have hd : Disjoint F U := Finset.disjoint_left.mpr fun v hv hv' => (hh v hv v hv').false
  have hfrac : fracN n F + fracN n U = fracN n V := by
    unfold fracN
    rw [← add_div,← Nat.cast_add,← Finset.card_union_of_disjoint hd,he]
  have h := measureReal_union_add_inter (s := covered F (rad n)) (μ := volume)
    (measurable_covered U (rad n)) (measure_ne_top _ _) (measure_ne_top _ _)
  have hp : posSpeeds V := by
    rw [← he]
    intro v hv
    exact (Finset.mem_union.mp hv).elim (hf v) (hu v)
  rw [← covered_union, he, vol_covered_rad hn hp,vol_covered_rad hn hf,vol_covered_rad hn hu] at h
  linarith only [h,hfrac]

theorem gain_difference (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (F : Finset ℕ) :
    volume.real (covered F (s*rad n) \ covered F (rad n)) =
      holes n F - volume.real (uncovered F (s*rad n)) := by
  have hd : rad n ≤ s*rad n := by
    have hs' : (1:ℝ) ≤ s := by linarith [q_pos hs]
    exact le_mul_of_one_le_left (rad_pos hn).le hs'
  have hsub : covered F (rad n) ⊆ covered F (s*rad n) := by
    intro t ht
    obtain ⟨v,hv,h⟩ := mem_covered.mp ht
    exact mem_covered.mpr ⟨v,hv,le_trans h hd⟩
  rw [measureReal_sdiff hsub (measurable_covered _ _) (measure_ne_top _ _),
    vol_covered,vol_covered,holes]
  ring

theorem gain (hn : 24 ≤ n)
    (hp : posSpeeds V) (hT : (T : UnitAddCircle) ∈ safeCircle V (rad n)) :
    GainBound n V := by
  intro s F U hs he hh _
  have hsubF : F ⊆ V := he ▸ Finset.subset_union_left
  have hsubU : U ⊆ V := he ▸ Finset.subset_union_right
  have hf : posSpeeds F := fun v hv => hp v (hsubF hv)
  have hu : posSpeeds U := fun v hv => hp v (hsubU hv)
  have htF : (T : UnitAddCircle) ∈ safeCircle F (rad n) := fun v hv => hT v (hsubF hv)
  have hq := q_pos hs
  have hcov := new_cover T hn hs hf hu
  rw [he] at hcov
  have h₁ := reflection_bound hn hs hf htF (measurable_covered U (rad n))
  rw [gain_intersection hn he hh hf hu] at h₁
  have h₂ := contacts_volume hn hs hf hu
  have htips : volume.real (↑(tips T n s F) : Set UnitAddCircle) = 0 := by
    have : NullSingletonClass (volume : Measure UnitAddCircle) := by
      constructor
      intro x
      rw [← Metric.closedBall_zero, AddCircle.volume_closedBall]
      norm_num
    rw [Measure.real, Finset.measure_zero, ENNReal.toReal_zero]
  have hv := (measureReal_mono (μ := volume) hcov (measure_ne_top _ _)).trans
    (measureReal_union_le _ _)
  have hw := measureReal_union_le (μ := volume)
    (safeCircle V (rad n) ∪ (↑(tips T n s F) : Set UnitAddCircle))
    (reflectedSet T n s F (covered U (rad n)))
  have hz := measureReal_union_le (μ := volume)
    (safeCircle V (rad n)) (↑(tips T n s F) : Set UnitAddCircle)
  rw [htips,vol_safe,add_zero] at hz
  rw [gain_difference hn hs F] at hv
  rw [div_le_iff₀ hq, add_mul,add_mul,div_mul_cancel₀ _ hq.ne']
  change volume.real (safeCircle V (rad n) ∪ ↑(tips T n s F)) ≤ holes n V at hz
  linarith only [h₁,h₂,hv,hw,hz]

end Dense
open _root_.LonelyRunner.DoubleGap.Dense

/-- The three geometric estimates needed in the two-percent argument. -/
theorem geom {V : Finset ℕ} {n : ℝ} (hn : 24 ≤ n)
    (hp : posSpeeds V) (hD : 0 < holes n V) (ht : TentBound) :
    GainBound n V ∧ rowBound n V ∧ ∀ S ⊆ V, S.Nonempty →
      ∀ m : ℝ, m = avgSp S → pairCost n S m ≤ costK n S m := by
  have hne : volume (uncovered V (rad n)) ≠ 0 := by
    intro h
    simp [holes,Measure.real,h] at hD
  obtain ⟨T,hq⟩ := nonempty_of_measure_ne_zero hne
  have hT : (T : UnitAddCircle) ∈ safeCircle V (rad n) := by
    intro v hv
    have ht' := hq.2 v hv
    rw [distZ_eq_norm, ← nsmul_eq_mul, AddCircle.coe_nsmul] at ht'
    exact ht'
  have hs {S : Finset ℕ} (h : S ⊆ V) : posSpeeds S := fun v hv => hp v (h hv)
  have hts {S : Finset ℕ} (h : S ⊆ V) : (T : UnitAddCircle) ∈ safeCircle S (rad n) :=
    fun v hv => hT v (h hv)
  exact ⟨gain hn hp hT,
    fun _ h he _ hm => high_rows hn (hs h) he (hts h) ht hm,
    fun _ h he _ hm => pair_cost hn (hs h) he (hts h) ht hm⟩

end LonelyRunner.DoubleGap
