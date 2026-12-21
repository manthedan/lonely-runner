module

public import CoprimeOdd.AltTransfer

/-! # The affine subgroup in prime degree

A generator of the multiplicative group gives an odd permutation. Its
square has two cycles on the nonzero elements, while translation by one
is a full cycle. Both types are therefore covered by one subgroup of
the alternating group.
-/

public section
namespace CoprimeOdd
open Equiv Equiv.Perm Multiset

variable {n : ℕ} [Fact n.Prime]

private def affineGroup (e : Fin n ≃ ZMod n) : Subgroup (Perm (Fin n)) where
  carrier := {σ | ∃ (a : (ZMod n)ˣ) (b : ZMod n), ∀ x, e (σ x) = a.val * e x + b}
  one_mem' := ⟨1,0,fun x => by simp⟩
  mul_mem' := by
    rintro σ τ ⟨a,b,ha⟩ ⟨c,d,hc⟩
    exact ⟨a*c,a.val*d+b,fun x => by rw [Perm.mul_apply,ha,hc,Units.val_mul]; ring⟩
  inv_mem' := by
    rintro σ ⟨a,b,ha⟩
    refine ⟨a⁻¹,-(a⁻¹).val * b,fun x => ?_⟩
    have hh := ha (σ⁻¹ x)
    rw [show σ (σ⁻¹ x) = x from σ.apply_symm_apply x] at hh
    rw [hh,mul_add,← mul_assoc,Units.inv_mul,one_mul]
    ring

private lemma affineGroup_ne_top (e : Fin n ≃ ZMod n) (hn : 5 ≤ n) : affineGroup e ≠ ⊤ := by
  let f (i : ℕ) := e.symm (i : ZMod n)
  have ne (i j : ℕ) (hi : i < j) (hj : j < n) : f i ≠ f j := by
    intro h
    have he := congrArg ZMod.val (e.symm.injective h)
    rw [ZMod.val_natCast_of_lt (hi.trans hj),ZMod.val_natCast_of_lt hj] at he
    omega
  intro h
  have hm : swap (f 2) (f 3) ∈ affineGroup e := h ▸ Subgroup.mem_top _
  obtain ⟨a,b,ha⟩ := hm
  have h0 := ha (f 0)
  have h1 := ha (f 1)
  rw [swap_apply_of_ne_of_ne (ne 0 2 (by decide) (by omega)) (ne 0 3 (by decide) (by omega))] at h0
  rw [swap_apply_of_ne_of_ne (ne 1 2 (by decide) (by omega)) (ne 1 3 (by decide) (by omega))] at h1
  have hb : 0 = b := by simpa [f] using h0
  have hav : 1 = a.val := by simpa [f,← hb] using h1
  have he := ha (f 2)
  rw [swap_apply_left,← hav,← hb,one_mul,add_zero] at he
  exact ne 2 3 (by decide) (by omega) (e.injective he.symm)

