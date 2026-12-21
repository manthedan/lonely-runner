module

public import CoprimeOdd.ExtraCover

/-! For n = 1 mod 3, multiplying the open middle third by three
gives exactly the positive representatives congruent to two.
Omit these sizes and the complementary pair p, n-p. -/

@[expose] public section
namespace CoprimeOdd.TypeThree
open Finset

variable {n p : ℕ} [NeZero n]

def omitted (n p : ℕ) [NeZero n] : Finset (ZMod n) :=
  univ.filter fun x => x.val % 3 = 2 ∨ x.val = p ∨ x.val = n-p

lemma symmetric (hn : n % 3 = 1) (hp : 0 < p) (hl : p < n) :
    Symmetric (omitted n p) ∧ 0 ∉ omitted n p := by
  have hz : 0 ∉ omitted n p := by simp [omitted]; omega
  refine ⟨?_,hz⟩
  intro x hx
  have : NeZero x := ⟨by rintro rfl; contradiction⟩
  have h := (mem_filter.mp hx).2
  refine mem_filter.mpr ⟨mem_univ _,?_⟩
  rw [ZMod.val_neg_of_ne_zero]
  have := x.val_lt
  omega

lemma size (hn : n % 3 = 1) (hp : p % 3 = 1) (hl : 2*p < n) :
    n/3 + 2 ≤ #(omitted n p) := by
  let S := (range (n/3)).image fun i => (3*i+2 : ℕ)
  have hs (a : ℕ) (ha : a ∈ S) : a % 3 = 2 ∧ a < n := by
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ha
    rw [mem_range] at hi
    omega
  have hc : #S = n/3 := by
    unfold S
    rw [card_image_of_injective _ (by intro i j h; dsimp at h; omega),card_range]
  have hm : p ∉ S := fun h => by have := hs _ h; omega
  have hm' : n-p ∉ insert p S := by
    rw [mem_insert]
    rintro (h|h)
    · omega
    · have := hs _ h; omega
  rw [← hc,show #S + 2 = #(insert (n-p) (insert p S)) by
    rw [card_insert_of_notMem hm',card_insert_of_notMem hm]]
  have hv (x : ℕ) (hx : x ∈ insert (n-p) (insert p S)) :
      x < n ∧ (x % 3 = 2 ∨ x = p ∨ x = n-p) := by
    simp only [mem_insert] at hx
    rcases hx with rfl|rfl|h
    · omega
    · omega
    · have := hs _ h; omega
  refine card_le_card_of_injOn (fun a : ℕ => (a : ZMod n)) ?_ ?_
  · intro a ha
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [ZMod.val_natCast_of_lt (hv a ha).1]
    exact (hv a ha).2
  · intro a ha b hb hab
    simpa only [ZMod.val_natCast_of_lt (hv a ha).1,ZMod.val_natCast_of_lt (hv b hb).1]
      using congrArg ZMod.val hab

omit [NeZero n] in
private lemma pair {x y : ℕ} (hn : n % 3 = 1) (hp : p % 3 = 1)
    (hd : p ∣ n) (hx : x % 3 = 2) (hxn : ¬p ∣ x)
    (hy : y % 3 = 2 ∨ y = p)
    (hxy : (x+y) % 3 = 2 ∨ x+y = p ∨ x+y = n-p) :
    x+y = p ∧ y % 3 = 2 := by
  have hne : x+2*p ≠ n := fun h => hxn
    ((Nat.dvd_add_left (dvd_mul_left p 2)).mp (h.symm ▸ hd))
  omega

lemma parts (hn : n % 3 = 1) (hp : p % 3 = 1) (ho : Odd p) (hd : p ∣ n)
    {s : Multiset ℕ} (ht : s.sum = n) (hpos : ∀ i ∈ s, 0 < i)
    (hc : 3 ≤ s.card) (hv : Avoids (omitted n p) s) :
    (∀ i ∈ s, p ∣ i) ∨ n-p ∈ s := by
  by_cases hl : n-p ∈ s
  · exact .inr hl
  left
  intro x hx
  by_contra hxn
  obtain ⟨t,rfl⟩ := Multiset.exists_cons_of_mem hx
  rw [Multiset.card_cons] at hc
  obtain ⟨y,hy⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < t.card by omega)
  obtain ⟨u,rfl⟩ := Multiset.exists_cons_of_mem hy
  rw [Multiset.card_cons] at hc
  obtain ⟨z,hz⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < u.card by omega)
  obtain ⟨v,rfl⟩ := Multiset.exists_cons_of_mem hz
  let s := x ::ₘ y ::ₘ z ::ₘ v
  have h1 := hpos x (by simp)
  have h2 := hpos y (by simp)
  have h3 := hpos z (by simp)
  simp only [Multiset.sum_cons] at ht
  have h (a : Multiset ℕ) (ha : a ≤ s) (h1 : 0 < a.sum) (h2 : a.sum < n) :
      a.sum % 3 = 2 ∨ a.sum = p ∨ a.sum = n-p := by
    have hh := (mem_filter.mp (hv a ha h1 h2)).2
    rwa [ZMod.val_natCast_of_lt h2] at hh
  have single (a : ℕ) (ha : a ∈ s) (hlt : a < n) : a % 3 = 2 ∨ a = p := by
    have hh := h {a} (Multiset.singleton_le.mpr ha) (by simpa using hpos _ ha) (by simpa)
    rw [Multiset.sum_singleton] at hh
    exact hh.imp_right fun h => h.resolve_right (fun e => hl (e ▸ ha))
  have hx' := single x (by simp [s]) (by omega)
  have hy' := single y (by simp [s]) (by omega)
  have hz' := single z (by simp [s]) (by omega)
  have hxy := h {x,y} (Multiset.cons_le_cons _ (Multiset.singleton_le.mpr (by simp)))
    (by simp; omega) (by simp; omega)
  have hxz := h {x,z} (Multiset.cons_le_cons _ (Multiset.singleton_le.mpr (by simp)))
    (by simp; omega) (by simp; omega)
  have hyz := h {y,z} (le_trans (Multiset.cons_le_cons _ (Multiset.singleton_le.mpr
    (by simp))) (Multiset.le_cons_self _ _)) (by simp; omega) (by simp; omega)
  simp only [Multiset.sum_pair] at hxy hxz hyz
  have hr := hx'.resolve_right (fun he => hxn (dvd_of_eq he.symm))
  have := pair hn hp hd hr hxn hy' hxy
  have := pair hn hp hd hr hxn hz' hxz
  rw [Nat.odd_iff] at ho
  omega

