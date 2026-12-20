module
public import BandLaws.Fold

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma fold_eligible (hm : 3 ≤ M) (hx : x ∈ halves M) (h : fold M v = x) :
    v.Coprime M := by
  obtain ⟨c, l⟩ := half_mem.mp hx
  exact fold_cop (by omega) (h.trans (fold_same l).symm) c

lemma occ_sub (hm : 3 ≤ M) (V : Finset ℕ) : occupied V M ⊆ halves M := by
  intro x hx
  obtain ⟨v, hv, rfl⟩ := mem_image.mp hx
  exact fold_half hm (mem_filter.mp hv).2

lemma occ_mem (hm : 3 ≤ M) (hx : x ∈ halves M) :
    x ∈ occupied V M ↔ ∃ v ∈ V, fold M v = x := by
  simp only [occupied, mem_image, eligible, mem_filter]
  exact ⟨fun ⟨v, h, e⟩ => ⟨v, h.1, e⟩, fun ⟨v, h, e⟩ => ⟨v, ⟨h, fold_eligible hm hx e⟩, e⟩⟩

lemma mult_pos (hm : 3 ≤ M) (hx : x ∈ halves M) :
    0 < mult V M x ↔ x ∈ occupied V M := by
  simp [mult, card_pos, Finset.Nonempty, occ_mem hm hx]

lemma witness_halves (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N) (V : Finset ℕ) :
    K N V M = 2 * ((halves M).filter (Avoid N V M)).card := by
  rw [count_avoid hn (by omega), ← double_count hm]
  congr 1
  apply filter_congr
  intro s hs
  have g := (half_mem.mp (fold_half hm (units_mem.mp hs).2)).2
  rw [first hn a b, first hn a b, fold_same g]

lemma count_first (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N) (f : Free V M) :
    K N V M = 2 * (halves M \ occupied V M).card := by
  rw [witness_halves hn hm a b]
  congr 2
  ext x
  rw [mem_filter, mem_sdiff]
  by_cases hx : x ∈ halves M
  · simp [hx, first hn a b, f, occ_mem hm hx, fold_same (half_mem.mp hx).2]
  · simp [hx]

lemma collision (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N) (f : Free V M) :
    K N V M + 2 * (occupied V M).card = M.totient ∧
    2 * coll V M + M.totient = K N V M + 2 * (eligible V M).card := by
  have sub := occ_sub hm V
  have h := card_le_card sub
  have g : (occupied V M).card ≤ (eligible V M).card := card_image_le
  rw [count_first hn hm a b f, card_sdiff_of_subset sub, halves_card hm, coll]
  omega

lemma mult_sum (hm : 3 ≤ M) (V : Finset ℕ) :
    ∑ x ∈ occupied V M, mult V M x = (eligible V M).card := by
  have h : Set.MapsTo (fold M) ↑(eligible V M) ↑(occupied V M) :=
    fun _ hv => mem_image_of_mem _ hv
  rw [card_eq_sum_card_fiberwise h]
  apply sum_congr rfl
  intro x hx
  unfold mult
  congr 1
  ext v
  simp only [eligible, mem_filter]
  exact ⟨fun g => ⟨⟨g.1, fold_eligible hm (occ_sub hm V hx) g.2⟩, g.2⟩,
    fun g => ⟨g.1.1, g.2⟩⟩

lemma coll_sum (hm : 3 ≤ M) (V : Finset ℕ) :
    ∑ x ∈ occupied V M, (mult V M x - 1) = coll V M := by
  unfold coll
  rw [← mult_sum hm V]
  have t : (occupied V M).card = ∑ _ ∈ occupied V M, 1 := by simp
  rw [t]
  exact sum_tsub_distrib _ (fun x hx => (mult_pos hm (occ_sub hm V hx)).mpr hx)

lemma repeated_bound (hm : 3 ≤ M) (V : Finset ℕ) : (repeated V M).card ≤ 2 * coll V M := by
  have maps : Set.MapsTo (fold M) ↑(repeated V M) ↑(occupied V M) :=
    fun _ hv => mem_image_of_mem _ (mem_filter.mp hv).1
  rw [card_eq_sum_card_fiberwise maps, ← coll_sum hm, mul_sum]
  apply sum_le_sum
  intro x _
  by_cases h : ((repeated V M).filter fun v => fold M v = x).Nonempty
  · obtain ⟨v, hv⟩ := h
    obtain ⟨g, e⟩ := mem_filter.mp hv
    obtain ⟨hv, w, hw, ne, ew⟩ := mem_filter.mp g
    have m : 1 < mult V M x := one_lt_card.mpr
      ⟨w, mem_filter.mpr ⟨hw, ew.trans e⟩, v, mem_filter.mpr ⟨(mem_filter.mp hv).1, e⟩, ne⟩
    refine le_trans (b := mult V M x) (card_le_card ?_) (by omega)
    exact filter_subset_filter _ (fun _ h => (mem_filter.mp (mem_filter.mp h).1).1)
  · rw [not_nonempty_iff_eq_empty.mp h, card_empty]
    omega

lemma defect (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N) (f : Free V M) :
    ((halves M).filter fun x => mult V M x ≠ 1).card ≤ K N V M / 2 + coll V M := by
  rw [count_first hn hm a b f, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
  let R := (occupied V M).filter fun x => 1 < mult V M x
  have h : ((halves M).filter fun x => mult V M x ≠ 1) ⊆ (halves M \ occupied V M) ∪ R := by
    intro x hx
    obtain ⟨g, l⟩ := mem_filter.mp hx
    by_cases e : x ∈ occupied V M
    · have := (mult_pos hm g).mpr e
      exact mem_union_right _ (mem_filter.mpr ⟨e, by omega⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨g, e⟩)
  refine (card_le_card h).trans ((card_union_le ..).trans (Nat.add_le_add_left ?_ _))
  rw [← coll_sum hm]
  calc
    R.card = ∑ _ ∈ R, 1 := by simp
    _ ≤ ∑ x ∈ R, (mult V M x - 1) := sum_le_sum fun _ hx =>
      Nat.le_sub_of_add_le (mem_filter.mp hx).2
    _ ≤ _ := sum_le_sum_of_subset (filter_subset ..)
