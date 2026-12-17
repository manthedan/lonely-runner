module

public import CoprimeOdd.WaveThirdsUniform
public import CoprimeOdd.WaveThirdsFiveBounds
public import CoprimeOdd.WaveThirdsExtra
public import CoprimeOdd.ThirdsFifteen

/-! The double-hit test at multiples of fifteen. If deletion leaves a
proper difference set with a period larger than a seventh of the zero
row, only indices three and five are possible. Restore the missing
labels by counting one or two extra cosets of differences. -/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

theorem fifteen_budget_upper (hd : 15 ∣ n) (ha : 100*#(doubleHits n) ≤ 8*n)
    (hbgt : 5*budget n ≤ 3*(n/3)) (hs : Symmetric A) (hf : Free A) :
    #A ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  have h3 : 3 ∣ n := by omega
  have hfit : 5*bound n = 7*(n/3) := by rw [bound,ite_eq_right he,ite_eq_left hd]; omega
  obtain ⟨S,B,C,T,hcard,hT,hS,hD,hadd,hs',hb,hc,hcb⟩ := rows h3 hs
  let U := B \ doubleHits n
  let D := U-U
  have hU : U ⊆ B := sdiff_subset
  have hd' : D ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨u,hU hu,v,hU hv,rfl⟩)
  have hk : 100*#B ≤ 100*#U + 8*(n/3) := by
    have := uniform_count h3 (i := 1) (S := B) (fun x hx => (hb x hx).2)
    have : #U + #(B ∩ doubleHits n) = #B := card_sdiff_add_card_inter ..
    omega
  rw [hcard]
  rcases disjoint_or_nonempty_inter (S \ doubleHits n) D with h|⟨z,hz⟩
  swap
  · exact occupied_difference h3 ho hf hs' hb hT hS hD (mem_inter.mp hz).1 (mem_inter.mp hz).2
  have htrim : 100*#(S ∩ D) ≤ 8*(n/3) := by
    have hsub : S ∩ D ⊆ S ∩ doubleHits n := by
      intro z hz
      obtain ⟨hz,hz'⟩ := mem_inter.mp hz
      exact mem_inter.mpr ⟨hz,by
        by_contra hn
        exact disjoint_left.mp h (mem_sdiff.mpr ⟨hz,hn⟩) hz'⟩
    have := card_le_card hsub
    have := uniform_count h3 (S := S) (i := 0) (fun x hx => (hs' x hx).2)
    omega
  have h₁ := card_le_card (union_subset hS hd')
  have h₂ := card_union_add_card_inter S D
  rcases U.eq_empty_or_nonempty with h0|hu
  · have := card_eq_zero.mpr h0
    have := card_le_card hS
    omega
  by_cases hfull : #D < #T
  swap
  · obtain ⟨u,hu⟩ := hu
    have hu' := pure_translate h3 ho hf hb hc hcb hu
    split at hu'
    · omega
    · have hm : 5 ≤ (n/3).minFac := by
        have hmp := Nat.minFac_prime (show n/3 ≠ 1 by have := NeZero.pos n; omega)
        have hm := Nat.minFac_dvd (n/3)
        have := hmp.two_le
        have := hmp.eq_two_or_odd
        have := Nat.minFac_eq_two_iff (n/3)
        by_contra! hlt
        rw [show (n/3).minFac = 3 by omega] at hm
        omega
      have h := Nat.div_le_div_left (a := n/3) hm (by decide)
      omega
  by_cases hh : #D + n/21 < 2*#U
  swap
  · omega
  rcases index_cases ho h3 hu hT hadd hd' hfull hh with h9|h15
  · have h9' : 9 ∣ n := ⟨_,h9.symm⟩
    have := extra_nine h9' h3 hf hs' hb hT hS hD hu hU hk htrim hbgt
      (period_three h9' hu (hfull.trans_eq hT) h9)
    omega
  have := extra_fifteen hd h3 hf hs' hb hT hS hD hu hU hk htrim hbgt h15
  omega

theorem thirds_all_four_upper (hd : 3 ∣ n) (hc : #(n.primeFactors.erase 3) ≤ 4)
    (hs : Symmetric A) (hf : Free A) : #A ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  by_cases h5 : 5 ∣ n
  swap
  · exact thirds_four_upper hd h5 hc hs hf
  rcases lt_or_eq_of_le hc with h|h
  · exact thirds_all_three_upper hd (by omega) hs hf
  obtain ⟨ha,hb⟩ := five_four_bound (by rw [Nat.odd_iff]; omega) hd h5 h
  exact fifteen_budget_upper (by omega) (by omega) (by omega) hs hf

end CoprimeOdd
