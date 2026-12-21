module

public import CoprimeOdd.WaveSmallTriangle
public import CoprimeOdd.WaveAwayRows
public import CoprimeOdd.Comparison

/-! The case where every ordinary triple lies in one subgroup. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five SmallCycle
open scoped Pointwise

variable {n p q : ℕ} [NeZero n] {A : Finset (ZMod n)}

theorem supported_upper (hc : n.Coprime 6) (hd : q ∣ n) (hq : 6 ≤ q) (hs : Symmetric A)
    (h : ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → q ∣ x.val) :
    #A ≤ bound n := by
  by_cases he : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  swap
  · push Not at he
    exact ordinary_upper hc he
  have : NeZero q := ⟨by omega⟩
  apply support_upper hc hd hq
  · obtain ⟨x,hx,y,hy,hz⟩ := he
    have hx' := (cast_zero hd _).mpr (h x hx y hy hz)
    have hy' := (cast_zero hd _).mpr (h y hy x hx (by rwa [add_comm]))
    exact ⟨x,mem_filter.mpr ⟨hx,hx'⟩,y,mem_filter.mpr ⟨hy,hy'⟩,
      mem_filter.mpr ⟨hz,by rw [map_add,hx',hy',zero_add]⟩⟩
  intro i hi
  refine disjoint_left.mpr fun t ht ht' => ?_
  obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp ht'
  obtain ⟨hu,he⟩ := mem_filter.mp hu
  have h₀ := h u hu (-v) (hs _ (mem_filter.mp hv).1) (by rw [← sub_eq_add_neg]; exact (mem_filter.mp ht).1)
  exact hi (he.symm.trans ((cast_zero hd _).mpr h₀))

end CoprimeOdd
