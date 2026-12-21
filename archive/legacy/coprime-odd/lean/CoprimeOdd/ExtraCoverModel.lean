module

public import CoprimeOdd.MultiplesAux

/-! # Realizing cycle partitions on blocks

A model labels points by blocks, prescribes the permutation on labels
and records the number of points of each label. Models on a common set
of labels can be added by taking disjoint unions.
-/

@[expose] public section
namespace CoprimeOdd.Imprimitive
open Equiv Equiv.Perm Finset

def Model {ι : Type} [DecidableEq ι] (π : Perm ι) (w : ι → ℕ) (s : Multiset ℕ) : Prop :=
  ∀ (α : Type) [Fintype α] [DecidableEq α], Fintype.card α = s.sum →
    ∃ (σ : Perm α) (f : α → ι), σ.cycleType = s.filter (2 ≤ ·) ∧
      (∀ i, #{x | f x = i} = w i) ∧ ∀ x, f (σ x) = π (f x)

def BlockModel (p : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ (ι : Type) (_ : Fintype ι) (_ : DecidableEq ι) (π : Perm ι),
    Model π (fun _ => p) s

variable {ι : Type} [DecidableEq ι] {π : Perm ι} {w v : ι → ℕ} {s t : Multiset ℕ}

private theorem Model.add (hs : Model π w s) (ht : Model π v t) :
    Model π (fun i => w i + v i) (s+t) := by
  intro α _ _ he
  rw [Multiset.sum_add] at he
  obtain ⟨S,_,hS⟩ := exists_subset_card_eq (show s.sum ≤ (univ : Finset α).card by
    rw [card_univ,he]; omega)
  obtain ⟨a,f,ha,hf,hu⟩ := hs S (by rw [Fintype.card_coe,hS])
  obtain ⟨b,g,hb,hg,hv⟩ := ht {x // x ∉ S} (by
    rw [Fintype.card_subtype_compl,Fintype.card_coe,hS,he]; omega)
  let l (x : α) := if hx : x ∈ S then f ⟨x,hx⟩ else g ⟨x,hx⟩
  have hl (x : S) : l x = f x := by simp [l,x.property]
  have hr (x : {x // x ∉ S}) : l x = g x := by simp [l,x.property]
  refine ⟨ofSubtype a * ofSubtype b,l,?_,?_,?_⟩
  · have hd : (ofSubtype a).Disjoint (ofSubtype b) := by
      intro x
      by_cases hx : x ∈ S
      · exact .inr (ofSubtype_apply_of_not_mem b (not_not.mpr hx))
      · exact .inl (ofSubtype_apply_of_not_mem a hx)
    rw [hd.cycleType_mul,cycleType_ofSubtype,cycleType_ofSubtype,ha,hb,Multiset.filter_add]
  · intro i
    change _ = w i + v i
    rw [← hf,← hg]
    have hb {β : Type} [Fintype β] (h : β → ι) : #{x | h x = i} = ∑ x : β, if h x = i then (1 : ℕ) else 0 := by simp
    rw [hb,hb,hb]
    rw [← Fintype.sum_subtype_add_sum_subtype (fun x => x ∈ S)]
    simp only [hl,hr]
    congr 1
    apply Finset.sum_congr (by ext; simp)
    intros
    rfl
  · intro x
    rw [Perm.mul_apply]
    by_cases hx : x ∈ S
    · rw [ofSubtype_apply_of_not_mem b (not_not.mpr hx),ofSubtype_apply_of_mem a hx,hl,
        show l x = f ⟨x,hx⟩ from hl ⟨x,hx⟩,hu]
    · have hxb : ofSubtype b x ∉ S := by
        rw [ofSubtype_apply_of_mem b hx]
        exact (b ⟨x,hx⟩).property
      rw [ofSubtype_apply_of_not_mem a hxb,ofSubtype_apply_of_mem b hx,hr,
        show l x = g ⟨x,hx⟩ from hr ⟨x,hx⟩,hv]

private theorem singleton_model {m u : ℕ} [NeZero u] (hm : 0 < m) (hd : u ∣ m) :
    Model (Equiv.addRight (1 : ZMod u)) (fun _ => m / u) {m} := by
  intro α _ _ he
  have : NeZero m := ⟨hm.ne'⟩
  let e : α ≃ ZMod m := Fintype.equivOfCardEq (by simpa [ZMod.card] using he)
  let σ := e.symm.permCongr (Equiv.addRight 1)
  have hσ (x : α) : e (σ x) = e x + 1 := by simp [σ]
  let f := ZMod.castHom hd (ZMod u)
  refine ⟨σ,fun x => f (e x),?_,?_,fun x => by simp [hσ]⟩
  · by_cases h : m = 1
    · have h1 : (1 : ZMod m) = 0 := by
        simpa using (ZMod.natCast_eq_zero_iff 1 m).mpr (by rw [h])
      have hi : σ = 1 := by
        ext x : 1
        apply e.injective
        rw [hσ,h1,add_zero,Perm.one_apply]
      rw [hi,cycleType_one,h]; decide
    have h2 : 2 ≤ m := by omega
    have h1 : (1 : ZMod m) ≠ 0 := by
      intro heq
      have hh : m ∣ 1 := (ZMod.natCast_eq_zero_iff 1 m).mp (by simpa using heq)
      exact h (Nat.eq_one_of_dvd_one hh)
    have hall (x : α) : σ x ≠ x := by
      rw [← e.injective.ne_iff,hσ]
      simpa using h1
    have hc : σ.IsCycle := by
      refine ⟨e.symm 0,hall _,fun y _ => ?_⟩
      have hpow (i : ℕ) : e ((σ ^ i) (e.symm 0)) = (i : ZMod m) := by
        induction i with
        | zero => simp
        | succ i ih => rw [pow_succ',Perm.mul_apply,hσ,ih]; simp
      refine ⟨((e y).val : ℤ),?_⟩
      rw [zpow_natCast,← e.injective.eq_iff,hpow,ZMod.natCast_zmod_val]
    have hs : σ.supportFinset = univ := by ext x; simp [hall]
    rw [hc.cycleType,hs,card_univ,he]
    rw [Multiset.sum_singleton,Multiset.filter_eq_self.mpr (by simpa using h2)]
  · intro i
    rw [← card_cast_fiber hd i]
    exact card_equiv e (fun x => by rw [mem_filter,mem_filter]; simp [f])

private theorem orbit_model {u : ℕ} [NeZero u] (hs : ∀ a ∈ s, 0 < a ∧ u ∣ a) :
    Model (Equiv.addRight (1 : ZMod u)) (fun _ => s.sum / u) s := by
  induction s using Multiset.induction_on with
  | empty =>
    intro α _ _ he
    have : IsEmpty α := Fintype.card_eq_zero_iff.mp he
    exact ⟨1,fun _ => 0,by simp,fun i => by simp,by simp⟩
  | @cons x t ih =>
    have hx := hs x (by simp)
    have ht : ∀ a ∈ t, 0 < a ∧ u ∣ a := fun a ha => hs a (by simp [ha])
    rw [Multiset.sum_cons,Nat.add_div_of_dvd_right hx.2,← Multiset.singleton_add]
    exact (singleton_model hx.1 hx.2).add (ih ht)

theorem Cell.blockModel {p : ℕ} (h : Cell p s) : BlockModel p s := by
  obtain ⟨u,hu,he,hs⟩ := h
  have : NeZero u := ⟨hu.ne'⟩
  have hm := orbit_model hs
  rw [he,Nat.mul_div_cancel_left _ hu] at hm
  exact ⟨ZMod u,inferInstance,inferInstance,_,hm⟩

theorem BlockModel.add {p : ℕ} (ha : BlockModel p s) (hb : BlockModel p t) :
    BlockModel p (s+t) := by
  obtain ⟨α,_,_,σ,hs⟩ := ha
  obtain ⟨β,_,_,τ,ht⟩ := hb
  let a : α ⊕ β → ℕ := Sum.elim (fun _ => p) (fun _ => 0)
  let b : α ⊕ β → ℕ := Sum.elim (fun _ => 0) (fun _ => p)
  have hu : Model (σ.sumCongr τ) a s := by
    intro γ _ _ hc
    obtain ⟨ρ,f,hr,hf,he⟩ := hs γ hc
    refine ⟨ρ,Sum.inl ∘ f,hr,?_,fun x => by simp [he]⟩
    rintro (i|i) <;> simp [a,hf]
  have hv : Model (σ.sumCongr τ) b t := by
    intro γ _ _ hc
    obtain ⟨ρ,f,hr,hf,he⟩ := ht γ hc
    refine ⟨ρ,Sum.inr ∘ f,hr,?_,fun x => by simp [he]⟩
    rintro (i|i) <;> simp [b,hf]
  have he : (fun i => a i + b i) = fun _ => p := by
    funext i
    cases i <;> simp [a,b]
  exact ⟨α ⊕ β,inferInstance,inferInstance,_,he ▸ hu.add hv⟩

end CoprimeOdd.Imprimitive
