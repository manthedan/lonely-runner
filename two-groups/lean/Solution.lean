module

public import TwoGroups

public section
open Finset
namespace TwoGroups

/-- Cross-multiplied form of the two cubic quotients with positive denominators. -/
theorem minimum_formula (a b : ℕ) (hb : 0 < b) :
    let N := a + b
    let h := ceilingPower b
    0 < N ∧ 0 < h ∧ b ≤ h ∧ (∀ k : ℕ, b ≤ 2^k → h ≤ 2^k) ∧
    (N : ℤ) * h * minimum N a =
      h * ((a : ℤ)^3 + (b : ℤ)^3) - N * ((b : ℤ)^3 + ((h : ℤ) - b)^3) := by
  dsimp only
  have le : b ≤ ceilingPower b := Nat.le_pow_clog (by decide : 1 < 2) b
  refine ⟨by omega,hb.trans_le le,le,fun k hk =>
    Nat.pow_le_pow_right (by decide) (Nat.clog_le_of_le_pow hk),?_⟩
  have c := cubic_identity b (ceilingPower b - b)
  rw [Nat.cast_sub le,add_sub_cancel] at c
  simp only [minimum,maximum,Nat.add_sub_cancel_left,hb.ne',↓reduceIte,Nat.cast_add,
    ← cubic_identity a b,← c]
  ring

theorem schur_upper {G : Type*} [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) :
    schur A ≤ maximum A.card := by
  exact universal_max n size A

theorem schur_lower {G : Type*} [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) :
    minimum (2^n) A.card ≤ schur A := by
  simpa only [size] using lower_of_upper A (schur_upper n size Aᶜ)

theorem schur_attained (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (a : ℕ) (ha : a ≤ 2^n) :
    ∃ A : Finset G, A.card = a ∧ schur A = minimum (2^n) a := by
  exact realize_min n size a ha

/-- GCD with the modulus is the power of two labeling a layer, with zero last. -/
theorem centered_layers (n : ℕ) (A : Finset (ZMod (2^n))) :
    Centered (n := n) A ↔
      ∀ x ∈ A, ∀ y : ZMod (2^n), Nat.gcd (2^n) y.val < Nat.gcd (2^n) x.val → y ∈ A := by
  exact layer_iff n A

/-- Any tie choices in the last layer are optimal. -/
theorem cyclic_centered (n : ℕ) (A : Finset (ZMod (2^n))) (h : Centered (n := n) A) :
    additiveSchur A = minimum (2^n) A.card ∧
    ∀ B : Finset (ZMod (2^n)), B.card = A.card → additiveSchur A ≤ additiveSchur B := by
  refine ⟨all_centered A h,fun B eq => ?_⟩
  rw [all_centered A h,← eq]
  exact schur_lower (G := Multiplicative (ZMod (2^n))) n
    (by rw [Fintype.card_multiplicative,ZMod.card]) B

/-- Long–Wagner Conjecture 1.7 with a specified nested family of minimizers. -/
theorem long_wagner (n a : ℕ) (ha : a ≤ 2^n) :
    (centered n a).card = a ∧ Centered (n := n) (centered n a) ∧
    additiveSchur (centered n a) = minimum (2^n) a ∧
    ∀ b ≥ a, centered n a ⊆ centered n b := by
  obtain ⟨size,h⟩ := prefix_spec n a ha
  refine ⟨size,h,by rw [(cyclic_centered n _ h).1,size],?_⟩
  intro b hab x hx
  unfold centered at hx ⊢
  exact List.mem_toFinset.mpr ((List.take_sublist_take_left hab).subset (List.mem_toFinset.mp hx))

theorem edge_values (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) :
    schur (∅ : Finset G) = 0 ∧ minimum (2^n) 0 = 0 ∧
    schur (univ : Finset G) = (2^n : ℤ)^2 ∧ minimum (2^n) (2^n) = (2^n : ℤ)^2 := by
  obtain ⟨A,ha,eq⟩ := schur_attained G n size 0 (Nat.zero_le _)
  rw [card_eq_zero.mp ha] at eq
  have he : schur (∅ : Finset G) = 0 := by simp [schur]
  exact ⟨he,eq.symm.trans he,by simp [schur_sum,size,sq],by simp [minimum]⟩

theorem half_plus_one (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^(n+2)) :
    IsLeast {t : ℤ | ∃ A : Finset G, A.card = 2^(n+1)+1 ∧ schur A = t}
      (3 * (2 : ℤ)^(n+1)) := by
  rw [← just_over n]
  constructor
  · exact schur_attained G _ size _ (by
      rw [pow_succ 2 (n+1)]
      have : 0 < 2^(n+1) := by positivity
      omega)
  · rintro _ ⟨A,ha,rfl⟩
    rw [← ha]
    exact schur_lower _ size A

/-- Enumeration counts every ordered tuple once and uses exactly nonempty index subsets. -/
theorem enumeration_spec :
    (∀ k, (tuples k).Nodup ∧ ∀ xs, xs ∈ tuples k ↔ xs.length = k) ∧
    ∀ xs y, y ∈ sums xs ↔ ∃ ys : List (ZMod 16), ys.Sublist xs ∧ ys ≠ [] ∧ ys.sum = y := by
  exact ⟨fun k => ⟨tuples_once k,tuples_iff k⟩,sums_iff⟩

theorem centered_thirteen (A : Finset (ZMod 16)) :
    (A.card = 13 ∧ Centered (n := 4) A) ↔ A = centeredFour ∨ A = centeredTwelve := by
  exact centered_cases A

theorem c16_counts :
    exampleSet.card = 13 ∧ centeredFour.card = 13 ∧ centeredTwelve.card = 13 ∧
    orderedCount exampleSet = 500 ∧ distinctCount exampleSet = 46 ∧
    orderedCount centeredFour = 960 ∧ distinctCount centeredFour = 83 ∧
    orderedCount centeredTwelve = 960 ∧ distinctCount centeredTwelve = 83 := by
  exact ⟨by decide +kernel, by decide +kernel, by decide +kernel,
    example_result.1,example_result.2,four_result.1,four_result.2,twelve_result⟩

/-- Finite d = 4 counterexample relevant to Long–Wagner Conjecture 1.9. -/
theorem c16_strict (A : Finset (ZMod 16)) (ha : A.card = 13) (h : Centered (n := 4) A) :
    exampleSet.card = A.card ∧ orderedCount exampleSet < orderedCount A ∧
    distinctCount exampleSet < distinctCount A := by
  refine ⟨c16_counts.1.trans ha.symm,?_⟩
  rcases (centered_thirteen A).mp ⟨ha,h⟩ with rfl | rfl
  · rw [example_result.1,example_result.2,four_result.1,four_result.2]; decide
  · rw [example_result.1,example_result.2,twelve_result.1,twelve_result.2]; decide

end TwoGroups
