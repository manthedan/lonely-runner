module

public import CoprimeOdd.ExtraCoverModel
public import CoprimeOdd.AltTransfer

/-! # A common subgroup for three families of partitions

Use the stabilizer of a partition into blocks of size p. The conjugates
of this one subgroup cover partitions with parts divisible by p, parts
divisible by n/p, or a single part n-p.
-/

public section
namespace CoprimeOdd
open Equiv Equiv.Perm Finset Imprimitive

variable {n p k : ℕ}

private def blockGroup (e : Fin n ≃ Fin k × Fin p) : Subgroup (Perm (Fin n)) where
  carrier := {σ | ∀ x y, (e (σ x)).1 = (e (σ y)).1 ↔ (e x).1 = (e y).1}
  one_mem' _ _ := Iff.rfl
  mul_mem' ha hb x y := (ha _ _).trans (hb x y)
  inv_mem' := by
    intro σ h x y
    simpa using (h (σ⁻¹ x) (σ⁻¹ y)).symm

private theorem blockGroup_proper (e : Fin n ≃ Fin k × Fin p) (hk : 2 ≤ k) (hp : 2 ≤ p) :
    blockGroup e ≠ ⊤ ∧ ¬ blockGroup e ≤ alternatingGroup (Fin n) := by
  let x := e.symm (⟨0,by omega⟩,⟨0,by omega⟩)
  let y := e.symm (⟨0,by omega⟩,⟨1,by omega⟩)
  let z := e.symm (⟨1,by omega⟩,⟨0,by omega⟩)
  have hxy : x ≠ y := by simp [x,y,Fin.ext_iff]
  have hxz : x ≠ z := by simp [x,z,Fin.ext_iff]
  have hyz : y ≠ z := by simp [y,z,Fin.ext_iff]
  have he : (e x).1 = (e y).1 := by simp [x,y]
  constructor
  · intro h
    have hs : swap y z ∈ blockGroup e := h ▸ Subgroup.mem_top _
    have hh := (hs x y).mpr he
    rw [swap_apply_of_ne_of_ne hxy hxz,swap_apply_left] at hh
    simp [x,z,Fin.ext_iff] at hh
  · have hl (a : Fin n) : (e (swap x y a)).1 = (e a).1 := by
      by_cases h : a = x
      · rw [h,swap_apply_left,he]
      by_cases h' : a = y
      · rw [h',swap_apply_right,he]
      rw [swap_apply_of_ne_of_ne h h']
    have hs : swap x y ∈ blockGroup e := fun a b => by rw [hl,hl]
    intro h
    have hh := mem_alternatingGroup.mp (h hs)
    rw [sign_swap hxy] at hh
    exact (by decide : (-1 : ℤˣ) ≠ 1) hh

private theorem blockGroup_conj (e : Fin n ≃ Fin k × Fin p) (hp : 2 ≤ p)
    (σ : Perm (Fin n)) (h : BlockModel p σ.partition.parts) :
    ∃ g : Perm (Fin n), g * σ * g⁻¹ ∈ blockGroup e := by
  obtain ⟨ι,_,_,π,hm⟩ := h
  obtain ⟨τ,f,ht,hf,hl⟩ := hm (Fin n) σ.partition.parts_sum.symm
  rw [filter_parts_partition_eq_cycleType] at ht
  obtain ⟨u,hu⟩ := isConj_iff.mp (isConj_of_cycleType_eq ht.symm)
  let g (i : ι) : {x // f x = i} ≃ Fin p := Fintype.equivOfCardEq (by
    rw [Fintype.card_subtype,Fintype.card_fin,hf])
  let a := (sigmaFiberEquiv f).symm.trans ((sigmaCongrRight g).trans (sigmaEquivProd ι (Fin p)))
  have hc := (Fintype.card_congr a).symm.trans (Fintype.card_congr e)
  rw [Fintype.card_prod,Fintype.card_prod,Fintype.card_fin] at hc
  let b : ι ≃ Fin k := Fintype.equivOfCardEq
    (Nat.eq_of_mul_eq_mul_right (by omega : 0 < p) hc)
  let v := (a.trans (prodCongr b (Equiv.refl (Fin p)))).trans e.symm
  have hv (x : Fin n) : (e (v x)).1 = b (f x) := by
    rw [show v = _ from rfl,Equiv.trans_apply,e.apply_symm_apply]
    rfl
  refine ⟨v*u,?_⟩
  rw [mul_inv_rev,show v * u * σ * (u⁻¹ * v⁻¹) = v * (u * σ * u⁻¹) * v⁻¹ by group,hu]
  intro x y
  obtain ⟨x,rfl⟩ := v.surjective x
  obtain ⟨y,rfl⟩ := v.surjective y
  rw [Perm.mul_apply,Perm.mul_apply,show v⁻¹ (v x) = x from v.symm_apply_apply x,
    Perm.mul_apply,Perm.mul_apply,show v⁻¹ (v y) = y from v.symm_apply_apply y,
    hv,hv,hv,hv,hl,hl,b.injective.eq_iff,π.injective.eq_iff,b.injective.eq_iff]

private theorem blockModel_multiples {s : Multiset ℕ} (hp : 2 ≤ p)
    (h : ∀ i ∈ s, 0 < i ∧ p ∣ i) : BlockModel p s := by
  induction s using Multiset.induction_on with
  | empty =>
    refine ⟨Empty,inferInstance,inferInstance,1,?_⟩
    intro α _ _ he
    have : IsEmpty α := Fintype.card_eq_zero_iff.mp he
    exact ⟨1,isEmptyElim,by simp,fun x => isEmptyElim x,fun x => isEmptyElim x⟩
  | @cons x s ih =>
    have ⟨hx,hd⟩ := h x (by simp)
    have hc : Cell p {x} := by
      refine ⟨x/p,Nat.div_pos (Nat.le_of_dvd hx hd) (by omega),?_,?_⟩
      · rw [Multiset.sum_singleton,Nat.div_mul_cancel hd]
      · simpa using And.intro hx (Nat.div_dvd_of_dvd hd)
    rw [← Multiset.singleton_add]
    exact hc.blockModel.add (ih (fun i hi => h i (by simp [hi])))

theorem alt_blocks {n p : ℕ} (hp : 2 ≤ p) (hd : p ∣ n) (hlt : p < n) :
    ∃ P : Subgroup (alternatingGroup (Fin n)), P ≠ ⊤ ∧
      ∀ σ : alternatingGroup (Fin n),
        (let s := (σ : Perm (Fin n)).partition.parts
         (∀ i ∈ s, p ∣ i) ∨ (∀ i ∈ s, n / p ∣ i) ∨ n-p ∈ s) →
        ∃ g : alternatingGroup (Fin n), g * σ * g⁻¹ ∈ P := by
  have hk : 2 ≤ n/p := by
    have hmul := Nat.div_mul_cancel hd
    by_contra! h
    have ht := Nat.mul_le_mul_right p (by omega : n/p ≤ 1)
    omega
  let e : Fin n ≃ Fin (n/p) × Fin p := Fintype.equivOfCardEq (by
    rw [Fintype.card_prod,Fintype.card_fin,Fintype.card_fin,Fintype.card_fin,
      Nat.div_mul_cancel hd])
  obtain ⟨h1,h2⟩ := blockGroup_proper e hk hp
  obtain ⟨P,hP,hc⟩ := alt_transfer _ h1 h2
  refine ⟨P,hP,?_⟩
  intro σ hs
  apply hc
  apply blockGroup_conj e hp
  let s := (σ : Perm (Fin n)).partition.parts
  have hsum : s.sum = n := (σ : Perm (Fin n)).partition.parts_sum.trans (Fintype.card_fin _)
  have hpos : ∀ i ∈ s, 0 < i := fun _ hi => (σ : Perm (Fin n)).partition.parts_pos hi
  rcases hs with hs|hs|hs
  · exact blockModel_multiples hp (fun i hi => ⟨hpos i hi,hs i hi⟩)
  · exact Cell.blockModel ⟨n/p,by omega,hsum.trans (Nat.div_mul_cancel hd).symm,
      fun i hi => ⟨hpos i hi,hs i hi⟩⟩
  · obtain ⟨t,ht⟩ := Multiset.exists_cons_of_mem (show n-p ∈ s from hs)
    rw [ht,Multiset.sum_cons] at hsum
    have h1 : BlockModel p {n-p} := by
      apply blockModel_multiples hp
      simpa using And.intro (Nat.sub_pos_of_lt hlt) (Nat.dvd_sub hd (dvd_refl p))
    have h2 : Cell p t := by
      refine ⟨1,by decide,by omega,fun i hi => ⟨hpos i ?_,one_dvd _⟩⟩
      rw [ht]
      simp [hi]
    change BlockModel p s
    rw [ht,← Multiset.singleton_add]
    exact h1.add h2.blockModel

end CoprimeOdd
