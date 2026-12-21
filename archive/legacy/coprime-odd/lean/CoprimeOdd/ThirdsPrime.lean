module

public import CoprimeOdd.ExtraCover

/-!
# Three times a prime

The omitted sizes are the nonzero multiples of three, q and 2q, and
the pair a, 3q-a with a the least positive residue of q modulo three.
In the absence of a cycle of length 2q, a cycle of length a would
force all remaining lengths to be divisible by three, which their
sum excludes. A cycle of length q forces all other lengths to be q.
-/

@[expose] public section
namespace CoprimeOdd
open Finset Equiv

namespace ThreePrime
variable {q a : ℕ}

def Size (q a k : ℕ) : Prop :=
  3 ∣ k ∨ k = q ∨ k = 2*q ∨ k = a ∨ k = 3*q-a

lemma size_cases (hl : 7 ≤ q) (ha : 0 < a) (hr : q % 3 = a)
    {x y : ℕ} (hx : Size q a x) (hy : Size q a y) (hxy : Size q a (x+y))
    (hp : 0 < y) (hu : x+y < 3*q)
    (hx' : x ≠ 2*q) (hy' : y ≠ 2*q) (h3 : ¬3 ∣ x) :
    (x = a ∧ 3 ∣ y) ∨ (x = q ∧ y = q) := by
  unfold Size at *
  omega

lemma parts_cases (hl : 7 ≤ q) (ha : 0 < a) (hr : q % 3 = a)
    {s : Multiset ℕ} (hn : s.sum = 3*q) (hc : 3 ≤ s.card)
    (hp : ∀ x ∈ s, 0 < x)
    (hs : ∀ u ≤ s, 0 < u.sum → u.sum < 3*q → Size q a u.sum) :
    (∀ i ∈ s, q ∣ i) ∨ (∀ i ∈ s, 3 ∣ i) ∨ 3*q-q ∈ s := by
  by_cases ht : 2*q ∈ s
  · exact .inr (.inr ((show 2*q = 3*q-q by omega) ▸ ht))
  by_cases h3 : ∀ i ∈ s, 3 ∣ i
  · exact .inr (.inl h3)
  push Not at h3
  obtain ⟨x,hx,hx3⟩ := h3
  obtain ⟨t,he⟩ := Multiset.exists_cons_of_mem hx
  have hcard : 2 ≤ t.card := by rw [he, Multiset.card_cons] at hc; omega
  have pairs (y : ℕ) (hy : y ∈ t) : (x = a ∧ 3 ∣ y) ∨ (x = q ∧ y = q) := by
    have hy' : y ∈ s := by rw [he]; simp [hy]
    have hpx := hp _ hx
    have hpy := hp _ hy'
    have hlt : x + y < 3*q := by
      obtain ⟨u,hu⟩ := Multiset.exists_cons_of_mem hy
      rw [hu, Multiset.card_cons] at hcard
      obtain ⟨z,hz⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < u.card by omega)
      have hz' := hp z (by rw [he,hu]; simp [hz])
      have hzle := Multiset.single_le_sum (s := u) (fun _ _ => Nat.zero_le _) z hz
      rw [he,hu,Multiset.sum_cons,Multiset.sum_cons] at hn
      omega
    refine size_cases hl ha hr ?_ ?_ ?_ hpy hlt (by rintro rfl; contradiction)
      (by rintro rfl; contradiction) hx3
    · simpa using hs {x} (Multiset.singleton_le.mpr hx) (by simpa) (by simp; omega)
    · simpa using hs {y} (Multiset.singleton_le.mpr hy') (by simpa) (by simp; omega)
    · have h : ({x,y} : Multiset ℕ) ≤ s := by rw [he]; exact Multiset.cons_le_cons _ (Multiset.singleton_le.mpr hy)
      simpa using hs {x,y} h (by simp; omega) (by simp; omega)
  left
  by_cases hxa : x = a
  · have hdiv : 3 ∣ t.sum := Multiset.dvd_sum (by
      intro y hy
      have := pairs y hy
      omega)
    rw [he,Multiset.sum_cons] at hn
    omega
  have fixed (y : ℕ) (hy : y ∈ t) : x = q ∧ y = q :=
    (pairs y hy).resolve_left (fun h => hxa h.1)
  obtain ⟨y,hy⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < t.card by omega)
  rw [he,Multiset.forall_mem_cons]
  exact ⟨dvd_of_eq (fixed y hy).1.symm,fun z hz => dvd_of_eq (fixed z hz).2.symm⟩

