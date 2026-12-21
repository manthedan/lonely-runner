module

public import CoprimeOdd.SmallFive

/-! An ordinary triple in the zero row restricts all rows whose
differences avoid that row. Applying the restriction after saturation
by the period of the difference set pays for Kneser's period term. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five Kneser
open scoped Pointwise

variable {n p : ℕ} [NeZero n] [NeZero p] {A : Finset (ZMod n)}

private lemma three_translates {G : Type} [AddCommGroup G] [DecidableEq G]
    {C T : Finset G} {x y : G}
    (hx : x ∉ C - C) (hy : y ∉ C - C) (hz : x+y ∉ C - C)
    (hc : C ⊆ T) (hcx : C + {x} ⊆ T) (hcz : C + {x+y} ⊆ T) :
    3 * #C ≤ #T := by
  have h (a : G) (ha : a ∉ C - C) : Disjoint C (C + {a}) := by
    refine disjoint_left.mpr fun t ht hh => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp hh
    exact ha (mem_sub.mpr ⟨_,ht,u,hu,by rw [mem_singleton.mp hv,add_sub_cancel_left]⟩)
  have hd : Disjoint (C + {x}) (C + {x+y}) := by
    refine disjoint_left.mpr fun t ht hh => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp ht
    obtain ⟨s,hs,r,hr,he⟩ := mem_add.mp hh
    rw [mem_singleton.mp hv,mem_singleton.mp hr,add_comm x y,← add_assoc] at he
    exact hy (mem_sub.mpr ⟨u,hu,s,hs,by rw [← add_right_cancel he,add_sub_cancel_left]⟩)
  have hu := card_le_card (union_subset hc (union_subset hcx hcz))
  rw [card_union_of_disjoint (disjoint_union_right.mpr ⟨h x hx,h _ hz⟩),
    card_union_of_disjoint hd,card_add_singleton,card_add_singleton] at hu
  omega

private lemma period_gap {r t k : ℕ} (h : ¬3 ∣ t) (hr : r ∣ t) (hk : r ∣ k)
    (hle : 3*k ≤ t) : 3*k + r ≤ t := by
  have hlt : 3*k < t := lt_of_le_of_ne hle (fun e => h ⟨k,e.symm⟩)
  have hd : r ∣ t - 3*k := Nat.dvd_sub hr (dvd_mul_of_dvd_right hk _)
  have := Nat.le_of_dvd (Nat.sub_pos_of_lt hlt) hd
  omega

lemma support_row (hc : n.Coprime 6) (hd : p ∣ n)
    (htr : ∃ x ∈ row hd A 0, ∃ y ∈ row hd A 0, x+y ∈ row hd A 0)
    (i : ZMod p) (hdis : Disjoint (row hd A 0) (row hd A i - row hd A i)) :
    3 * #(row hd A i) ≤ n/p ∧ #(row hd A 0) + 5 * #(row hd A i) ≤ 2 * (n/p) := by
  let f := ZMod.castHom hd (ZMod p)
  let T := fun j => univ.filter fun x => f x = j
  let S := row hd A 0
  let B := row hd A i
  have ht (j) : #(T j) = n/p := card_cast_fiber hd j
  have hs : S ⊆ T 0 := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hdif : B - B ⊆ T 0 := by
    intro z hz
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp hz
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp ha).2,(mem_filter.mp hb).2,sub_self]⟩
  have hu := card_le_card (union_subset hs hdif)
  rw [card_union_of_disjoint hdis,ht] at hu
  change 3 * #B ≤ n/p ∧ #S + 5 * #B ≤ 2 * (n/p)
  change #S + #(B-B) ≤ n/p at hu
  rcases B.eq_empty_or_nonempty with he | hb
  · rw [he,card_empty]
    omega
  let P := period (B-B)
  let C := B+P
  have hp : P ⊆ T 0 := by
    obtain ⟨b,hb⟩ := hb
    have h0 : (0 : ZMod n) ∈ B-B := mem_sub.mpr ⟨b,hb,b,hb,sub_self _⟩
    intro u hu
    exact hdif (by simpa using mem_period.mp hu _ h0)
  have hdv : #P ∣ n/p := by
    rw [← ht 0]
    apply period_dvd
    intro u hu
    exact mem_period.mpr fun v hv => mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hv).2,(mem_filter.mp (hp hu)).2,zero_add]⟩
  have hct : C ⊆ T i := by
    apply add_subset_iff.mpr
    intro b hb u hu
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hb).2,(mem_filter.mp (hp hu)).2,add_zero]⟩
  have hshift (z) (hz : z ∈ S) : C + {z} ⊆ T i := by
    apply add_subset_iff.mpr
    intro c hc' u hu
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp (hct hc')).2,mem_singleton.mp hu,(mem_filter.mp hz).2,
        add_zero]⟩
  have havoid (z) (hz : z ∈ S) : z ∉ C-C := by
    intro hz'
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp hz'
    obtain ⟨c,hc',u,hu,rfl⟩ := mem_add.mp ha
    obtain ⟨d,hd',v,hv,rfl⟩ := mem_add.mp hb
    apply disjoint_left.mp hdis hz
    rw [add_sub_add_comm]
    exact mem_period.mp (period_sub hu hv) _ (mem_sub.mpr ⟨c,hc',d,hd',rfl⟩)
  obtain ⟨x,hx,y,hy,hz⟩ := htr
  have h3 := (three_translates (havoid _ hx) (havoid _ hy) (havoid _ hz)
    hct (hshift _ hx) (hshift _ hz)).trans_eq (ht i)
  have ht3 : ¬3 ∣ n/p := fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
    (h.trans (Nat.div_dvd_of_dvd hd)) (by decide) hc
  have hgap : 3 * #C + #P ≤ n/p := period_gap ht3 hdv (dvd_thickening B (B-B)) h3
  have hk := kneser hb hb.neg
  rw [← sub_eq_add_neg] at hk
  have h₁ : #B ≤ #C := card_le_card (extend B (zero_period (B-B)))
  have h₂ := card_le_card (extend (-B) (zero_period (B-B)))
  rw [card_neg] at h₂
  change #C + #(-B + P) ≤ #(B-B) + #P at hk
  change #B ≤ #(-B + P) at h₂
  omega

