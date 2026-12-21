module

public import CoprimeOdd.MultiplesAux
public import CoprimeOdd.Ordinary

/-! Symmetric ordinary sum-free examples in cyclic quotients. -/

@[expose] public section
open Finset
namespace CoprimeOdd

def middle (m : ℕ) [NeZero m] : Finset (ZMod m) :=
  univ.filter fun x => m < 3 * x.val ∧ 3 * x.val < 2 * m

variable {m n : ℕ} [NeZero m] [NeZero n]

@[simp] lemma mem_middle {x : ZMod m} :
    x ∈ middle m ↔ m < 3 * x.val ∧ 3 * x.val < 2 * m := by simp [middle]

theorem middle_card (m : ℕ) [NeZero m] :
    (middle m).card = (2*m-1)/3 - m/3 := by
  have hm := NeZero.pos m
  rw [show (2*m-1)/3 - m/3 = (Icc (m/3+1) ((2*m-1)/3)).card by rw [Nat.card_Icc]; omega]
  refine card_bij (fun x _ => x.val) ?_ (fun _ _ _ _ h => ZMod.val_injective _ h) ?_
  · intro x hx
    rw [mem_middle] at hx
    rw [mem_Icc]
    omega
  · intro j hj
    rw [mem_Icc] at hj
    have he := ZMod.val_natCast_of_lt (n := m) (a := j) (by omega)
    exact ⟨j, mem_middle.mpr (by rw [he]; omega), he⟩

theorem middle_symmetric (m : ℕ) [NeZero m] : Symmetric (middle m) := by
  intro x hx
  rw [mem_middle] at hx ⊢
  have : NeZero x := ⟨fun h => by rw [h, ZMod.val_zero] at hx; omega⟩
  rw [ZMod.val_neg_of_ne_zero]
  omega

theorem middle_free (m : ℕ) [NeZero m] :
    ∀ x ∈ middle m, ∀ y ∈ middle m, x+y ∉ middle m := by
  intro x hx y hy h
  rw [mem_middle, ZMod.val_add] at h
  rw [mem_middle] at hx hy
  by_cases hl : x.val + y.val < m
  · rw [Nat.mod_eq_of_lt hl] at h
    omega
  · rw [Nat.mod_eq_sub_mod (by omega : x.val + y.val ≥ m),
        Nat.mod_eq_of_lt (by omega : x.val + y.val - m < m)] at h
    omega

omit [NeZero n] in
lemma bound_of_coprime (hn : n.Coprime 6) : bound n = thirdSize n := by
  have h2 : ¬ 2 ∣ n := fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) h (by decide) hn
  have h3 : ¬ 3 ∣ n := fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3) h (by decide) hn
  simp [bound, h2, h3, show ¬15 ∣ n from fun h => h3 (dvd_trans (by decide : 3 ∣ 15) h),
    show ¬9 ∣ n from fun h => h3 (dvd_trans (by decide : 3 ∣ 9) h), show n ≠ 3 by omega]

theorem ordinary_lower (hn : n.Coprime 6) :
    ∃ A : Finset (ZMod n), Symmetric A ∧
      (∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) ∧ A.card = bound n := by
  rw [bound_of_coprime hn, thirdSize]
  split
  · rename_i h
    let p := (secondPrimes n).min' h
    obtain ⟨hp,hr⟩ := mem_filter.mp ((secondPrimes n).min'_mem h)
    obtain ⟨hprime,hd,_⟩ := Nat.mem_primeFactors.mp hp
    have : NeZero p := ⟨hprime.ne_zero⟩
    let f := ZMod.castHom hd (ZMod p)
    refine ⟨univ.filter fun x => f x ∈ middle p, ?_, ?_, ?_⟩
    · intro x hx
      exact mem_filter.mpr ⟨mem_univ _, by rw [map_neg]; exact middle_symmetric _ _ (mem_filter.mp hx).2⟩
    · intro x hx y hy hs
      have he := (mem_filter.mp hs).2
      rw [map_add] at he
      exact middle_free _ _ (mem_filter.mp hx).2 _ (mem_filter.mp hy).2 he
    · have hc : (middle p).card = p / 3 + 1 := by
        rw [middle_card]
        change p % 3 = 2 at hr
        omega
      exact (card_cast_filter hd _).trans (by rw [hc, mul_comm])
  · rename_i h
    have : n % 3 ≠ 2 := by
      intro he
      obtain ⟨p,hp,hd,hr⟩ := prime_two_mod_three he
      exact h ⟨p,mem_filter.mpr ⟨hp.mem_primeFactors hd (NeZero.ne _),hr⟩⟩
    have h3 : ¬ 3 ∣ n := fun hd =>
      Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3) hd (by decide) hn
    exact ⟨middle n, middle_symmetric _, middle_free _, by rw [middle_card]; omega⟩

end CoprimeOdd
