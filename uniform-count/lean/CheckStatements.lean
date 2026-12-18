module
import Challenge
import Mathlib.Data.Fintype.Prod
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.SetTheory.Cardinal.Finite

/- Fresh statement-only process. No project proof modules. -/
namespace Audit
open UniformCount
abbrev Cube (n : ℕ) := ZMod n × ZMod n × ZMod n

example (n m : ℕ) (ε : ℝ) : CountAt n m ε ↔
    ∀ q : ℕ, 1 ≤ q → m ≤ q → ∀ (G : Type) [AddCommGroup G] [Finite G]
      (j : ZMod q →+ G) (p : G →+ Cube n),
      Function.Injective j → Function.Surjective p → p.ker = j.range →
      ∀ (r : ℕ) (g : Fin r → G), ((m : ℝ)+2+ε)*n < r →
        (∃ T : Finset (Fin r), T.Nonempty ∧ ∑ i ∈ T, g i = 0) ∨
        ∃ M : Finset (ZMod q), m ≤ M.card ∧ ∀ y ∈ M,
          ∃ T : Finset (Fin r), T.Nonempty ∧ ∑ i ∈ T, g i = j y := Iff.rfl

example (G : Type) [AddCommGroup G] : davenport G =
    sInf {l : ℕ | ∀ g : Fin l → G, ∃ T : Finset (Fin l), T.Nonempty ∧ ∑ i ∈ T, g i = 0} := rfl

example (n q : ℕ) [NeZero n] [NeZero q] :
    ∃ (G : Type) (_ : AddCommGroup G) (_ : Finite G) (j : ZMod q →+ G) (p : G →+ Cube n),
      Function.Injective j ∧ Function.Surjective p ∧ p.ker = j.range := by
  let G := ZMod q × Cube n
  let j := (AddMonoidHom.id (ZMod q)).prod (0 : ZMod q →+ Cube n)
  let p := AddMonoidHom.snd (ZMod q) (Cube n)
  refine ⟨G,inferInstance,inferInstance,j,p,fun _ _ h => congrArg Prod.fst h,
    fun x => ⟨(0,x),rfl⟩,?_⟩
  ext x
  constructor
  · intro hx
    exact ⟨x.1,Prod.ext rfl (AddMonoidHom.mem_ker.mp hx).symm⟩
  · rintro ⟨y,rfl⟩; rfl

example (m n : ℕ) (ε : ℝ) : ∃ r : ℕ, ((m:ℝ)+2+ε)*n < r := exists_nat_gt _

abbrev Needed := ∀ m : ℕ, 2 ≤ m → m < 2*10^114 → PlaneCase m
#check (kernel_sums_exact_sequence_of_projection :
    Needed → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ m : ℕ, 1 ≤ m → CountAt n m ε)
#check (davenport_uniform_asymptotic_of_projection :
    Needed → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ q : ℕ, 1 ≤ q →
      let d := davenport (ZMod n × ZMod n × ZMod (n*q))
      (n:ℝ)*q+2*n-2 ≤ d ∧ (d:ℝ) ≤ (n:ℝ)*q+2*n-2+ε*n)
#print UniformCount.PlaneCase

-- Two coordinate rows have exactly n elements in the common kernel.
-- Even on arbitrarily long tuples their signed height condition can hold.
example (n r : ℕ) [NeZero n] :
    ∃ (v : Fin r → Cube n) (f g : Cube n →+ ZMod n),
      Nat.card (f.prod g).ker = n ∧ ∀ i, f (v i) = 0 ∧ g (v i) = 0 := by
  let f := AddMonoidHom.fst (ZMod n) (ZMod n × ZMod n)
  let g := (AddMonoidHom.fst (ZMod n) (ZMod n)).comp
    (AddMonoidHom.snd (ZMod n) (ZMod n × ZMod n))
  let e : ZMod n ≃ (f.prod g).ker :=
    { toFun := fun x => ⟨(0,0,x),rfl⟩
      invFun := fun x => x.val.2.2
      left_inv := fun _ => rfl
      right_inv := fun x => by
        have h : (x.val.1,x.val.2.1) = (0,0) := x.property
        have h₁ := congrArg Prod.fst h.symm
        have h₂ := congrArg Prod.snd h.symm
        exact Subtype.ext (Prod.ext h₁ (Prod.ext h₂ rfl)) }
  exact ⟨fun _ => 0,f,g,(Nat.card_congr e.symm).trans (Nat.card_zmod n),fun _ => ⟨rfl,rfl⟩⟩

#check (second_vector_projection : ∀ (m L : ℕ), 1 ≤ m → ∀ ε : ℝ, 0 < ε →
  ∃ B : ℕ, 2 ≤ B ∧ ∀ p e : ℕ, p.Prime → B ≤ p^e →
    let n := p^e
    ∀ r : ℕ, ((m:ℝ)+2+ε)*n < r → ∀ v : Fin r → Cube n,
    (∀ t : Finset (Fin r), t.Nonempty → ∑ i ∈ t, v i = 0 → (1+ε/2)*n < (t.card:ℝ)) →
    ¬ Packs v Finset.univ m → ∃ S : Finset (Fin r), L*(r-S.card) ≤ n ∧
      ∃ f g : Cube n →+ ZMod n, Nat.card (f.prod g).ker ≤ B*n ∧
        ∀ i ∈ S, ∃ x y : ℤ, f (v i) = x ∧ g (v i) = y ∧ x.natAbs ≤ B ∧ y.natAbs ≤ B)
#print UniformCount.Columns.Selection
#check full_rank_of_selection
#check horizontal_packets
end Audit