/-- At least five nonzero rows suffice to absorb the entire zero row,
provided each of their difference sets misses it. -/
theorem support_third (hc : n.Coprime 6) (hd : p ∣ n) (hp : 6 ≤ p)
    (htr : ∃ x ∈ row hd A 0, ∃ y ∈ row hd A 0, x+y ∈ row hd A 0)
    (hdis : ∀ i : ZMod p, i ≠ 0 → Disjoint (row hd A 0) (row hd A i - row hd A i)) :
    3 * #A ≤ n := by
  let a (i : ZMod p) := #(row hd A i)
  let k := p-1
  have hk : 5 ≤ k := by unfold k; omega
  have h (i) (hi : i ≠ 0) : 3 * a 0 + 3*k*a i ≤ p * (n/p) := by
    obtain ⟨h₁,h₂⟩ := support_row hc hd htr i (hdis i hi)
    change 3 * a i ≤ n/p at h₁
    change a 0 + 5 * a i ≤ 2 * (n/p) at h₂
    obtain ⟨m,hm⟩ := Nat.exists_eq_add_of_le hk
    have he : p = 6+m := by unfold k at hm; omega
    have := Nat.mul_le_mul_left m h₁
    nlinarith [congrArg (· * (n/p)) he,congrArg (· * a i) hm]
  have hs := sum_le_sum (s := univ.erase (0 : ZMod p))
    (fun i hi => h i (mem_erase.mp hi).1)
  rw [sum_add_distrib,sum_const,← mul_sum,sum_const,card_erase_of_mem (mem_univ _),
    card_univ,ZMod.card,smul_eq_mul,smul_eq_mul,Nat.mul_div_cancel' hd] at hs
  have ha : ∑ i, a i = #A := by
    simpa only [a,row,filter_true_of_mem (fun _ _ => mem_univ _)] using
      sum_card_fiberwise_eq_card_filter A univ (ZMod.castHom hd (ZMod p))
  rw [← ha,← add_sum_erase _ _ (mem_univ 0)]
  apply Nat.le_of_mul_le_mul_left _ (show 0 < p-1 by omega)
  unfold k at hs
  convert hs using 1
  ring

omit [NeZero p] [NeZero n] in
lemma upper_of_three_mul (hc : n.Coprime 6) (hle : 3 * #A ≤ n) :
    #A ≤ bound n := by
  rw [bound_of_coprime hc]
  by_cases hp : (secondPrimes n).Nonempty
  · have := third_identity hp
    have := Nat.zero_le (n / (secondPrimes n).min' hp)
    omega
  rw [thirdSize,dite_eq_right hp]
  omega

theorem support_upper (hc : n.Coprime 6) (hd : p ∣ n) (hp : 6 ≤ p)
    (htr : ∃ x ∈ row hd A 0, ∃ y ∈ row hd A 0, x+y ∈ row hd A 0)
    (hdis : ∀ i : ZMod p, i ≠ 0 → Disjoint (row hd A 0) (row hd A i - row hd A i)) :
    #A ≤ bound n :=
  upper_of_three_mul hc (support_third hc hd hp htr hdis)

end CoprimeOdd
