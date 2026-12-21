module

public import CoprimeOdd.Maximum

/-! A triple of occupied labels gives three translates. Once the shifts
avoid a specified prime, two translates may be restricted to labels
avoiding the other primes, while the third translate stays intact. -/

@[expose] public section
namespace CoprimeOdd
open Finset
open scoped Pointwise

variable {n p : ℕ} [NeZero n] {A : Finset (ZMod n)}

lemma triangle_count {D : Finset (ZMod n)} (hd : D ⊆ A) {x y : ZMod n}
    (hx : ∀ t ∈ D, t + x ∉ A)
    (hy : ∀ t ∈ D, t + y ∉ A)
    (hz : ∀ t ∈ D, t + (x+y) ∉ A) :
    #A + 2 * #D ≤ n := by
  have h₁ : Disjoint A (D + {x}) := by
    refine disjoint_left.mpr fun t ht ht' => ?_
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp ht'
    rw [mem_singleton.mp hb] at ht
    exact hx a ha ht
  have h₂ : Disjoint (A ∪ (D + {x})) (D + {x+y}) := by
    refine disjoint_left.mpr fun t ht ht' => ?_
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp ht'
    rw [mem_singleton.mp hb] at ht
    rcases mem_union.mp ht with ht|ht
    · exact hz a ha ht
    obtain ⟨c,hc,d,hdd,he⟩ := mem_add.mp ht
    rw [mem_singleton.mp hdd,add_comm x y, ← add_assoc] at he
    exact hy a ha (add_right_cancel he ▸ hd hc)
  have h := card_le_univ (A ∪ (D + {x}) ∪ (D + {x+y}))
  rw [ZMod.card,card_union_of_disjoint h₂,card_union_of_disjoint h₁,
    card_add_singleton,card_add_singleton] at h
  omega

/-- If an ordinary triple avoids the zero class at a given prime, the
loss above the ordinary one-third threshold is bounded by twice the
total mass of the remaining prime divisibility tests. -/
theorem triple_away_upper (hf : Free A) {x y : ZMod n} (hx : x ∈ A) (hy : y ∈ A)
    (hz : x+y ∈ A) (hpx : ¬p ∣ x.val) (hpy : ¬p ∣ y.val) (hpz : ¬p ∣ (x+y).val) :
    3 * #A ≤ n + 2 * ∑ q ∈ n.primeFactors.erase p, n / q := by
  let P := n.primeFactors.erase p
  let H := fun q : ℕ => univ.filter (fun t : ZMod n => q ∣ t.val)
  let D := A \ P.biUnion H
  have hc : #(P.biUnion H) ≤ ∑ q ∈ P, n / q := by
    refine card_biUnion_le.trans (sum_le_sum ?_)
    intro q hq
    obtain ⟨hq,hqn,_⟩ := Nat.mem_primeFactors.mp (mem_erase.mp hq).2
    have : NeZero q := ⟨hq.ne_zero⟩
    rw [← card_cast_fiber hqn 0]
    exact card_le_card (fun t ht => mem_filter.mpr ⟨mem_univ _,by
      rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
      exact (mem_filter.mp ht).2⟩)
  have shift (z : ZMod n) (h : z ∈ A) (h' : ¬p ∣ z.val) (t : ZMod n) (ht : t ∈ D) :
      t+z ∉ A := by
    intro he
    obtain ⟨ht,ht'⟩ := mem_sdiff.mp ht
    obtain ⟨q,hq,hg,hqn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf _ ht _ h he)
    obtain ⟨hqt,hqz⟩ := Nat.dvd_gcd_iff.mp hg
    have hne : q ≠ p := by rintro rfl; contradiction
    exact ht' (mem_biUnion.mpr ⟨q,mem_erase.mpr
      ⟨hne,hq.mem_primeFactors hqn (NeZero.ne n)⟩,mem_filter.mpr ⟨mem_univ _,hqt⟩⟩)
  have ht := triangle_count (show D ⊆ A from sdiff_subset)
    (shift x hx hpx) (shift y hy hpy) (shift _ hz hpz)
  have hu : #D + #(A ∩ P.biUnion H) = #A := card_sdiff_add_card_inter ..
  have hi := (card_le_card (inter_subset_right (s₁ := A))).trans hc
  change 3 * #A ≤ n + 2 * ∑ q ∈ P, n / q
  omega

end CoprimeOdd
