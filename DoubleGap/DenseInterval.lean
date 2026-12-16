import DoubleGap.Setup

/-!
A weighted endpoint estimate on a cut circle.  The induction for a linear
chain removes the last interval.  A second induction handles containment.
-/

open MeasureTheory Set
open scoped ENNReal
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {ι : Type*}

/-- The real intervals with their original, unexpanded endpoints. -/
def segs (S : Finset ι) (l r : ι → ℝ) : Set ℝ :=
  ⋃ i ∈ S, Icc (l i) (r i)

variable {S : Finset ι} {l r W : ι → ℝ} {P : ι → ι → ℝ} {k : ℝ}

theorem mem_segs {x : ℝ} : x ∈ segs S l r ↔ ∃ i ∈ S, x ∈ Icc (l i) (r i) :=
  by simp [segs]; grind

theorem segs_compact (S : Finset ι) (l r : ι → ℝ) : IsCompact (segs S l r) :=
  S.isCompact_biUnion fun _ _ => isCompact_Icc

private theorem segs_erase [DecidableEq ι] {i : ι} (hi : i ∈ S) (l r : ι → ℝ) :
    segs S l r = segs (S.erase i) l r ∪ Icc (l i) (r i) := by
  ext x
  simp only [mem_segs, mem_union, Finset.mem_erase]
  constructor
  · rintro ⟨j,hj,h⟩
    by_cases e : j = i
    · exact Or.inr (e ▸ h)
    · exact Or.inl ⟨j,⟨e,hj⟩,h⟩
  · rintro (⟨j,⟨_,hj⟩,h⟩|h)
    · exact ⟨j,hj,h⟩
    · exact ⟨i,hi,h⟩

