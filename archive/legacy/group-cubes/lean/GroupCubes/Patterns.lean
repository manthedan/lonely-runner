module

public import GroupCubes.Repair

/-! The period-three word on seven consecutive points. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset
open scoped Classical
variable {G : Type*} [AddCommGroup G] {A : Finset G} {u : G}

def score (A : Finset G) (u x : G) := hit A x + hit A (x+u) + hit A (x+u+u)

def Pattern (A : Finset G) (u x : G) (c : ZMod 3) : Prop :=
  ∀ i : ℕ, i ≤ 6 → (x + i • u ∈ A ↔ c + i ≠ 0)

lemma repeated_score {x : G} (h : score A u x = 2) (h' : score A u (x+u) = 2) :
    x+u+u+u ∈ A ↔ x ∈ A := by
  unfold score at *
  by_cases hx : x ∈ A <;> by_cases hy : x+u+u+u ∈ A <;>
    simp [hx, hy] <;> linarith [hit_not (by assumption : _ ∉ A), hit_of (by assumption : _ ∈ A)]

lemma initial_pattern {x : G} (h : score A u x = 2) :
    ∃ c : ZMod 3, ∀ i : ℕ, i ≤ 2 → (x + i • u ∈ A ↔ c + i ≠ 0) := by
  unfold score at h
  by_cases h₀ : x ∈ A <;> by_cases h₁ : x+u ∈ A <;> by_cases h₂ : x+u+u ∈ A <;>
    norm_num [h₀, h₁, h₂] at h
  · refine ⟨1, fun i hi => ?_⟩
    interval_cases i <;> simp [two_smul, ← add_assoc, h₀, h₁, h₂] <;> decide
  · refine ⟨2, fun i hi => ?_⟩
    interval_cases i <;> simp [two_smul, ← add_assoc, h₀, h₁, h₂] <;> decide
  · refine ⟨0, fun i hi => ?_⟩
    interval_cases i <;> simp [two_smul, ← add_assoc, h₀, h₁, h₂]; decide

lemma pattern_of_scores {x : G} (hs : ∀ i : ℕ, i ≤ 4 → score A u (x+i • u) = 2) :
    ∃ c, Pattern A u x c := by
  obtain ⟨c, hc⟩ := initial_pattern (show score A u x = 2 by simpa using hs 0 (by decide))
  refine ⟨c, ?_⟩
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    intro hi
    by_cases h₂ : i ≤ 2
    · exact hc _ h₂
    obtain ⟨j, rfl⟩ : ∃ j, i = j+3 := ⟨i-3, by omega⟩
    have hr := repeated_score (hs j (by omega)) (by
      simpa only [add_smul, one_smul, ← add_assoc] using hs (j+1) (by omega))
    rw [show x + (j+3) • u = x+j • u+u+u+u by rw [add_smul]; abel, hr, ih j (by omega) (by omega),
      Nat.cast_add, Nat.cast_ofNat, show (3:ZMod 3) = 0 by decide, add_zero]

variable [Fintype G]

def good (A : Finset G) (u : G) : Finset G := univ.filter fun x => ∃ c, Pattern A u x c

@[simp] lemma mem_good {x : G} : x ∈ good A u ↔ ∃ c, Pattern A u x c := by simp [good]

def bad (A : Finset G) (u : G) : Finset G := univ.filter fun x => score A u x ≠ 2

lemma bad_size (h : CubeFree A) (hu : u ∈ A) (h₂ : (2:ℕ) • u ∈ A)
    (hd : 1997/3000 ≤ dens A) : dens (bad A u) ≤ 3/1000 := by
  have point (x : G) : hit (bad A u) x ≤ 2 - score A u x := by
    have hh := avoid_three (h.progression hu h₂ x)
    rw [show hit (bad A u) x = bit (score A u x ≠ 2) by simp only [hit, bad, mem_filter, mem_univ, true_and]]
    by_cases hx : x ∈ A <;> by_cases hy : x+u ∈ A <;> by_cases hz : x+u+u ∈ A <;>
      norm_num [hx, hy, hz] at hh <;> norm_num [score, hit, bit, hx, hy, hz]
  have hh := avg_mono point
  unfold score at hh
  rw [avg_sub, avg_const, avg_add, avg_add, shift, shift u (fun x => hit A (x+u)), shift] at hh
  unfold dens at *
  linarith

lemma good_size (h : CubeFree A) (hu : u ∈ A) (h₂ : (2:ℕ) • u ∈ A)
    (hd : 1997/3000 ≤ dens A) : 985/1000 ≤ dens (good A u) := by
  let b := hit (bad A u)
  have point (x : G) : 1 - hit (good A u) x ≤ b (x+(0:ℕ) • u) + b (x+(1:ℕ) • u) +
      b (x+(2:ℕ) • u) + b (x+(3:ℕ) • u) + b (x+(4:ℕ) • u) := by
    have h₀ : 0 ≤ b (x+(0:ℕ) • u) := hit0 _ _
    have h₁ : 0 ≤ b (x+(1:ℕ) • u) := hit0 _ _
    have h₂' : 0 ≤ b (x+(2:ℕ) • u) := hit0 _ _
    have h₃ : 0 ≤ b (x+(3:ℕ) • u) := hit0 _ _
    have h₄ : 0 ≤ b (x+(4:ℕ) • u) := hit0 _ _
    by_cases hx : x ∈ good A u
    · linarith [hit_of hx]
    have hn : ¬ ∀ i : ℕ, i ≤ 4 → score A u (x+i • u) = 2 :=
      fun hs => hx (mem_good.mpr (pattern_of_scores hs))
    push Not at hn
    obtain ⟨i, hi, he⟩ := hn
    have hb : b (x+i • u) = 1 := hit_of (show x+i • u ∈ bad A u from
      mem_filter.mpr ⟨mem_univ _, he⟩)
    interval_cases i <;> linarith [hit0 (good A u) x]
  have hh := avg_mono point
  simp only [avg_sub, avg_const, avg_add, shift] at hh
  have hb : avg b ≤ 3/1000 := bad_size h hu h₂ hd
  unfold dens
  linarith

end GroupCubes