end CoprimeOdd.TypeThree

namespace CoprimeOdd
open Equiv

theorem type_three_upper {n p : ℕ} (hn : n % 3 = 1) (ho : Odd n)
    (hp : p % 3 = 1) (hd : p ∣ n) (hlt : 2*p < n)
    (hb : ∃ P : Subgroup (alternatingGroup (Fin n)), P ≠ ⊤ ∧ ∀ σ : alternatingGroup (Fin n),
      (let s := (σ : Perm (Fin n)).partition.parts
       (∀ i ∈ s, p ∣ i) ∨ (∀ i ∈ s, n / p ∣ i) ∨ n-p ∈ s) →
        ∃ g : alternatingGroup (Fin n), g * σ * g⁻¹ ∈ P) :
    gamma n ≤ (n-1)/3 := by
  have : NeZero n := ⟨ho.pos.ne'⟩
  obtain ⟨hs,hz⟩ := TypeThree.symmetric hn (show 0 < p by omega) (by omega)
  obtain ⟨P,hP,hc⟩ := hb
  have hcard := TypeThree.size hn hp hlt
  have hop : Odd p := Odd.of_dvd_nat ho hd
  suffices 2 * gamma n + (TypeThree.omitted n p).card ≤ n + 1 by omega
  refine cover_omitting ho (by omega) hs hz hP ?_
  intro σ hv
  apply hc
  let t := (σ : Perm (Fin n)).partition
  by_cases ht : t.parts = {n}
  · left
    change ∀ i ∈ t.parts, p ∣ i
    simpa [ht]
  rcases TypeThree.parts hn hp hop hd (t.parts_sum.trans (Fintype.card_fin _))
    (fun _ hi => t.parts_pos hi) (many_parts ho σ ht) hv with h|h
  · exact .inl h
  · exact .inr (.inr h)

end CoprimeOdd