private lemma dilation (e : Fin n ≃ ZMod n) (a : (ZMod n)ˣ) (m p : ℕ)
    (hp : 1 < p) (he : m * p = n - 1) (ha : orderOf (a ^ m) = p) :
    ∃ σ ∈ affineGroup e, σ.cycleType = replicate m p := by
  let u := a ^ m
  let σ := e.symm.permCongr (MulAction.toPerm u)
  have hu (x : Fin n) : e (σ x) = u.val * e x := by
    rw [show σ = _ from rfl, Equiv.permCongr_apply,e.apply_symm_apply]
    rfl
  have hpow (i : ℕ) (x : Fin n) : e ((σ ^ i) x) = (u^i).val * e x := by
    induction i with
    | zero => simp
    | succ i ih => rw [pow_succ',Perm.mul_apply,hu,ih,pow_succ',Units.val_mul,mul_assoc]
  have hs (i : ℕ) (hi : 0 < i) (hlt : i < p) :
      (σ^i).supportFinset = Finset.univ.erase (e.symm 0) := by
    ext x : 1
    rw [mem_supportFinset_iff,← e.injective.ne_iff,hpow, Finset.mem_erase,
      and_iff_left (Finset.mem_univ _),← e.injective.ne_iff,e.apply_symm_apply]
    have hne : (u^i).val ≠ 1 := fun h =>
      (not_le_of_gt hlt) (ha ▸ orderOf_le_of_pow_eq_one hi (Units.ext h : u ^ i = 1))
    exact ⟨fun h heq => h (by rw [heq,mul_zero]),
      fun h heq => hne (mul_right_cancel₀ h (heq.trans (one_mul _).symm))⟩
  have hs1 : σ.supportFinset = Finset.univ.erase (e.symm 0) := by
    simpa using hs 1 (by decide) hp
  have ht : σ ^ p = 1 := by
    ext x : 1
    apply e.injective
    rw [hpow,show u^p = 1 from ha ▸ pow_orderOf_eq_one u]
    simp
  have hc : ∀ i ∈ σ.cycleType, i = p := by
    intro i hi
    have hle := Nat.le_of_dvd (by omega : 0 < p)
      ((dvd_of_mem_cycleType hi).trans (orderOf_dvd_of_pow_eq_one ht))
    by_contra hne
    have hf := (hs i (zero_lt_one.trans (one_lt_of_mem_cycleType hi))
      (lt_of_le_of_ne hle hne)).trans hs1.symm
    obtain ⟨c,t,heq,hd,ht',hci⟩ := mem_cycleType_iff.mp hi
    have hcp : c ^ i = 1 := by rw [← hci, ← ht'.orderOf, pow_orderOf_eq_one]
    rw [heq,hd.commute.mul_pow,hcp,one_mul] at hf
    have hh := Finset.card_le_card (supportFinset_pow_subset t i)
    rw [hf,hd.card_supportFinset_mul,hci] at hh
    have := one_lt_of_mem_cycleType hi
    omega
  refine ⟨σ,⟨u,0,fun x => by rw [hu,add_zero]⟩,eq_replicate.mpr ⟨?_,hc⟩⟩
  have hsum := sum_cycleType σ
  rw [eq_replicate_card.mpr hc,sum_replicate,nsmul_eq_mul,Nat.cast_id,hs1,
    Finset.card_erase_of_mem (Finset.mem_univ _),Finset.card_univ,Fintype.card_fin] at hsum
  exact Nat.eq_of_mul_eq_mul_right (by omega : 0 < p) (hsum.trans he.symm)

private lemma translation (e : Fin n ≃ ZMod n) :
    ∃ σ ∈ affineGroup e, σ.cycleType = {n} := by
  let σ := e.symm.permCongr (Equiv.addRight 1)
  have hu (x : Fin n) : e (σ x) = e x + 1 := by
    simp [σ]
  have hpow (i : ℕ) (x : Fin n) : e ((σ ^ i) x) = e x + i := by
    induction i with
    | zero => simp
    | succ i ih => rw [pow_succ',Perm.mul_apply,hu,ih]; simp [add_assoc]
  have ht : σ ^ n = 1 := by
    ext x : 1
    apply e.injective
    rw [hpow,ZMod.natCast_self,add_zero,Perm.one_apply]
  have hs : σ.supportFinset = Finset.univ := by
    ext x : 1
    rw [mem_supportFinset_iff,← e.injective.ne_iff,hu]
    simp
  refine ⟨σ,⟨1,1,fun x => by simp [hu]⟩,?_⟩
  have hsum := sum_cycleType σ
  rw [cycleType_of_pow_prime_eq_one ht,sum_replicate,nsmul_eq_mul,Nat.cast_id,
      hs,Finset.card_univ,Fintype.card_fin] at hsum
  have hc := Nat.eq_of_mul_eq_mul_right (Fact.out : Nat.Prime n).pos
    (hsum.trans (one_mul n).symm)
  rw [cycleType_of_pow_prime_eq_one ht,hc,replicate_one]

theorem alt_affine {n : ℕ} (hp : n.Prime) (hn : 5 ≤ n) (ho : Odd n) :
    ∃ P : Subgroup (alternatingGroup (Fin n)), P ≠ ⊤ ∧
      ∀ σ : alternatingGroup (Fin n),
        ((σ : Perm (Fin n)).partition.parts = {n} ∨
          (σ : Perm (Fin n)).partition.parts = {1,n/2,n/2}) →
        ∃ g : alternatingGroup (Fin n), g * σ * g⁻¹ ∈ P := by
  have : Fact n.Prime := ⟨hp⟩
  let e := (ZMod.finEquiv n).toEquiv
  obtain ⟨a,ha⟩ := IsCyclic.exists_ofOrder_eq_natCard (α := (ZMod n)ˣ)
  rw [Nat.card_eq_fintype_card,ZMod.card_units_eq_totient,Nat.totient_prime hp] at ha
  have hodd : ¬ affineGroup e ≤ alternatingGroup (Fin n) := by
    obtain ⟨σ,hs,ht⟩ := dilation e a 1 (n-1) (by omega) (one_mul _) (by simpa using ha)
    intro h
    have he := mem_alternatingGroup.mp (h hs)
    rw [sign_of_cycleType,ht,replicate_one,sum_singleton,card_singleton,
      Nat.sub_add_cancel (by omega : 1 ≤ n), Odd.neg_one_pow ho] at he
    exact (by decide : (-1 : ℤˣ) ≠ 1) he
  obtain ⟨P,hP,hc⟩ := alt_transfer _ (affineGroup_ne_top e hn) hodd
  refine ⟨P,hP,?_⟩
  intro σ ht
  apply hc
  suffices ∃ τ ∈ affineGroup e, (σ : Perm (Fin n)).cycleType = τ.cycleType by
    obtain ⟨τ,hτ,hct⟩ := this
    obtain ⟨g,hg⟩ := isConj_iff.mp (isConj_of_cycleType_eq hct)
    exact ⟨g,hg.symm ▸ hτ⟩
  rw [← filter_parts_partition_eq_cycleType]
  rcases ht with ht|ht
  · obtain ⟨τ,hτ,hct⟩ := translation e
    exact ⟨τ,hτ,by simp [ht,hct,show 2 ≤ n by omega]⟩
  rw [Nat.odd_iff] at ho
  obtain ⟨τ,hτ,hct⟩ := dilation e a 2 (n/2) (by omega) (by omega)
    (by rw [orderOf_pow_of_dvd (by decide : (2:ℕ) ≠ 0) (by omega),ha]; omega)
  exact ⟨τ,hτ,by simp [ht,hct,show 2 ≤ n/2 by omega,replicate_succ]⟩

end CoprimeOdd
