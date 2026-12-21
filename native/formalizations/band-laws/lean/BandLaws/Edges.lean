module
public import BandLaws.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

def later (V : Finset ℕ) (M : ℕ) := (eligible V M).filter fun v =>
  ∃ w ∈ eligible V M, w < v ∧ fold M w = fold M v

lemma later_bound (V : Finset ℕ) (M : ℕ) : (later V M).card ≤ coll V M := by
  have sub : occupied V M ⊆ ((eligible V M) \ later V M).image (fold M) := by
    intro x hx
    obtain ⟨v, hv, e⟩ := mem_image.mp hx
    let T := (eligible V M).filter fun z => fold M z = x
    have g : T.Nonempty := ⟨v, mem_filter.mpr ⟨hv, e⟩⟩
    obtain ⟨l, f⟩ := mem_filter.mp (min'_mem T g)
    refine mem_image.mpr ⟨T.min' g, mem_sdiff.mpr ⟨l, ?_⟩, f⟩
    intro h
    obtain ⟨_, w, hw, a, b⟩ := mem_filter.mp h
    exact a.not_ge (min'_le T w (mem_filter.mpr ⟨hw, b.trans f⟩))
  have l := (card_le_card sub).trans card_image_le
  have le : later V M ⊆ eligible V M := filter_subset ..
  rw [card_sdiff_of_subset le] at l
  have := card_le_card le
  unfold coll
  omega

lemma edge_later (hm : 0 < M) (hx : x ∈ V) (hy : y ∈ V) (l : x < y)
    (c : x.Coprime y) (e : x + y = M ∨ y - x = M) : y ∈ later V M := by
  have g : x.Coprime M ∧ fold M x = fold M y := by
    rw [fold_iff hm]
    rcases e with e|e
    · refine ⟨by rw [← e, add_comm]; exact Nat.coprime_add_self_right.mpr c, Or.inr ?_⟩
      rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, e, ZMod.natCast_self]
    · have a : y = M + x := by omega
      refine ⟨Nat.coprime_add_self_right.mp (a ▸ c), Or.inl ?_⟩
      rw [a, Nat.cast_add, ZMod.natCast_self, zero_add]
  exact mem_filter.mpr ⟨mem_filter.mpr ⟨hy, fold_cop hm g.2.symm g.1⟩, x,
    mem_filter.mpr ⟨hx, g.1⟩, l, g.2⟩

lemma pair_local (hV : Bounded V H) (hm : 0 < M) (S : Finset ℕ) :
    ((edges V S (· + ·)).filter fun p => p.1 + p.2 = M).card +
    ((edges V S (fun x y => y - x)).filter fun p => p.2 - p.1 = M).card ≤ coll V M := by
  let A := (edges V S (· + ·)).filter fun p => p.1 + p.2 = M
  let B := (edges V S (fun x y => y - x)).filter fun p => p.2 - p.1 = M
  have dis : Disjoint A B := by
    apply Finset.disjoint_left.mpr
    intro p a b
    have := (hV p.1 (mem_product.mp (mem_filter.mp (mem_filter.mp a).1).1).1).1
    have := (mem_filter.mp a).2
    have := (mem_filter.mp b).2
    omega
  rw [← card_union_of_disjoint dis]
  refine le_trans ?_ (later_bound V M)
  apply card_le_card_of_injOn Prod.snd
  · intro p hp
    rcases mem_union.mp hp with a|a
    · obtain ⟨k, e⟩ := mem_filter.mp a
      obtain ⟨h, l, c, _⟩ := mem_filter.mp k
      exact edge_later hm (mem_product.mp h).1 (mem_product.mp h).2 l c (Or.inl e)
    · obtain ⟨k, e⟩ := mem_filter.mp a
      obtain ⟨h, l, c, _⟩ := mem_filter.mp k
      exact edge_later hm (mem_product.mp h).1 (mem_product.mp h).2 l c (Or.inr e)
  · have g : ∀ p ∈ A ∪ B, 0 < p.1 ∧ (p.1 + p.2 = M ∨ p.2 - p.1 = M) := by
      intro p hp
      rcases mem_union.mp hp with a|a
      · exact ⟨(hV _ (mem_product.mp (mem_filter.mp (mem_filter.mp a).1).1).1).1,
          Or.inl (mem_filter.mp a).2⟩
      · exact ⟨(hV _ (mem_product.mp (mem_filter.mp (mem_filter.mp a).1).1).1).1,
          Or.inr (mem_filter.mp a).2⟩
    intro p hp q hq e
    have := g _ hp
    have := g _ hq
    exact Prod.ext (by omega) e

lemma pair_budget (hn : 0 < N) (hV : Bounded V H) (S : Finset ℕ)
    (hs : ∀ M ∈ S, 3 ≤ M ∧ N ≤ M ∧ M < 2 * N ∧ Free V M) :
    2 * ((edges V S (· + ·)).card + (edges V S (fun x y => y - x)).card) +
      ∑ M ∈ S, M.totient ≤ ∑ M ∈ S, (K N V M + 2 * (eligible V M).card) := by
  have maps (op : ℕ → ℕ → ℕ) :
      Set.MapsTo (fun p : ℕ × ℕ => op p.1 p.2) ↑(edges V S op) ↑S :=
    fun _ hp => (mem_filter.mp hp).2.2.2
  rw [card_eq_sum_card_fiberwise (maps (· + ·)), card_eq_sum_card_fiberwise (maps (fun x y => y - x)),
    ← sum_add_distrib, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro M hM
  obtain ⟨hm, a, b, f⟩ := hs M hM
  rw [← (collision hn hm a b f).2]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 (pair_local hV (by omega) S)) _

lemma filtered_budget (hn : 0 < N) (hV : Bounded V H) (size : V.card ≤ N)
    (S T : Finset ℕ) (st : S ⊆ T) (hs : ∀ M ∈ S, 3 ≤ M ∧ N ≤ M ∧ M < 2 * N ∧ Free V M) :
    2 * ((edges V S (· + ·)).card + (edges V S (fun x y => y - x)).card) ≤
      (∑ M ∈ T, K N V M) + ∑ M ∈ S, (2 * N - M.totient) := by
  have l := pair_budget hn hV S hs
  have g : ∑ M ∈ S, (K N V M + 2 * (eligible V M).card) ≤
      ∑ M ∈ S, (K N V M + (2 * N - M.totient) + M.totient) := by
    apply sum_le_sum
    intro M hM
    have a := (card_le_card (show eligible V M ⊆ V from filter_subset ..)).trans size
    omega
  conv_rhs at g => rw [sum_add_distrib, sum_add_distrib]
  have e := Nat.le_of_add_le_add_right (l.trans g)
  exact e.trans (Nat.add_le_add_right (sum_le_sum_of_subset st) _)
