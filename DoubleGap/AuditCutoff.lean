import DoubleGap.AuditTail

/-! Remove the largest speed one at a time. The bound before each step
forces the new upper segment to stay on the small branch of the quadratic. -/
noncomputable section
namespace LonelyRunner.DoubleGap.Audit

structure Cut (n : ℝ) (V H S : Finset ℕ) : Prop where
  union : H ∪ S = V
  order : upper H S
  ne : S.Nonempty
  tail : fast (avgSp S) H
  small : alpha n S < 0.057
  cap : ∀ v ∈ S, (v:ℝ) ≤ 5 * avgSp S / 2

lemma mean_pos {S : Finset ℕ} (hp : posSpeeds S) (hs : S.Nonempty) : 0 < avgSp S := by
  have h : 0 < (S.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr hs
  exact div_pos (Finset.sum_pos (fun v hv => by exact_mod_cast hp v hv) hs) h

lemma remove_fast {S : Finset ℕ} (hp : posSpeeds S) (hs : S.Nonempty)
    {v : ℕ} (hv : v ∈ S) (hv' : 5*avgSp S/2 < (v:ℝ)) :
    (S.erase v).Nonempty ∧ avgSp (S.erase v) < avgSp S := by
  have hm := mean_pos hp hs
  have hc : (0:ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr hs
  have hsum : ∑ u ∈ S, (u:ℝ) = avgSp S * S.card := by
    rw [avgSp, div_mul_cancel₀ _ hc.ne']
  have hcard : ((S.erase v).card:ℝ) + 1 = S.card := by
    exact_mod_cast Finset.card_erase_add_one hv
  have hsm : ∑ u ∈ S.erase v, (u:ℝ) < avgSp S * (S.erase v).card := by
    have he := Finset.sum_erase_add _ (fun u : ℕ => (u:ℝ)) hv
    nlinarith only [he, hsum, hv', hm, congrArg (fun x : ℝ => avgSp S * x) hcard]
  have hne : (S.erase v).Nonempty := by
    by_contra! h
    simp [h] at hsm
  exact ⟨hne, (div_lt_iff₀ (by exact_mod_cast Finset.card_pos.mpr hne :
    (0:ℝ) < (S.erase v).card)).mpr hsm⟩

lemma cutoff {n : ℝ} {V : Finset ℕ} (hn : 24 ≤ n) (hc : 1 ≤ fracN n V) (hc' : fracN n V ≤ 1.02)
    (hp : posSpeeds V) (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001) :
    ∃ H S, Cut n V H S := by
  have hn' : 0 < n := by linarith
  have step (S H : Finset ℕ) (he : H ∪ S = V) (hu : upper H S) (hs : S.Nonempty)
      (hf : fast (avgSp S) H) (ha : alpha n S < 0.057) : ∃ H S, Cut n V H S := by
    induction S using Finset.strongInductionOn generalizing H
    · rename_i S ih
      by_cases hcap : ∀ v ∈ S, (v:ℝ) ≤ 5*avgSp S/2
      · exact ⟨H,S,he,hu,hs,hf,ha,hcap⟩
      push Not at hcap
      obtain ⟨w,hw,hw'⟩ := hcap
      let v := S.max' hs
      have hv : v ∈ S := S.max'_mem hs
      have hv' : 5*avgSp S/2 < (v:ℝ) := hw'.trans_le
        (by exact_mod_cast S.le_max' w hw)
      have hp' : posSpeeds S := fun u hu => hp u (he ▸ Finset.mem_union_right H hu)
      obtain ⟨hne,hmean⟩ := remove_fast hp' hs hv hv'
      have hpos := mean_pos (S:=S.erase v)
        (fun u hu => hp' u (Finset.mem_of_mem_erase hu)) hne
      have he' : insert v H ∪ S.erase v = V := by
        rw [← he]
        ext u
        simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_erase]
        grind
      have hu' : upper (insert v H) (S.erase v) := by
        intro a ha b hb
        obtain ⟨hne,hbs⟩ := Finset.mem_erase.mp hb
        rcases Finset.mem_insert.mp ha with rfl | ha
        · exact lt_of_le_of_ne (S.le_max' _ hbs) hne
        · exact hu _ ha _ hbs
      have hf' : fast (avgSp (S.erase v)) (insert v H) := by
        intro u hh
        rcases Finset.mem_insert.mp hh with rfl | hh
        · linarith
        · linarith [hf _ hh]
      have ha' : alpha n (S.erase v) ≤ 0.099 := by
        have hcard : ((S.erase v).card:ℝ) + 1 = S.card := by
          exact_mod_cast Finset.card_erase_add_one hv
        have hx : alpha n (S.erase v) = alpha n S + 1/n := by
          unfold alpha fracN
          rw [← hcard]
          ring
        rw [hx]
        linarith only [ha,(div_le_iff₀ hn').mpr (show (1:ℝ) ≤ 0.042*n by linarith)]
      have hsmall := tail_small hn' hc' hp hb hsh hD he' hu' hne hpos rfl hf' ha'
      exact ih (S.erase v) (Finset.erase_ssubset hv) _ he' hu' hne hf' hsmall
  have hne : V.Nonempty := by
    by_contra! h
    norm_num [h,fracN] at hc
  exact step V ∅ (by simp) (by simp [upper]) hne (by simp [fast])
    (by unfold alpha; linarith)

end LonelyRunner.DoubleGap.Audit
