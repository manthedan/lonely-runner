module
import Challenge
import Mathlib.Tactic.Linarith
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
#print UniformCount.PlanarData
#print UniformCount.PlanarCase
#check third_projection_split
#check supported_moment_separation
#check (supported_selection_one : Columns.Selection 1)
#check seven_parities
#check translated_planar_short_runs
#check moving_lattice_bound

example (s : ∀ m, 2 ≤ m → m < 2*10^114 → Columns.Selection m)
    (p : ∀ m, 2 ≤ m → m < 2*10^114 → PlanarCase m) : Needed :=
  fun m hm hl => plane_case_of_planar hm (s m hm hl) (p m hm hl)

-- The planar predicate accepts a genuine nonempty class in a split
-- extension. One copy of the first basis column has no integral site
-- in its contracted interval, so the allowed set can even be empty.
example (n q : ℕ) [NeZero n] [NeZero q] :
    let j := (AddMonoidHom.id (ZMod q)).prod (0 : ZMod q →+ Cube n)
    let p := AddMonoidHom.snd (ZMod q) (Cube n)
    let f := AddMonoidHom.fst (ZMod n) (ZMod n × ZMod n)
    let g := (AddMonoidHom.fst (ZMod n) (ZMod n)).comp
      (AddMonoidHom.snd (ZMod n) (ZMod n × ZMod n))
    PlanarData 4 2 (fun _ : Unit => ((0,1,0,0) : ZMod q × Cube n))
      j p ∅ Finset.univ (f.prod g) := by
  intro j p f g
  let a : ZMod q × Cube n := (0,1,0,0)
  let v (_ : Unit) (i : Fin 2) : ℤ := if i = 0 then 1 else 0
  refine ⟨Unit,inferInstance,inferInstance,id,v,fun _ _ _ => Subsingleton.elim ..,
    fun _ i => ?_,fun _ _ => ?_,⊥,fun _ => QuotientAddGroup.mk' ⊥ a,?_,fun _ _ => rfl,
    fun z hz => ?_,fun i => ?_,?_⟩
  · unfold v; split <;> decide
  · change ((1,0) : ZMod n × ZMod n) = _
    simp [v]
  · simp
  · have h : z () = 0 := by simpa [v] using congrFun hz 0
    simp [h]
  · cases i; simp
  intro z t ht he b _
  have h := ht ()
  have e := he 0
  simp [v] at h e
  have hl : (0:ℝ) < z () := by linarith
  have hu : (z () : ℝ) < 1 := by linarith
  have : 0 < z () := by exact_mod_cast hl
  have : z () < 1 := by exact_mod_cast hu
  omega

abbrev SmallCases := ∀ m, 3 ≤ m → m ≤ 4 → Columns.BoundedSelection m

#check (planar_exclusion : ∀ {m : ℕ}, 2 ≤ m → PlanarCase m)
#check global_selection_prime
#check (supported_selection_two : Columns.Selection 2)
#check (plane_case_two : PlaneCase 2)
#check (kernel_sums_two : ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, CountAt n 2 ε)
#check (davenport_cofactor_two : ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N,
    let d := davenport (ZMod n × ZMod n × ZMod (n*2))
    4*(n:ℝ)-2 ≤ d ∧ (d:ℝ) ≤ 4*n-2+ε*n)
#check (plane_case_large : ∀ {m : ℕ}, 6 ≤ m → PlaneCase m)
#check (supported_selection_reduction : (∀ m, 1 ≤ m → Columns.Selection m) ↔ SmallCases)
#check supported_selection_plane
#check supported_short_site
#print UniformCount.Columns.BoundedSelection
#check (kernel_sums_exact_sequence_of_selection :
    SmallCases → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ m : ℕ, 1 ≤ m → CountAt n m ε)
#check (davenport_uniform_asymptotic_of_selection :
    SmallCases → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ q : ℕ, 1 ≤ q →
      let d := davenport (ZMod n × ZMod n × ZMod (n*q))
      (n:ℝ)*q+2*n-2 ≤ d ∧ (d:ℝ) ≤ (n:ℝ)*q+2*n-2+ε*n)

example (h : SmallCases) : Needed := fun m hm _ =>
  plane_case_of_planar hm (supported_selection_reduction.mpr h m (by omega)) (planar_exclusion hm)

