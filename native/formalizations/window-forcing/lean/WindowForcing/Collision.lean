module
public import WindowForcing.Fold

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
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