/-- If the rightmost interval starts last, the part it shares with
the earlier union is determined by the previous rightmost endpoint. -/
private theorem segs_last [DecidableEq ι] {i j : ι}
    (hi : i ∈ S) (hj : j ∈ S.erase i)
    (hmax : ∀ z ∈ S.erase i, r z ≤ r j)
    (hl : l j ≤ l i) (hr : r j ≤ r i) (hi' : l i ≤ r i) :
    volume.real (segs S l r) + max (r j-l i) 0 =
        volume.real (segs (S.erase i) l r) + (r i-l i) := by
  have he : segs (S.erase i) l r ∩ Icc (l i) (r i) = Icc (l i) (r j) := by
    ext t
    constructor
    · rintro ⟨ht,h⟩
      obtain ⟨z,hz,hzt⟩ := mem_segs.mp ht
      exact ⟨h.1,hzt.2.trans (hmax z hz)⟩
    · exact fun ht => ⟨mem_segs.mpr ⟨j,hj,hl.trans ht.1,ht.2⟩,ht.1,ht.2.trans hr⟩
  have h := measureReal_union_add_inter (μ := volume) (s := segs (S.erase i) l r)
    (t := Icc (l i) (r i)) measurableSet_Icc (segs_compact _ _ _).measure_lt_top.ne
    isCompact_Icc.measure_lt_top.ne
  rw [he, Real.volume_real_Icc, Real.volume_real_Icc, max_eq_left (sub_nonneg.mpr hi')] at h
  rw [segs_erase hi]
  exact h

private theorem edge_sum_erase [DecidableEq ι] {i j : ι}
    (hi : i ∈ S) (hj : j ∈ S.erase i) (hp : ∀ a ∈ S, ∀ b ∈ S, 0 ≤ P a b) :
    (∑ a ∈ S.erase i, ∑ b ∈ S.erase i, P a b) + P j i ≤
    (∑ a ∈ S, ∑ b ∈ S, P a b) := by
  calc
    _ ≤ (∑ a ∈ S.erase i, ∑ b ∈ S.erase i, P a b) +
        ∑ a ∈ S.erase i, P a i := by
      gcongr
      exact Finset.single_le_sum (fun a ha => hp a (Finset.mem_of_mem_erase ha) i hi) hj
    _ = ∑ a ∈ S.erase i, ∑ b ∈ S, P a b := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun a _ => Finset.sum_erase_add _ _ hi
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset _ _)
      (fun a ha _ => Finset.sum_nonneg (hp a ha))

/-- The surviving intervals have strictly ordered left and right endpoints. -/
private theorem linear_chain (S : Finset ι) {a b : ι} (ha : a ∈ S) (hb : b ∈ S)
    (hfirst : ∀ z ∈ S, l a ≤ l z) (hlast : ∀ z ∈ S, r z ≤ r b)
    (hlen : ∀ z ∈ S, l z ≤ r z)
    (hord : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → r i ≤ r j → l i < l j)
    (hp : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ P i j)
    (hedge : ∀ i ∈ S, ∀ j ∈ S, l i < l j →
      W i + W j ≤ k * |l j - r i| + P i j) :
    2 * (∑ i ∈ S, W i) - W a - W b ≤
      k * (r b - l a + (∑ i ∈ S, (r i - l i)) - 2 * volume.real (segs S l r)) +
        ∑ i ∈ S, ∑ j ∈ S, P i j := by
  classical
  induction S using Finset.strongInductionOn generalizing b with
  | _ S ih =>
    by_cases h : (S.erase b).Nonempty
    · obtain ⟨c,hc,hmax⟩ := Finset.exists_max_image _ r h
      have hcs := Finset.mem_of_mem_erase hc
      have hcb := hord c hcs b hb (Finset.mem_erase.mp hc).1 (hlast c hcs)
      have hab : a ≠ b := by
        intro hab
        exact hcb.not_ge (hab ▸ hfirst c hcs)
      have ha' := Finset.mem_erase.mpr ⟨hab,ha⟩
      have hs : S.erase b ⊆ S := Finset.erase_subset _ _
      have hi := ih _ (Finset.erase_ssubset hb) ha' hc
        (fun z hz => hfirst z (hs hz)) hmax (fun z hz => hlen z (hs hz))
        (fun i hi j hj => hord i (hs hi) j (hs hj))
        (fun i hi j hj => hp i (hs hi) j (hs hj))
        (fun i hi j hj => hedge i (hs hi) j (hs hj))
      have hvol := segs_last hb hc hmax hcb.le (hlast c hcs) (hlen b hb)
      have hrel : |l b - r c| = l b - r c + 2 * max (r c - l b) 0 := by
        rcases le_total (r c) (l b) with hle|hle
        · rw [abs_of_nonneg (sub_nonneg.mpr hle), max_eq_right (sub_nonpos.mpr hle)]
          ring
        · rw [abs_of_nonpos (sub_nonpos.mpr hle), max_eq_left (sub_nonneg.mpr hle)]
          ring
      have he := hedge c hcs b hb hcb
      rw [hrel] at he
      have hsum := edge_sum_erase hb hc hp
      have hw := Finset.sum_erase_add S W hb
      have hl := Finset.sum_erase_add S (fun i => r i - l i) hb
      linear_combination hi + he + hsum - 2 * hw + k * hl + 2*k * hvol
    · have he : S = {b} := by
        ext z
        rw [Finset.mem_singleton]
        exact ⟨fun hz => by
          by_contra e
          exact h ⟨z, Finset.mem_erase.mpr ⟨e,hz⟩⟩,fun hzb => hzb.symm ▸ hb⟩
      have hab : a = b := Finset.mem_singleton.mp (he ▸ ha : a ∈ ({b} : Finset ι))
      subst a
      have hlen' := hlen b hb
      have hp' := hp b hb b hb
      rw [he]
      have hh : segs {b} l r = Icc (l b) (r b) := by ext; simp [mem_segs]
      simp only [hh, Finset.sum_singleton,
        Real.volume_real_Icc, max_eq_left (sub_nonneg.mpr hlen')]
      linarith


/-- Each endpoint has credit at most its half-length. At an edge between
successive intervals, a gap costs at most a fixed multiple of its length.
The same estimate holds across the cut with the first interval shifted by one. -/
theorem endpoint_bound (S : Finset ι) (hne : S.Nonempty) (hk : 1 ≤ k)
    (hlen : ∀ z ∈ S, l z ≤ r z)
    (hw : ∀ z ∈ S, 2 * W z ≤ r z - l z)
    (hp : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ P i j)
    (hedge : ∀ i ∈ S, ∀ j ∈ S, l i < l j → r i ≤ r j →
      W i + W j ≤ k * |l j - r i| + P i j)
    (hwrap : ∀ i ∈ S, ∀ j ∈ S, l j ≤ l i → r j ≤ r i →
      W i + W j ≤ k * (l j + 1 - r i) + P i j) :
    2 * (∑ i ∈ S, W i) ≤
      k * (1 + (∑ i ∈ S, (r i - l i)) - 2 * volume.real (segs S l r)) +
        ∑ i ∈ S, ∑ j ∈ S, P i j := by
  classical
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases hord : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → r i ≤ r j → l i < l j
    · obtain ⟨a,ha,hfirst⟩ := Finset.exists_min_image S l hne
      obtain ⟨b,hb,hlast⟩ := Finset.exists_max_image S r hne
      let L := fun i j => if l i < l j then P i j else 0
      have hL (i) (hi : i ∈ S) (j) (hj : j ∈ S) : 0 ≤ L i j ∧ L i j ≤ P i j := by
        dsimp [L]
        split <;> simp [hp i hi j hj]
      have he (i) (hi : i ∈ S) (j) (hj : j ∈ S) (h : l i < l j) :
          W i + W j ≤ k * |l j - r i| + L i j := by
        have hne' : j ≠ i := by intro e; exact h.ne (congrArg l e.symm)
        have hle : r i ≤ r j := by
          by_contra! h'
          exact h.asymm (hord j hj i hi hne' h'.le)
        simpa only [L, ite_eq_left h] using hedge i hi j hj h hle
      have hlin := linear_chain S ha hb hfirst hlast hlen hord
        (fun i hi j hj => (hL i hi j hj).1) he
      have hgap := hwrap b hb a ha (hfirst b hb) (hlast a ha)
      have hsum : P b a ≤ ∑ i ∈ S, ∑ j ∈ S, (P i j - L i j) := by
        have hn (i) (hi : i ∈ S) (j) (hj : j ∈ S) :
            0 ≤ P i j - L i j := sub_nonneg.mpr (hL i hi j hj).2
        have hbb := Finset.single_le_sum (hn b hb) ha
        have hbs := Finset.single_le_sum
          (f := fun i => ∑ j ∈ S, (P i j - L i j))
          (fun i hi => Finset.sum_nonneg (hn i hi)) hb
        simpa only [L, ite_eq_right (not_lt.mpr (hfirst b hb)), sub_zero] using hbb.trans hbs
      simp_rw [Finset.sum_sub_distrib] at hsum
      linear_combination hlin + hgap + hsum
    · push Not at hord
      obtain ⟨i,hi,j,hj,hij,hr,hl⟩ := hord
      have hs : S.erase i ⊆ S := Finset.erase_subset _ _
      have hj' := Finset.mem_erase.mpr ⟨hij.symm,hj⟩
      have hcov : segs S l r = segs (S.erase i) l r := by
        rw [segs_erase hi]
        exact union_eq_self_of_subset_right fun t ht =>
          mem_segs.mpr ⟨j,hj',hl.trans ht.1,ht.2.trans hr⟩
      have hi' := ih _ (Finset.erase_ssubset hi) ⟨j,hj'⟩
        (fun z hz => hlen z (hs hz)) (fun z hz => hw z (hs hz))
        (fun a ha b hb => hp a (hs ha) b (hs hb))
        (fun a ha b hb => hedge a (hs ha) b (hs hb))
        (fun a ha b hb => hwrap a (hs ha) b (hs hb))
      have hsum := edge_sum_erase hi hj' hp
      have hsc := Finset.sum_erase_add S W hi
      have hlen' := Finset.sum_erase_add S (fun i => r i - l i) hi
      have hk' := mul_le_mul_of_nonneg_right hk (sub_nonneg.mpr (hlen i hi))
      rw [hcov]
      linear_combination hi' + hsum + hp j hj i hi + hw i hi + hk' - 2*hsc + k*hlen'

end LonelyRunner.DoubleGap.Dense