-- Both parity requirements hold at eight columns for each residual index, even at q = m.
-- The half of the doubled initial column is 3v(1) - 3v(2) + v(3).
example (m : ℕ) (hm : 3 ≤ m) (hl : m ≤ 4) :
    ∃ E : Finset (Fin 3 → ℤ), E.card ≤ 8 ∧
      (E.card = 8 → ∃ i : E, ∃ z : E → ℤ, ∀ l, 2 * (∑ j : E, z j * j.val l) = i.val l) ∧
      (E.card = 8 → ∃ i j : E, i ≠ j ∧ ∃ z : E → ℤ, ∀ l, 2 * (∑ k : E, z k * k.val l) = i.val l + j.val l) ∧
      (∀ i j : E, i ≠ j → ∃ r s, i.val r*j.val s ≠ i.val s*j.val r) ∧
      ∃ w : E → ℝ, (∀ i, 0 < w i ∧ w i < 1) ∧
      (∃ N : ℕ, 0 < N ∧ ∀ i, ∃ n : ℕ, w i = n/(N:ℝ)) ∧ (m:ℝ)+2 < ∑ i, w i ∧
      (E.card = 8 → ∃ i j : E, i ≠ j ∧ w i+w j ≤ 1) ∧
      (m.Prime → ∃ i j : E, i ≠ j ∧ ∃ (a b : ℤ) (z : E → ℤ), ¬(m:ℤ) ∣ a ∧
        a • i.val + b • j.val = (m:ℤ) • (∑ l, z l • l.val)) ∧
      ∃ (c : E → ZMod m) (A : Finset (ZMod m)), A.card+1 = m ∧ 0 ∉ A ∧
        ∀ z : E → ℤ, ∑ i, z i • i.val = 0 → ∑ i, z i • c i = 0 := by
  classical
  let : NeZero m := ⟨by omega⟩
  let v (n : ℕ) (j : Fin 3) : ℤ := if j = 0 then (if n = 0 then 2 else 1)
    else if j = 1 then n else (n:ℤ)^2
  have inj : Function.Injective v := by
    intro a b h
    simpa [v] using congrFun h 1
  let E := (Finset.range 8).image v
  have hE : E.card = 8 := by simp [E,Finset.card_image_of_injective _ inj]
  let x (n : ℕ) (hn : n < 8) : E :=
    ⟨v n,Finset.mem_image_of_mem v (Finset.mem_range.mpr hn)⟩
  let i := x 0 (by decide)
  let j := x 1 (by decide)
  have hij : i ≠ j := fun e => (by decide : (0:ℕ) ≠ 1) (inj (congrArg Subtype.val e))
  let w (l : E) : ℝ := 9/10 - if l ∈ ({i,j} : Finset _) then 4/10 else 0
  refine ⟨E,by omega,?_,?_,?_,w,?_,⟨10,by decide,?_⟩,?_,?_,?_,fun l => l.val 0,
    Finset.univ.erase 0,by rw [Finset.card_erase_add_one (Finset.mem_univ _),Finset.card_univ,
      ZMod.card],by simp,?_⟩
  · intro _
    let z (i : E) : ℤ := (if i = x 1 (by omega) then 3 else 0) -
      (if i = x 2 (by omega) then 3 else 0) + (if i = x 3 (by omega) then 1 else 0)
    refine ⟨x 0 (by omega),z,fun l => ?_⟩
    simp only [z,add_mul,sub_mul,ite_mul,zero_mul,Finset.sum_add_distrib,Finset.sum_sub_distrib,
      Finset.sum_ite_eq',Finset.mem_univ,ite_true,x,v]
    split_ifs <;> norm_num
    contradiction
  · intro _
    let z (i : E) : ℤ := (if i = x 1 (by omega) then 2 else 0) -
      (if i = x 2 (by omega) then 4 else 0) + (if i = x 3 (by omega) then 3 else 0)
    refine ⟨x 1 (by omega),x 5 (by omega),fun e => ?_,z,fun l => ?_⟩
    · exact (by decide : (1:ℕ) ≠ 5) (inj (congrArg Subtype.val e))
    simp only [z,add_mul,sub_mul,ite_mul,zero_mul,Finset.sum_add_distrib,Finset.sum_sub_distrib,
      Finset.sum_ite_eq',Finset.mem_univ,ite_true,x,v]
    split_ifs <;> norm_num
  · intro i j h
    obtain ⟨a,_,ha⟩ := Finset.mem_image.mp i.property
    obtain ⟨b,_,hb⟩ := Finset.mem_image.mp j.property
    have hn : a ≠ b := fun e => h (Subtype.ext (ha.symm.trans ((congrArg v e).trans hb)))
    refine ⟨0,1,?_⟩
    rw [← ha,← hb]
    by_cases h1 : a = 0
    · subst a; simp [v,Ne.symm hn]
    by_cases h2 : b = 0
    · subst b; simp [v,hn]
    simpa [v,h1,h2] using Ne.symm hn
  · intro l; unfold w; split <;> norm_num
  · intro l; unfold w; split
    · exact ⟨5,by norm_num⟩
    exact ⟨9,by norm_num⟩
  · simp only [w,Finset.sum_sub_distrib,← Finset.sum_filter,Finset.filter_mem_eq_inter,
      Finset.univ_inter,Finset.sum_pair hij,Finset.sum_const,Finset.card_univ,
      Fintype.card_coe,hE,nsmul_eq_mul]
    have : (m:ℝ) ≤ 4 := by exact_mod_cast hl
    norm_num; linarith
  · exact fun _ => ⟨i,j,hij,by norm_num [w]⟩
  · intro hp
    have h3 : m = 3 := by
      rcases show m = 3 ∨ m = 4 by omega with h|h
      · exact h
      exact ((by decide : ¬Nat.Prime 4) (h ▸ hp)).elim
    let z (l : E) : ℤ := (if l = x 3 (by decide) then 1 else 0) -
      (if l = x 2 (by decide) then 1 else 0)
    refine ⟨x 4 (by decide),j,fun e => (by decide : (4:ℕ) ≠ 1) (inj (congrArg Subtype.val e)),
      1,-1,z,by rw [h3]; decide,?_⟩
    ext l
    simp [h3,z,sub_smul,Finset.sum_sub_distrib,ite_smul,x,j,v]
    split_ifs <;> norm_num
  intro z hz
  have e := congrArg (Int.cast (R := ZMod m)) (congrFun hz 0)
  simpa [Finset.sum_apply,zsmul_eq_mul] using e

end Audit
