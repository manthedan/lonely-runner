module

public import UniformCount.FaceCompression
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! One bounded-size input suffices for the full marked problem.
The order of the cyclic group, denominators and integer coordinates
remain arbitrary. -/

public section
namespace UniformCount.Columns
open Finset

theorem critical_of_bounded (s : ∀ m, 2 ≤ m → m ≤ 21 → BoundedSelection m)
    (k : ℕ) (hk : 1 ≤ k) : Critical k := by
  classical
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    by_cases hl : 21 ≤ k
    · exact critical_large hl
    intro I _ y w hw hm q hq c A hA h0 ht _ _ _ _ _
    let : NeZero q := ⟨hq.ne'⟩
    have hq' := card_lt_card (show A ⊂ univ from ⟨subset_univ _,fun h => h0 (h (mem_univ _))⟩)
    rw [card_univ,ZMod.card,hA] at hq'
    obtain ⟨E,u,a,hE,ha,_,hu,hm',hr,htrap⟩ := compress_failure (fun i => (hw i).1) hm ht h0
    have prev : Smaller A.card := by
      rw [hA]; exact smaller_of_critical k fun j hj h => ih j h hj
    have hc := selection_cost hq hu h0 (by rwa [hA]) htrap prev
    have cap (i : E) : u i ≤ 1 := by
      by_contra! hi
      let t (j : E) : ℝ := if i = j then 1 else 0
      let z (j : E) : ℤ := if i = j then 1 else 0
      have hz : Witness (fun i : E => i.val) u t z := by
        refine ⟨fun j => ?_,by simp [t],fun l => ?_⟩
        · by_cases he : i = j
          · subst j; simp [t,z,hi]
          simp [t,z,he]
        rw [eval_apply]; simp [t,z,ite_mul]
      simpa [t] using hc t z hz
    have hpair (i j : E) (hne : i ≠ j) : ∃ r s, i.val r*j.val s ≠ i.val s*j.val r := by
      by_contra! he; exact ha i j hne he
    obtain ⟨S,hS,z,t,ht',he,hout⟩ := s (k+1) (by omega) (by omega) E hE hpair u
      (fun i => ⟨hu i,cap i⟩) hr (by push_cast; linarith) q hq' a A (by omega) h0
    have hz : Witness (fun i : S => i.val.val) (fun i : S => u i) t z := by
      refine ⟨fun i => ⟨(ht' i).1.le,fun _ => (ht' i).2,fun h => ((ht' i).1.ne' h).elim⟩,
        sum_pos (fun i _ => (ht' i).1) (univ_nonempty_iff.mpr hS.to_subtype),fun j => ?_⟩
      rw [eval_apply]; exact he j
    obtain ⟨b,d,hbd,hd⟩ := Witness.extend (y := fun i : E => i.val) (w := u) S hz a
    have := htrap b d hbd
    rw [hd] at this
    exact hout this

theorem selection_of_bounded (s : ∀ m, 2 ≤ m → m ≤ 21 → BoundedSelection m)
    {m : ℕ} (hm : 1 ≤ m) : Selection m :=
  selection_of_critical hm fun k hk _ => critical_of_bounded s k hk

theorem bounded_iff :
    (∀ m, 1 ≤ m → Selection m) ↔ (∀ m, 2 ≤ m → m ≤ 21 → BoundedSelection m) := by
  refine ⟨?_,fun h m hm => selection_of_bounded h hm⟩
  intro h m hm _ E _ _ w hw _ hmass q hq c A hA h0
  exact h m (by omega) E (fun i => i.val) w (fun i => (hw i).1.le) hmass q hq c A (by omega) h0

theorem small_supported_site {I : Type} [Fintype I] (y : I → XYZ) (w : I → ℝ)
    (hw : ∀ i, 0 < w i) (hm : 24 < ∑ i, w i) (δ : ℝ) (hδ : 0 < δ) :
    ∃ S : Finset I, S.Nonempty ∧ ∃ (z : S → ℤ) (t : S → ℝ),
      (∀ i, 0 < t i ∧ t i < w i) ∧ (∑ i, t i) < 1+δ ∧
      ∀ j, ∑ i : S, t i * y i j = ↑(∑ i : S, z i * y i j : ℤ) := by
  classical
  obtain ⟨t,ht,hp,hle,u,z,hu,he,he'⟩ := cheap_supported y w hw hm
  obtain ⟨s,hs,hcost,hval⟩ := mix_counts ht (fun i => (hu i).1) hδ
  let S := univ.filter fun i => 0 < s i
  have zero (i) (hi : i ∉ S) : s i = 0 :=
    le_antisymm (le_of_not_gt fun h => hi (mem_filter.mpr ⟨mem_univ _,h⟩)) (hs i).1
  have hn : S.Nonempty := by
    by_contra! h
    rw [sum_eq_zero (fun i _ => ((hs i).2.2 (zero i (by simp [h]))).2)] at hp
    exact lt_irrefl _ hp
  refine ⟨S,hn,fun i => z i,fun i => s i,fun i => ⟨(mem_filter.mp i.property).2,(hs i).2.1⟩,?_,?_⟩
  · rw [sum_coe_sort,sum_subset (subset_univ S) (fun i _ hi => zero i hi)]
    linarith
  intro j
  have hz (i) (hi : i ∉ S) := (hu i).2 ((hs i).2.2 (zero i hi)).1
  rw [sum_coe_sort S (fun i => s i * y i j),sum_coe_sort S (fun i => z i * y i j),
    sum_subset (subset_univ S) (fun i _ hi => by rw [zero i hi,zero_mul]),
    sum_subset (subset_univ S) (fun i _ hi => by rw [hz i hi,zero_mul])]
  have eq := (hval _ ((he j).trans (he' j).symm)).trans (he j)
  rwa [eval_apply] at eq

end UniformCount.Columns
