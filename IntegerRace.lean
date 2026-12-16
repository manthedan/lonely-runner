import DoubleGap

/- A check of the statement in race coordinates.  All runners start together.
   V lists the other runners' signed velocities, and w is the chosen velocity.
   The conclusion quantifies over every integral translate of the observer. -/

open MeasureTheory

namespace IntegerRace

private theorem pad {S : Finset ℕ} {n : ℕ} (hn : 2 ≤ n)
    (hs : S.Nonempty) (hc : S.card ≤ n) (hp : ∀ s ∈ S, 0 < s) :
    ∃ W : Finset ℕ, S ⊆ W ∧ 2 ≤ W.card ∧ W.card ≤ n ∧ ∀ s ∈ W, 0 < s := by
  by_cases h : 2 ≤ S.card
  · exact ⟨S, Finset.Subset.refl _, h, hc, hp⟩
  let a := S.max' hs + 1
  have ha : a ∉ S := by
    intro hm
    have := Finset.le_max' S a hm
    unfold a at this
    omega
  have hpos := Finset.card_pos.mpr hs
  refine ⟨insert a S, Finset.subset_insert _ _, ?_, ?_, ?_⟩
  · rw [Finset.card_insert_of_notMem ha]
    omega
  · rw [Finset.card_insert_of_notMem ha]
    omega
  · intro s hmem
    rcases Finset.mem_insert.mp hmem with rfl | hmem
    · exact Nat.succ_pos _
    · exact hp _ hmem

/-- For any designated runner, a lower bound on the length of good times
in a unit period. There can be runners on opposite sides with equal
absolute relative velocity. -/
theorem goodTimes (V : Finset ℤ) (w : ℤ) (hw : w ∉ V) (hn : 2 ≤ V.card) :
    (1 : ℝ) / 1000000 <
      volume.real {t ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ V, ∀ k : ℤ,
        (51 : ℝ) / (100 * (V.card : ℝ)) <
          |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)|} := by
  let S := V.image (fun v => (v - w).natAbs)
  have hs : S.Nonempty :=
    (Finset.card_pos.mp (show 0 < V.card by omega)).image _
  have hp : ∀ s ∈ S, 0 < s := by
    intro s hm
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hm
    exact Int.natAbs_pos.mpr (sub_ne_zero.mpr (by rintro rfl; contradiction))
  obtain ⟨W, hsub, hW, hc, hpos⟩ := pad hn hs Finset.card_image_le hp
  apply (LonelyRunner.uncovered_gap_double hW hpos).trans_le
  apply measureReal_mono
  · intro t ht
    refine ⟨ht.1, ?_⟩
    intro v hv k
    have hvW : (v - w).natAbs ∈ W := hsub (Finset.mem_image_of_mem _ hv)
    have hh := ht.2 _ hvW
    have hr : (51:ℝ) / (100 * (V.card:ℝ)) ≤ 51 / (100 * (W.card:ℝ)) := by
      have hcp : 0 < W.card := by omega
      exact div_le_div_of_nonneg_left (by norm_num) (by positivity)
        (by gcongr)
    have hdist (z : ℤ) := (hr.trans_lt hh).trans_le
      (round_le ((↑(v - w).natAbs:ℝ) * t) z)
    simp only [Nat.cast_natAbs, Int.cast_abs, Int.cast_sub] at hdist
    rcases le_total (0 : ℝ) ((v:ℝ) - (w:ℝ)) with h | h
    · simpa only [abs_of_nonneg h] using hdist k
    · have he : -((v:ℝ) - (w:ℝ)) * t - - (k:ℝ) =
          -(((v:ℝ) - (w:ℝ)) * t - (k:ℝ)) := by ring
      simpa only [abs_of_nonpos h, Int.cast_neg, he, abs_neg] using hdist (-k)
  · exact ne_of_lt (lt_of_le_of_lt
      (measure_mono (show _ ⊆ Set.Icc (0 : ℝ) 1 from fun _ h => h.1))
      (measure_Icc_lt_top))

