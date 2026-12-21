module
public import WindowForcing.Windows

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma orient (S : Finset ℕ) :
    2 * ((S ×ˢ S).filter fun p => p.1 < p.2).card = S.card * S.card - S.card := by
  rw [← offDiag_card]
  have h := card_filter_add_card_filter_not (s := S.offDiag) (fun p => p.1 < p.2)
  have e : (S.offDiag.filter fun p => p.1 < p.2) = ((S ×ˢ S).filter fun p => p.1 < p.2) := by
    ext ⟨x, y⟩
    simp only [mem_filter, mem_offDiag, mem_product]
    grind
  have f : (S.offDiag.filter fun p => ¬ p.1 < p.2).card =
      ((S ×ˢ S).filter fun p => p.1 < p.2).card := by
    apply card_bij (fun p _ => p.swap)
    · rintro ⟨x, y⟩ t
      simp only [mem_filter, mem_offDiag, mem_product, Prod.swap_prod_mk] at *
      grind
    · exact fun _ _ _ _ t => Prod.swap_injective t
    · rintro ⟨x, y⟩ t
      refine ⟨(y, x),?_, rfl⟩
      simp only [mem_filter, mem_offDiag, mem_product] at *
      grind
  rw [e, f] at h
  rwa [two_mul]

lemma additive (h : H < 2 * m) (hV : Bounded V H) (hm : m ∉ V)
    (hx : x ∈ V) (hy : y ∈ V) (l : x < y) :
    fold m x = fold m y ↔ y = x + m ∨ x + y ∈ ({m, 2 * m, 3 * m} : Finset ℕ) := by
  obtain ⟨a, b⟩ := hV x hx
  obtain ⟨c, d⟩ := hV y hy
  have := fold_cases (show x < 2 * m by omega)
  have := fold_cases (show y < 2 * m by omega)
  have e : x ≠ m := by rintro rfl; contradiction
  have f : y ≠ m := by rintro rfl; contradiction
  simp only [mem_insert, mem_singleton]
  omega

lemma four_lifts (hV : Bounded V H) (h : H < 2 * m) (x : ℕ) : mult V m x ≤ 4 := by
  apply le_trans (b := ({x, m - x, m + x, 2 * m - x} : Finset ℕ).card)
  · apply card_le_card
    intro v hv
    obtain ⟨t, e⟩ := mem_filter.mp hv
    have := (hV v t).2
    have := fold_cases (show v < 2 * m by omega)
    simp only [mem_insert, mem_singleton]
    omega
  · exact (card_insert_le ..).trans (Nat.succ_le_succ ((card_insert_le ..).trans
      (Nat.succ_le_succ ((card_insert_le ..).trans (by simp)))))

lemma pair_sum (hV : Bounded V H) (t : 3 ≤ m) (h : H < 2 * m) (hm : m ∉ V) :
    2 * pairs V m = ∑ a ∈ occupied V m, (mult V m a * mult V m a - mult V m a) := by
  let P := (V ×ˢ V).filter fun p => p.1 < p.2 ∧ p.1.Coprime m ∧
    (p.2 = p.1 + m ∨ p.1 + p.2 ∈ ({m, 2 * m, 3 * m} : Finset ℕ))
  have maps : Set.MapsTo (fun p : ℕ × ℕ => fold m p.1) ↑P ↑(occupied V m) := by
    intro p hp
    obtain ⟨g, _, c, _⟩ := mem_filter.mp hp
    exact mem_image_of_mem _ (mem_filter.mpr ⟨(mem_product.mp g).1, c⟩)
  change 2 * P.card = _
  rw [card_eq_sum_card_fiberwise maps, mul_sum]
  apply sum_congr rfl
  intro a ha
  let S := V.filter fun v => fold m v = a
  have eq : (P.filter fun p => fold m p.1 = a) = ((S ×ˢ S).filter fun p => p.1 < p.2) := by
    ext ⟨x, y⟩
    simp only [P, S, mem_filter, mem_product]
    constructor
    · rintro ⟨⟨⟨hx, hy⟩, l, _, g⟩, e⟩
      exact ⟨⟨⟨hx, e⟩, hy, ((additive h hV hm hx hy l).mpr g).symm.trans e⟩, l⟩
    · rintro ⟨⟨⟨hx, e⟩, hy, f⟩, l⟩
      exact ⟨⟨⟨hx, hy⟩, l, fold_eligible t (occ_sub t V ha) e,
        (additive h hV hm hx hy l).mp (e.trans f.symm)⟩, e⟩
  rw [eq]
  exact orient S

lemma pair_bounds (hn : 3 ≤ N) (hV : Bounded V H) (l : N ≤ m) (r : m < 2 * N)
    (h : H < 2 * m) (hm : m ∉ V) :
    coll V m ≤ pairs V m ∧ pairs V m ≤ 2 * coll V m ∧
    2 * coll V m + m.totient = K N V m + 2 * (eligible V m).card ∧
    2 * coll V m + m.totient ≤ K N V m + 2 * V.card := by
  have t : 3 ≤ m := by omega
  have e := (collision (by omega) t l r ((free_double hV h).mpr hm)).2
  have g : 2 * coll V m ≤ 2 * pairs V m ∧ 2 * pairs V m ≤ 4 * coll V m := by
    rw [pair_sum hV t h hm,← coll_sum t V, mul_sum, mul_sum]
    constructor <;> apply sum_le_sum <;> intro a _ <;>
      have z := four_lifts hV h a <;> interval_cases mult V m a <;> decide
  have : (eligible V m).card ≤ V.card := card_filter_le ..
  omega
