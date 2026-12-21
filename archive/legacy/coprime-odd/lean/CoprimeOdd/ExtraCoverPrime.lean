module

public import CoprimeOdd.ExtraCover
public import CoprimeOdd.ExtraCoverAffine

/-! # Prime degrees

For n = 6t+1 we omit the pairs {x,n-x} with x = 1,4,...,3t-2, and
also {3t,3t+1}. The only remaining partition into three parts has
lengths 1,3t,3t. Merging parts rules out every longer partition.
-/

public section
namespace CoprimeOdd

open Finset Equiv

theorem split_three {s : Multiset ℕ} (hc : 3 ≤ s.card) :
    ∃ x y z t, s = x ::ₘ y ::ₘ z ::ₘ t := by
  obtain ⟨x,hx⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < s.card by omega)
  obtain ⟨t,rfl⟩ := Multiset.exists_cons_of_mem hx
  rw [Multiset.card_cons] at hc
  obtain ⟨y,hy⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < t.card by omega)
  obtain ⟨u,rfl⟩ := Multiset.exists_cons_of_mem hy
  rw [Multiset.card_cons] at hc
  obtain ⟨z,hz⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < u.card by omega)
  obtain ⟨v,rfl⟩ := Multiset.exists_cons_of_mem hz
  exact ⟨x,y,z,v,rfl⟩

private lemma affine_parts {n : ℕ} [NeZero n] {s : Multiset ℕ}
    (hs : s.sum = n) (hp : ∀ i ∈ s, 0 < i) (hc : 3 ≤ s.card)
    {A : Finset (ZMod n)} (hv : Avoids A s)
    (h : ∀ x y z : ℕ, 0 < x → 0 < y → 0 < z → x+y+z = n →
      (x : ZMod n) ∈ A → (y : ZMod n) ∈ A → (z : ZMod n) ∈ A →
        (x = 1 ∧ y = n/2 ∧ z = n/2) ∨ (x = n/2 ∧ y = 1 ∧ z = n/2) ∨
        (x = n/2 ∧ y = n/2 ∧ z = 1)) :
    s = {1,n/2,n/2} := by
  obtain ⟨x,y,z,t,rfl⟩ := split_three hc
  simp only [Multiset.sum_cons] at hs
  have hx := hp x (by simp)
  have hy := hp y (by simp)
  have hz := hp z (by simp)
  have hx' : (x : ZMod n) ∈ A := by
    simpa using hv {x} (Multiset.singleton_le.mpr (by simp)) (by simpa) (by simp; omega)
  have hy' : (y : ZMod n) ∈ A := by
    simpa using hv {y} (Multiset.singleton_le.mpr (by simp)) (by simpa) (by simp; omega)
  have hzt : ((z+t.sum : ℕ) : ZMod n) ∈ A := by
    simpa using hv (z ::ₘ t) (Multiset.le_cons_self _ _ |>.trans (Multiset.le_cons_self _ _))
      (by simp; omega) (by simp; omega)
  have hh := h x y (z+t.sum) hx hy (by omega) (by omega) hx' hy' hzt
  by_cases ht : t = 0
  · subst t
    simp only [Multiset.sum_zero,add_zero] at hh
    rcases hh with ⟨rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl⟩
    · rfl
    · exact Multiset.cons_swap ..
    · rw [Multiset.cons_swap (n/2) 1,Multiset.cons_swap (n/2) 1]; rfl
  have ht' : 0 < t.sum := by
    obtain ⟨u,hu⟩ := Multiset.exists_mem_of_ne_zero ht
    have hu' := hp u (by simp [hu])
    obtain ⟨v,rfl⟩ := Multiset.exists_cons_of_mem hu
    rw [Multiset.sum_cons]; omega
  have hxy : ((x+y : ℕ) : ZMod n) ∈ A := by
    simpa using hv {x,y} (Multiset.cons_le_cons _ (Multiset.singleton_le.mpr (by simp)))
      (by simp; omega) (by simp; omega)
  have hz' : (z : ZMod n) ∈ A := by
    simpa using hv {z} (Multiset.singleton_le.mpr (by simp)) (by simpa) (by simp; omega)
  have hts := hv t (Multiset.le_cons_self _ _ |>.trans (Multiset.le_cons_self _ _) |>.trans
    (Multiset.le_cons_self _ _)) ht' (by omega)
  have := h (x+y) z t.sum (by omega) hz ht' (by omega) hxy hz' hts
  omega

private def primeSizes (n : ℕ) [NeZero n] : Finset (ZMod n) :=
  univ.filter fun x => (x.val ≤ n/2 ∧ x.val % 3 = 1) ∨
    (x.val > n/2 ∧ x.val % 3 = 0) ∨ x.val = n/2 ∨ x.val = n/2 + 1