/-- More than a millionth of the runners enjoy the clearance simultaneously.
Here R includes all the runners, so there are R.card - 1 other runners. -/
theorem simultaneous (R : Finset ℤ) (hn : 3 ≤ R.card) :
    ∃ t ∈ Set.Icc (0 : ℝ) 1, ∃ S : Finset ℤ, S ⊆ R ∧ R.card < 1000000 * S.card ∧
      ∀ w ∈ S, ∀ v ∈ R, v ≠ w → ∀ k : ℤ,
        (51 : ℝ) / (100 * ((R.card - 1 : ℕ) : ℝ)) <
          |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)| := by
  classical
  let I := Set.Icc (0 : ℝ) 1
  let G (w : ℤ) := {t ∈ I | ∀ v ∈ R.erase w, ∀ k : ℤ,
    (51 : ℝ) / (100 * ((R.card - 1 : ℕ) : ℝ)) < |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)|}
  let f (w : ℤ) := (G w).indicator (fun _ => (1 : ℝ))
  have hm (w) : MeasurableSet (G w) := by
    apply measurableSet_Icc.inter
    change MeasurableSet {t : ℝ | ∀ v ∈ R.erase w, ∀ k : ℤ,
      (51 : ℝ) / (100 * ((R.card - 1 : ℕ) : ℝ)) < |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)|}
    simp only [Set.ofPred_forall]
    exact MeasurableSet.iInter fun v => MeasurableSet.iInter fun _ =>
      MeasurableSet.iInter fun k => (isOpen_lt continuous_const
        (((continuous_const.sub continuous_const).mul continuous_id).sub continuous_const).abs).measurableSet
  have hint (w) : IntegrableOn (f w) I :=
    (integrableOn_const (s := I) measure_Icc_lt_top.ne).indicator (hm w)
  have lower (w) (hw : w ∈ R) : (1 : ℝ) / 1000000 < ∫ t in I, f w t := by
    have h := goodTimes (R.erase w) w (Finset.notMem_erase w R)
      (by rw [Finset.card_erase_of_mem hw]; omega)
    rw [Finset.card_erase_of_mem hw] at h
    unfold f
    rw [setIntegral_indicator (hm w), Set.inter_eq_right.mpr (show G w ⊆ I from fun _ ht => ht.1),
      setIntegral_const, smul_eq_mul, mul_one]
    exact h
  have hsum : (R.card : ℝ) / 1000000 < ∫ t in I, ∑ w ∈ R, f w t := by
    rw [integral_finsetSum R (f := f) (fun w _ => hint w)]
    have h := Finset.sum_lt_sum_of_nonempty
      (Finset.card_pos.mp (show 0 < R.card by omega)) lower
    simpa only [Finset.sum_const, nsmul_eq_mul, ← mul_div_assoc, mul_one] using h
  have hex : ∃ t ∈ I, (R.card : ℝ) / 1000000 < ∑ w ∈ R, f w t := by
    by_contra! he
    have hi := setIntegral_mono_on
      (integrable_finsetSum R (f := f) (fun w _ => hint w))
      (integrableOn_const (s := I) measure_Icc_lt_top.ne) measurableSet_Icc he
    rw [setIntegral_const, smul_eq_mul, show volume.real I = 1 by
      unfold I; rw [Real.volume_real_Icc]; norm_num, one_mul] at hi
    exact hsum.not_ge hi
  obtain ⟨t, ht, h⟩ := hex
  let S := R.filter fun w => t ∈ G w
  have hcount : (S.card : ℝ) = ∑ w ∈ R, f w t := by
    change ((R.filter fun w => t ∈ G w).card : ℝ) = _
    simp [Finset.card_filter, f, Set.indicator_apply]
  refine ⟨t, ht, S, Finset.filter_subset _ _, ?_, ?_⟩
  · rw [← hcount, div_lt_iff₀ (by norm_num : (0:ℝ) < 1000000), mul_comm] at h
    exact_mod_cast h
  · intro w hw v hv hne k
    exact (Finset.mem_filter.mp hw).2.2 v (Finset.mem_erase.mpr ⟨hne, hv⟩) k


end IntegerRace