lemma omitted [NeZero (3*q)] (hl : 7 ≤ q) (ha : 0 < a) (hr : q % 3 = a) :
    ∃ A : Finset (ZMod (3*q)), Symmetric A ∧ 0 ∉ A ∧ #A = q+3 ∧
      ∀ k : ℕ, k < 3*q → (k : ZMod (3*q)) ∈ A → Size q a k := by
  let U := univ.filter (fun x : ZMod (3*q) => 3 ∣ x.val)
  let A := (insert (q : ZMod (3*q)) (insert ((2*q : ℕ) : ZMod (3*q))
    (insert (a : ZMod (3*q)) (insert ((3*q-a : ℕ) : ZMod (3*q)) U)))).erase 0
  have vq := ZMod.val_natCast_of_lt (show q < 3*q by omega)
  have vd := ZMod.val_natCast_of_lt (show 2*q < 3*q by omega)
  have va := ZMod.val_natCast_of_lt (show a < 3*q by omega)
  have vc := ZMod.val_natCast_of_lt (show 3*q-a < 3*q by omega)
  have hu : #U = q := by
    have h := card_cast_fiber (show 3 ∣ 3*q by omega) 0
    simp only [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
    exact h.trans (by omega)
  have memA (x : ZMod (3*q)) : x ∈ A ↔ x ≠ 0 ∧ Size q a x.val := by
    simp only [A,mem_erase,mem_insert,U,mem_filter,mem_univ,true_and,Size]
    have hv (y : ZMod (3*q)) : x = y ↔ x.val = y.val := (ZMod.val_injective (3*q)).eq_iff.symm
    rw [hv (q : ZMod (3*q)),hv ((2*q : ℕ) : ZMod (3*q)),hv (a : ZMod (3*q)),
        hv ((3*q-a : ℕ) : ZMod (3*q)), vq,vd,va,vc]
    tauto
  refine ⟨A,?_,notMem_erase _ _,?_,?_⟩
  · intro x hx
    obtain ⟨hx,hm⟩ := (memA _).mp hx
    have : NeZero x := ⟨hx⟩
    refine (memA _).mpr ⟨neg_ne_zero.mpr hx,?_⟩
    rw [ZMod.val_neg_of_ne_zero]
    have := x.val_lt
    unfold Size at *
    omega
  · unfold A
    rw [card_erase_of_mem,card_insert_of_notMem,card_insert_of_notMem,
      card_insert_of_notMem,card_insert_of_notMem,hu]
    · omega
    all_goals
      simp only [U,mem_insert,mem_filter,mem_univ,true_and,← (ZMod.val_injective (3*q)).eq_iff,
        vq,vd,va,vc,ZMod.val_zero]; omega
  · intro k hk h
    have h' := ((memA _).mp h).2
    rwa [ZMod.val_natCast_of_lt hk] at h'

end ThreePrime

theorem three_prime_upper {q : ℕ} (hq : q.Prime) (hl : 7 ≤ q)
    (hb : ∃ P : Subgroup (alternatingGroup (Fin (3*q))), P ≠ ⊤ ∧
      ∀ σ : alternatingGroup (Fin (3*q)),
        (let s := (σ : Perm (Fin (3*q))).partition.parts
         (∀ i ∈ s, q ∣ i) ∨ (∀ i ∈ s, 3 ∣ i) ∨ 3*q-q ∈ s) →
        ∃ g : alternatingGroup (Fin (3*q)), g * σ * g⁻¹ ∈ P) :
    gamma (3*q) ≤ q-1 := by
  have : NeZero (3*q) := ⟨by omega⟩
  have ho : Odd (3*q) := Odd.mul (by decide) (hq.odd_of_ne_two (by omega))
  have ha : 0 < q % 3 := by
    have : ¬3 ∣ q := fun h => by
      have := hq.eq_one_or_self_of_dvd 3 h
      omega
    omega
  obtain ⟨A,hs,hz,hA,hmem⟩ := ThreePrime.omitted hl ha rfl
  obtain ⟨P,hP,hcover⟩ := hb
  suffices 2 * gamma (3*q) + #A ≤ 3*q + 1 by omega
  refine cover_omitting ho (by omega) hs hz hP ?_
  intro σ hav
  apply hcover
  let s := (σ : Perm (Fin (3*q))).partition.parts
  have ht : s.sum = 3*q := (σ : Perm (Fin (3*q))).partition.parts_sum.trans (Fintype.card_fin _)
  have hp : ∀ i ∈ s, 0 < i := fun i hi => (σ : Perm (Fin (3*q))).partition.parts_pos hi
  by_cases h : s = {3*q}
  · left
    intro i hi
    have hi' : i = 3*q := Multiset.mem_singleton.mp (h ▸ (show i ∈ s from hi))
    rw [hi']
    exact dvd_mul_left _ _
  exact ThreePrime.parts_cases hl ha rfl ht (many_parts ho σ h) hp
    (fun u hu h₁ h₂ => hmem _ h₂ (hav u hu h₁ h₂))

end CoprimeOdd
