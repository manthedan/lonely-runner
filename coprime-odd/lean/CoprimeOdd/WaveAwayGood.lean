module

public import CoprimeOdd.WaveAwayCoset
public import CoprimeOdd.WaveSmallTriangle

/-! A triple supported at exactly one of two primes. The three
translates give disjoint packings in every nonzero row. Removing at
most half the number of holes restores full difference avoidance.
A coset count bounds the period of the restored differences. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five Kneser Away
open scoped Pointwise

variable {n p q : ℕ} [NeZero n] [NeZero p] {A : Finset (ZMod n)}

theorem good_row (hc : n.Coprime 6) (hd : p ∣ n) (hq : q.Prime) (hq7 : 7 ≤ q)
    (hqn : q ∣ n) (hprime : TwoBlocks A p q)
    {x y : ZMod n} (hx : x ∈ row hd A 0) (hy : y ∈ row hd A 0) (hz : x+y ∈ row hd A 0)
    (fx : ¬q ∣ x.val) (fy : ¬q ∣ y.val) (fz : ¬q ∣ (x+y).val)
    (i : ZMod p) (hi : i ≠ 0) :
    3 * #(row hd A i) ≤ n/p ∧
    3 * #(row hd A 0) + 36 * #(row hd A i) ≤ 13 * (n/p) := by
  let f := (ZMod.castHom hqn (ZMod q)).toAddMonoidHom
  let g := ZMod.castHom hd (ZMod p)
  let T := univ.filter fun z => g z = i
  let T₀ := univ.filter fun z => g z = 0
  let B := row hd A i
  let S := row hd A 0
  have ht : #T = n/p := card_cast_fiber hd i
  have ht₀ : #T₀ = n/p := card_cast_fiber hd 0
  have hb : B ⊆ T := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hs : S ⊆ T₀ := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hzero (a : ZMod n) : f a = 0 ↔ q ∣ a.val := by
    change ZMod.castHom hqn (ZMod q) a = 0 ↔ _
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
  have hf₁ := (hzero _).not.mpr fx
  have hf₂ := (hzero _).not.mpr fy
  have hf₃ := (hzero _).not.mpr fz
  have test {a b : ZMod n} (ha : a ∈ B) (hb : b ∈ B) (h : a-b ∈ S) :
      f (a-b) = 0 ∧ f b = 0 := by
    obtain ⟨hu,hv⟩ := SmallCycle.obstruction hd hqn hprime hi hb (mem_filter.mp h).1
      (by rw [add_sub_cancel]; exact (mem_filter.mp ha).1)
    exact ⟨hv,hu⟩
  have avoid {a : ZMod n} (ha : a ∈ S) (ha' : f a ≠ 0) : a ∉ B-B := by
    intro h
    obtain ⟨b,hb,c,hc,rfl⟩ := mem_sub.mp h
    exact ha' (test hb hc ha).1
  have ax := avoid hx hf₁
  have ay := avoid hy hf₂
  have az := avoid hz hf₃
  have hT (z : ZMod n) (hz' : z ∈ T) (a : ZMod n)
      (ha : a = x ∨ a = y ∨ a = x+y ∨ a = -x ∨ a = -y ∨ a = -(x+y)) : z+a ∈ T := by
    have gx : g x = 0 := (mem_filter.mp hx).2
    have gy : g y = 0 := (mem_filter.mp hy).2
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [map_add,(mem_filter.mp hz').2]
    rcases ha with rfl|rfl|rfl|rfl|rfl|rfl <;> simp [gx,gy]
  have : Fact q.Prime := ⟨hq⟩
  have h₂ (a : ZMod q) (ha : a ≠ 0) : a ≠ -a := by
    intro he
    have hh : (2 : ZMod q) * a = 0 := by rw [two_mul,← sub_neg_eq_add,sub_eq_zero]; exact he
    have hn : (2 : ZMod q) ≠ 0 := by
      exact_mod_cast (show (↑(2:ℕ) : ZMod q) ≠ 0 by
        rw [Ne,ZMod.natCast_eq_zero_iff]; exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega))
    exact mul_ne_zero hn ha hh
  have h₃ (a : ZMod q) (ha : a ≠ 0) : a+a+a ≠ 0 := by
    have hn : (3 : ZMod q) ≠ 0 := by
      exact_mod_cast (show (↑(3:ℕ) : ZMod q) ≠ 0 by
        rw [Ne,ZMod.natCast_eq_zero_iff]; exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega))
    rw [show a+a+a = 3*a by ring]
    exact mul_ne_zero hn ha
  obtain ⟨v,hv,hsmall,_⟩ := find_shift f h₂ h₃ (fun _ h => hb h) hT ax ay az hf₁ hf₂ hf₃
  let C := B \ loss B f v
  have hcb : C ⊆ B := sdiff_subset
  have hl : B \ C ⊆ loss B f v := fun b h => by
    obtain ⟨hb,hb'⟩ := mem_sdiff.mp h
    by_contra hn
    exact hb' (mem_sdiff.mpr ⟨hb,hn⟩)
  have hsize : 3 * #B + 2 * #(B \ C) ≤ #T := by have := card_le_card hl; omega
  have hdis : Disjoint S (C-C) := by
    refine disjoint_left.mpr fun a ha h => ?_
    obtain ⟨b,hb',c,hc',rfl⟩ := mem_sub.mp h
    have hbv (b : ZMod n) (hm : b ∈ C) (hfb : f b = 0) : b+v ∈ B := by
      by_contra hn
      exact (mem_sdiff.mp hm).2 (mem_filter.mpr ⟨mem_filter.mpr ⟨hcb hm,hn⟩,hfb⟩)
    obtain ⟨he,hc₀⟩ := test (hcb hb') (hcb hc') ha
    rw [map_sub,hc₀,sub_zero] at he
    have h := (test (hbv b hb' he) (hbv c hc' hc₀) (by simpa using ha)).2
    exact hv (by simpa [hc₀] using h)
  change 3 * #B ≤ n/p ∧ 3 * #S + 36 * #B ≤ 13 * (n/p)
  have hst := card_le_card hs
  have hcount := card_sdiff_add_card_eq_card hcb
  rcases C.eq_empty_or_nonempty with he|hne
  · have := card_eq_zero.mpr he
    omega
  have hdiff : C-C ⊆ T₀ := by
    intro z h
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp h
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp (hcb ha)).2,(mem_filter.mp (hcb hb)).2,sub_self]⟩
  have hP (a : ZMod n) (ha : a ∈ T) (u) (hu : u ∈ period (C-C)) : a+u ∈ T := by
    obtain ⟨c,hc'⟩ := hne
    have h₀ : (0 : ZMod n) ∈ C-C := mem_sub.mpr ⟨c,hc',c,hc',sub_self _⟩
    have hu' := hdiff (show u ∈ C-C by simpa using mem_period.mp hu _ h₀)
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp ha).2,(mem_filter.mp hu').2,add_zero]⟩
  have hB : B ∪ (B+{x}) ∪ (B+{x+y}) ⊆ T := by
    intro a ha
    rcases mem_union.mp ha with h|h
    · rcases mem_union.mp h with h|h
      · exact hb h
      obtain ⟨b,hb',r,hr,rfl⟩ := mem_add.mp h
      exact hT b (hb hb') _ (.inl (mem_singleton.mp hr))
    obtain ⟨b,hb',r,hr,rfl⟩ := mem_add.mp h
    exact hT b (hb hb') _ (.inr (.inr (.inl (mem_singleton.mp hr))))
  have ht3 : ¬3 ∣ #T := by
    rw [ht]
    exact fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
      (h.trans (Nat.div_dvd_of_dvd hd)) (by decide) hc
  have hper := small_period f hq7 hf₁ hf₂ hf₃
    (fun _ hb hn => (mem_filter.mp (hl (mem_sdiff.mpr ⟨hb,hn⟩))).2) hsize ht3 hP hB ax ay az hcb
  have hk := kneser hne hne.neg
  rw [← sub_eq_add_neg] at hk
  have h₁ := card_le_card (extend C (zero_period (C-C)))
  have h₂' := card_le_card (extend (-C) (zero_period (C-C)))
  rw [card_neg] at h₂'
  have hu := card_le_card (union_subset hs hdiff)
  rw [card_union_of_disjoint hdis] at hu
  omega

end CoprimeOdd
