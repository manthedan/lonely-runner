module

public import TwoGroups.Masks

/-! Correctness of pruning, enumeration and deduplication. -/
public section
open Finset
namespace TwoGroups

theorem tuples_once (k : ℕ) : (tuples k).Nodup := by
  induction k with
  | zero => simp [tuples]
  | succ k ih =>
    rw [tuples,List.nodup_flatMap]
    constructor
    · intro xs _
      apply List.Nodup.map_on _ List.nodup_range
      intro i hi j hj he
      have h := congrArg ZMod.val (List.cons.inj he).1
      simpa [ZMod.val_natCast,Nat.mod_eq_of_lt (List.mem_range.mp hi),
        Nat.mod_eq_of_lt (List.mem_range.mp hj)] using h
    · apply List.Pairwise.imp _ ih
      intro xs ys ne
      apply List.disjoint_left.mpr
      intro zs hx hy
      obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
      obtain ⟨j,_,he⟩ := List.mem_map.mp hy
      exact ne (List.cons.inj he).2.symm

theorem tuples_iff (k : ℕ) (xs : List (ZMod 16)) : xs ∈ tuples k ↔ xs.length = k := by
  induction k generalizing xs with
  | zero => simp [tuples]
  | succ k ih =>
    rw [tuples,List.mem_flatMap]
    constructor
    · rintro ⟨ys,hy,h⟩
      obtain ⟨i,_,rfl⟩ := List.mem_map.mp h
      simp [(ih ys).mp hy]
    · cases xs with
      | nil => simp
      | cons y ys =>
        intro h
        exact ⟨ys,(ih ys).mpr (by simpa using h), List.mem_map.mpr
          ⟨y.val,List.mem_range.mpr y.val_lt, by rw [ZMod.natCast_zmod_val]⟩⟩

theorem sums_iff (xs : List (ZMod 16)) (y : ZMod 16) :
    y ∈ sums xs ↔ ∃ ys : List (ZMod 16), ys.Sublist xs ∧ ys ≠ [] ∧ ys.sum = y := by
  induction xs generalizing y with
  | nil => simp [sums]
  | cons x xs ih =>
    rw [sums,mem_union,mem_insert,mem_image]
    constructor
    · rintro (h | rfl | ⟨z,h,rfl⟩)
      · obtain ⟨ys,sub,ne,eq⟩ := (ih _).mp h
        exact ⟨ys, sub.cons x, ne, eq⟩
      · exact ⟨[y], (List.nil_sublist xs).cons_cons y, by simp, by simp⟩
      · obtain ⟨ys,sub,ne,eq⟩ := (ih _).mp h
        exact ⟨x::ys, sub.cons_cons x, by simp, by rw [List.sum_cons,eq,add_comm]⟩
    · rintro ⟨ys,sub,ne,rfl⟩
      cases sub with
      | cons _ h => exact Or.inl ((ih _).mpr ⟨ys,h,ne,rfl⟩)
      | @cons_cons ys _ _ h =>
        by_cases ht : ys = []
        · right; left; simp [ht]
        · right; right
          exact ⟨ys.sum,(ih _).mpr ⟨ys,h,ht,rfl⟩,by rw [List.sum_cons,add_comm]⟩

namespace Mask

private def extend (A s : Finset (ZMod 16)) : List (Finset (ZMod 16)) :=
  (List.range 16).filterMap fun i : ℕ =>
    let t := s ∪ insert (i : ZMod 16) (s.image (· + (i : ZMod 16)))
    if t ⊆ A then some t else none

/-- A rejected tail can never yield a valid tuple by prepending a generator. -/
private theorem recurrence (A : Finset (ZMod 16)) (k : ℕ) :
    cubes A (k+1) = (cubes A k).flatMap (extend A) := by
  unfold cubes
  rw [tuples,List.filterMap_flatMap]
  generalize tuples k = l
  induction l with
  | nil => rfl
  | cons xs l ih =>
    rw [List.flatMap_cons,List.filterMap_cons,ih,List.filterMap_map]
    by_cases h : sums xs ⊆ A
    · rw [ite_eq_left h]
      rfl
    · rw [ite_eq_right h]
      have bad (x : ZMod 16) : ¬sums (x :: xs) ⊆ A :=
        fun sub => h (subset_trans (by rw [sums]; exact subset_union_left) sub)
      rw [List.filterMap_eq_nil_iff.mpr (by intro i _; simp [bad])]
      rfl

private theorem step_spec {d s : ℕ} (hd : d < 2^16) (hs : s < 2^16) :
    extend (readSet d)ᶜ (readSet s) = (step d s).map readSet := by
  unfold extend step
  rw [List.map_filterMap]
  refine List.filterMap_congr rfl fun i hi => ?_
  dsimp only
  rw [← bump_spec hs (List.mem_range.mp hi)]
  simp [avoids hd,apply_ite]

theorem run_spec {d : ℕ} (hd : d < 2^16) (k : ℕ) :
    cubes (readSet d)ᶜ k = (run d k).map readSet := by
  induction k with
  | zero => simp [cubes,tuples,sums,run,readSet]
  | succ k ih =>
    rw [recurrence,ih,run,List.flatMap_map,List.map_flatMap]
    exact List.flatMap_congr fun a ha => step_spec hd (bounded d k a ha)

theorem counts {d : ℕ} (hd : d < 2^16) :
    orderedCount (readSet d)ᶜ = (run d 4).length ∧
    distinctCount (readSet d)ᶜ = (run d 4).dedup.length := by
  rw [orderedCount,distinctCount,run_spec hd,List.length_map,List.toFinset_map]
  refine ⟨rfl,?_⟩
  have inj : Set.InjOn readSet ↑(run d 4).toFinset := fun s hs t ht eq =>
    inject (bounded d 4 s (List.mem_toFinset.mp hs)) (bounded d 4 t (List.mem_toFinset.mp ht)) eq
  rw [card_image_of_injOn inj,← List.toFinset_card_of_nodup (List.nodup_dedup _),
    List.toFinset_dedup]

end Mask
end TwoGroups
