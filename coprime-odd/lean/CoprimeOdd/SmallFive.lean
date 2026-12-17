module

public import CoprimeOdd.SmallRows
public import CoprimeOdd.SmallTriangle

/-! A sharp upper bound at multiples of five when the sum of reciprocals
of the other prime divisors is at most one tenth. -/

@[expose] public section
namespace CoprimeOdd
open Finset Kneser Five
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

namespace Five

lemma sum_period {l : ℕ} [NeZero l] (hd : l ∣ n) (i j : ZMod l)
    (hb : (row hd A i).Nonempty) (hc : (row hd A (i+j)).Nonempty)
    (hj : (row hd A j).Nonempty)
    (hdis : Disjoint (row hd A i + row hd A j) (row hd A (i+j))) :
    let B := row hd A i;
    let J := row hd A j;
    let P := period (B+J);
    #P ∣ n/l ∧ #P ≤ (n/l)/(n/l).minFac ∧
     #(B+P) + #(J+P) + #(row hd A (i+j)) ≤ n/l + #P := by
  let B := row hd A i
  let J := row hd A j
  let C := row hd A (i+j)
  let f := ZMod.castHom hd (ZMod l)
  let T := univ.filter fun x => f x = i+j
  have ht : #T = n/l := card_cast_fiber hd _
  have hd' : B+J ⊆ T := by
    intro x hx
    obtain ⟨a,ha,b,hb',rfl⟩ := mem_add.mp hx
    exact mem_filter.mpr ⟨mem_univ _,by rw [map_add,(mem_filter.mp ha).2,(mem_filter.mp hb').2]⟩
  have hu := card_le_card (union_subset hd' (show C ⊆ T from
    fun _ h => mem_filter.mpr ⟨mem_univ _, (mem_filter.mp h).2⟩))
  rw [card_union_of_disjoint hdis,ht] at hu
  change #(B+J) + #C ≤ n/l at hu
  have hp : #(period (B+J)) ∣ n/l := by
    rw [← ht]
    apply period_dvd
    intro x hx
    obtain ⟨b,hb'⟩ := hb
    obtain ⟨c,hc'⟩ := hj
    have h₁ := mem_filter.mp (hd' (mem_period.mp hx _ (mem_add.mpr ⟨b,hb',c,hc',rfl⟩)))
    have h₂ := mem_filter.mp (hd' (mem_add.mpr ⟨b,hb',c,hc',rfl⟩))
    rw [map_add, h₂.2] at h₁
    exact mem_period.mpr fun y hy => mem_filter.mpr ⟨mem_univ _, by
      rw [map_add,(mem_filter.mp hy).2]
      exact h₁.2⟩
  refine ⟨hp, ?_⟩
  have hlt : #(period (B+J)) < n/l := by
    obtain ⟨b,hb'⟩ := hb
    obtain ⟨c,hc'⟩ := hj
    have h₁ : #(period (B+J)) ≤ #(B+J) := by
      rw [← card_singleton_add (b+c)]
      apply card_le_card
      exact add_subset_iff.mpr fun u hu v hv => (mem_singleton.mp hu).symm ▸
        mem_period.mp hv _ (mem_add.mpr ⟨b,hb',c,hc',rfl⟩)
    have h₂ : 0 < #C := card_pos.mpr hc
    omega
  obtain ⟨m,hm⟩ := hp
  have hm2 : 2 ≤ m := by
    by_contra! hm'
    have h := Nat.mul_le_mul_left #(period (B+J)) (show m ≤ 1 by omega)
    rw [← hm,mul_one] at h
    omega
  have hd'' : m ∣ n/l := by rw [hm]; exact dvd_mul_left _ _
  have hp' : #(period (B+J)) ≤ (n/l) / (n/l).minFac := by
    apply (Nat.le_div_iff_mul_le (Nat.minFac_pos _)).mpr
    exact (Nat.mul_le_mul_left _ (Nat.minFac_le_of_dvd hm2 hd'')).trans_eq hm.symm
  have hk := kneser (show B.Nonempty from hb) (show J.Nonempty from hj)
  refine ⟨hp',?_⟩
  change #(B + period (B+J)) + #(J + period (B+J)) + #C ≤ n/l + #(period (B+J))
  omega

lemma double_period (hd : 5 ∣ n) (i : ZMod 5)
    (hb : (row hd A i).Nonempty) (hc : (row hd A (i+i)).Nonempty)
    (hdis : Disjoint (row hd A i + row hd A i) (row hd A (i+i))) :
    let B := row hd A i;
    let P := period (B+B);
    #P ∣ n/5 ∧ #P ≤ (n/5)/(n/5).minFac ∧
    2 * #(B+P) + #(row hd A (i+i)) ≤ n/5 + #P := by
  simpa only [two_mul] using sum_period hd i i hb hc hb hdis

lemma double_bound (hd : 5 ∣ n) (i : ZMod 5)
    (hb : (row hd A i).Nonempty) (hc : (row hd A (i+i)).Nonempty)
    (hdis : Disjoint (row hd A i + row hd A i) (row hd A (i+i))) :
    2 * #(row hd A i) + #(row hd A (i+i)) ≤ n/5 + (n/5) / (n/5).minFac := by
  obtain ⟨_,hu,hk⟩ := double_period hd i hb hc hdis
  have h₁ := card_le_card (extend (row hd A i) (zero_period (row hd A i + row hd A i)))
  omega

omit [NeZero n] in
lemma row_symm {l : ℕ} (hd : l ∣ n) (hs : Symmetric A) (i : ZMod l) :
    #(row hd A (-i)) = #(row hd A i) := by
  suffices row hd A (-i) = -(row hd A i) by rw [this,card_neg]
  ext x
  rw [mem_neg,row,mem_filter]
  constructor
  · rintro ⟨hx,he⟩
    exact ⟨-x,mem_filter.mpr ⟨hs _ hx,by rw [map_neg,he,neg_neg]⟩,neg_neg _⟩
  · rintro ⟨y,hy,rfl⟩
    exact ⟨hs _ (mem_filter.mp hy).1, by rw [map_neg,(mem_filter.mp hy).2]⟩

omit [NeZero n] in
lemma decompose (hd : 5 ∣ n) (hs : Symmetric A) :
    #A = #(row hd A 0) + 2 * #(row hd A 1) + 2 * #(row hd A 2) := by
  have hh := sum_card_fiberwise_eq_card_filter A univ (ZMod.castHom hd (ZMod 5))
  rw [filter_true_of_mem (fun _ _ => mem_univ _),
    show (univ : Finset (ZMod 5)) = {0,1,-1,2,-2} by decide,
    sum_insert (by decide),sum_insert (by decide),sum_insert (by decide),
    sum_insert (by decide),sum_singleton] at hh
  change #(row hd A 0) + (#(row hd A 1) + (#(row hd A (-1)) +
    (#(row hd A 2) + #(row hd A (-2))))) = #A at hh
  rw [row_symm hd hs,row_symm hd hs] at hh
  omega

end Five

end CoprimeOdd
