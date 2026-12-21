module

public import OddNormalCoverings.DescentCRT

/-! Strict inequality at every child with an intermediate entry permits
a small increase of that entry, contradicting tightness of the parent. -/

@[expose] public section
namespace OddNormalCoverings.Rank
open Finset Filter Topology
open scoped Pointwise

variable {p : ℕ} [NeZero p] {Q : ℝ}

lemma binary (hp : p.Prime) (hQ : 2 ≤ Q) (hs : Sorted p Q) (f g h : ZMod p → ℝ)
    (hf : UnitRow f) (hg : UnitRow g) (hh : UnitRow h)
    (hv : ∀ x y, x ≠ 0 ∨ y ≠ 0 → L Q (f x) + L Q (g y) + L Q (h (x+y)) ≤ 1)
    (hst : ∀ x y, x ≠ 0 ∨ y ≠ 0 → 0 < f x → f x < 1 →
      L Q (f x) + L Q (g y) + L Q (h (x+y)) < 1)
    (ht : L Q (mean f) + L Q (mean g) + L Q (mean h) = 1)
    (a : ZMod p) : f a = 0 ∨ f a = 1 := by
  by_contra! hn
  have ha := (hf a).1.lt_of_ne hn.1.symm
  have hb := (hf a).2.lt_of_ne hn.2
  have ev : ∀ᶠ t : ℝ in 𝓝[>] (f a), ∀ y : ZMod p, a ≠ 0 ∨ y ≠ 0 →
      L Q t + L Q (g y) + L Q (h (a+y)) < 1 := by
    apply eventually_all.mpr
    intro y
    by_cases hy : a ≠ 0 ∨ y ≠ 0
    · have hc : Continuous (fun t : ℝ => L Q t + L Q (g y) + L Q (h (a+y))) := by
        unfold L
        fun_prop
      exact ((hc.continuousAt.continuousWithinAt).eventually
        (eventually_lt_nhds (hst a y hy ha hb))).mono fun _ he _ => he
    exact Eventually.of_forall fun _ h => (hy h).elim
  have eh : ∀ᶠ t : ℝ in 𝓝[>] (f a), f a < t := self_mem_nhdsWithin
  obtain ⟨t,hv',hat,ht1⟩ := (ev.and (eh.and
    ((eventually_lt_nhds hb).filter_mono nhdsWithin_le_nhds))).exists
  let F : ZMod p → ℝ := fun x => if x = a then t else f x
  have hu : UnitRow F := by
    intro x
    unfold F
    split
    · exact ⟨(ha.trans hat).le,ht1.le⟩
    · exact hf x
  have hj : ∀ x y, x ≠ 0 ∨ y ≠ 0 → L Q (F x) + L Q (g y) + L Q (h (x+y)) ≤ 1 := by
    intro x y hxy
    unfold F
    split
    next he => subst x; exact (hv' y hxy).le
    next => exact hv _ _ hxy
  have hh' := (unordered hp hQ hs F g h hu hg hh 0 0 hj).1
  have hlt : mean f < mean F := by
    refine div_lt_div_of_pos_right (sum_lt_sum ?_ ⟨a,mem_univ _,by simpa [F] using hat⟩)
      (by rw [ZMod.card]; exact_mod_cast hp.pos)
    intro x _
    by_cases hx : x = a
    · subst x; simpa [F] using hat.le
    · simp [F,hx]
  linarith only [hh',ht,strict hQ hlt]

end OddNormalCoverings.Rank