private lemma primeSizes_card {n : ℕ} [NeZero n] (hn : n % 6 = 1) (hn' : 1 < n) :
    n/3 + 2 ≤ (primeSizes n).card := by
  let f (i : ℕ) := ((if i = n/6 then n/2 else 3*i+1 : ℕ) : ZMod n)
  let S := (range (n/6+1)).image f
  have hv (i : ℕ) (hi : i ∈ range (n/6+1)) :
      (f i).val = if i = n/6 then n/2 else 3*i+1 := by
    apply ZMod.val_natCast_of_lt
    rw [mem_range] at hi
    split <;> omega
  have hc : S.card = n/6 + 1 := by
    rw [show S = _ from rfl, card_image_of_injOn,card_range]
    intro i hi j hj he
    have heq := congrArg ZMod.val he
    rw [hv i hi,hv j hj] at heq
    have h1 := mem_range.mp hi
    have h2 := mem_range.mp hj
    split at heq <;> split at heq <;> omega
  have hl (x : ZMod n) (hx : x ∈ S) : x.val ≤ n/2 ∧ (x.val % 3 = 1 ∨ x.val = n/2) := by
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    rw [hv _ hi]
    rw [mem_range] at hi
    split <;> omega
  have hr (x : ZMod n) (hx : x ∈ S) : (-x).val = n - x.val := by
    have hh := hl _ hx
    have : NeZero x := ⟨fun h => by rw [h,ZMod.val_zero] at hh; omega⟩
    exact ZMod.val_neg_of_ne_zero _
  have hd : Disjoint S (S.image Neg.neg) := by
    apply disjoint_left.mpr
    intro x hx hy
    obtain ⟨y,hys,rfl⟩ := mem_image.mp hy
    have hh := hl _ hx
    rw [hr _ hys] at hh
    have := hl _ hys
    omega
  have hsub : S ∪ S.image Neg.neg ⊆ primeSizes n := by
    intro x hx
    rw [primeSizes,mem_filter,and_iff_right (mem_univ _)]
    rcases mem_union.mp hx with hx|hx
    · have := hl _ hx; omega
    · obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
      rw [hr _ hy]
      have := hl _ hy
      omega
  have hle := card_le_card hsub
  rw [card_union_of_disjoint hd,card_image_of_injective _ neg_injective,hc] at hle
  omega

set_option maxHeartbeats 800000 in
private lemma primeSizes_parts {n : ℕ} [NeZero n] (hn : n % 6 = 1)
    {s : Multiset ℕ} (hs : s.sum = n) (hp : ∀ i ∈ s, 0 < i) (hc : 3 ≤ s.card)
    (hv : Avoids (primeSizes n) s) : s = {1,n/2,n/2} := by
  refine affine_parts hs hp hc hv ?_
  intro x y z hx hy hz ht h1 h2 h3
  simp only [primeSizes,mem_filter,mem_univ,true_and,
    ZMod.val_natCast_of_lt (by omega : x < n),ZMod.val_natCast_of_lt (by omega : y < n),
    ZMod.val_natCast_of_lt (by omega : z < n)] at h1 h2 h3
  omega

theorem prime_cover_upper {n : ℕ} (hn : 5 ≤ n) (ho : Odd n) (hp : n.Prime) :
    gamma n ≤ coverSize n := by
  have : NeZero n := ⟨hp.ne_zero⟩
  obtain ⟨P,hP,hc⟩ := alt_affine hp hn ho
  have h3 : ¬3 ∣ n := fun hd => (hp.eq_one_or_self_of_dvd _ hd).elim (by omega) (by omega)
  have h15 : ¬15 ∣ n := by omega
  have h9 : ¬9 ∣ n := by omega
  simp only [coverSize,h15,h9,h3,↓reduceIte]
  split
  · have h2 : ¬2 ∣ n := by rw [Nat.odd_iff] at ho; omega
    have hcop : n.Coprime 6 := by
      rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
      exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
        (Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm⟩
    obtain ⟨A,hA,hf,ha⟩ := ordinary_lower hcop
    have hz : 0 ∉ A := fun h => hf 0 h 0 h (by simpa)
    rw [bound_of_coprime hcop] at ha
    suffices 2 * gamma n + A.card ≤ n + 1 by omega
    refine cover_omitting ho (by omega) hA hz hP ?_
    intro σ hv
    apply hc
    left
    by_contra he
    let s := (σ : Perm (Fin n)).partition
    obtain ⟨x,y,hx,hy,hxy,h₁,h₂,h₃⟩ := parts_triple
      (s.parts_sum.trans (Fintype.card_fin _)) (fun _ hi => s.parts_pos hi) (many_parts ho σ he)
    have hx' : (x : ZMod n) ∈ A := by simpa using hv _ h₁ (by simpa) (by simp; omega)
    have hy' : (y : ZMod n) ∈ A := by simpa using hv _ h₂ (by simpa) (by simp; omega)
    apply hf _ hx' _ hy'
    simpa using hv _ h₃ (by simp; omega) (by simpa)
  · rename_i h
    have hn' : n % 6 = 1 := by
      have h2 : n % 3 ≠ 2 := fun he => h ⟨n,mem_filter.mpr
        ⟨hp.mem_primeFactors dvd_rfl hp.ne_zero,he⟩⟩
      rw [Nat.odd_iff] at ho
      omega
    have hz : 0 ∉ primeSizes n := by
      simp only [primeSizes,mem_filter,mem_univ,true_and,ZMod.val_zero]
      omega
    have hs : Symmetric (primeSizes n) := by
      intro x hx
      have : NeZero x := ⟨fun he => hz (he ▸ hx)⟩
      have hl := x.val_lt
      have hpos := ZMod.val_pos.mpr (NeZero.ne x)
      simp only [primeSizes,mem_filter,mem_univ,true_and,ZMod.val_neg_of_ne_zero] at hx ⊢
      omega
    have hcard := primeSizes_card hn' (by omega)
    suffices 2 * gamma n + (primeSizes n).card ≤ n + 1 by omega
    refine cover_omitting ho (by omega) hs hz hP ?_
    intro σ hv
    apply hc
    by_cases h : (σ : Perm (Fin n)).partition.parts = {n}
    · exact .inl h
    let s := (σ : Perm (Fin n)).partition
    exact .inr (primeSizes_parts hn' (s.parts_sum.trans (Fintype.card_fin _))
      (fun _ hi => s.parts_pos hi) (many_parts ho σ h) hv)

end CoprimeOdd
