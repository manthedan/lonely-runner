module

import Challenge

/-! Statement-only tests, run without any solution objects on the search path.
Type ascriptions check the interface. The examples below test definitions
directly and do not appeal to a challenge theorem. -/
open Finset TwoGroups

namespace StatementAudit
universe u

#check (schur_lower : ∀ {G : Type u} [Group G] [Fintype G] [DecidableEq G],
  ∀ n : ℕ, Fintype.card G = 2^n → ∀ A : Finset G, minimum (2^n) A.card ≤ schur A)

#check (schur_upper : ∀ {G : Type u} [Group G] [Fintype G] [DecidableEq G],
  ∀ n : ℕ, Fintype.card G = 2^n → ∀ A : Finset G, schur A ≤ maximum A.card)

#check (schur_attained : ∀ (G : Type u) [Group G] [Fintype G] [DecidableEq G],
  ∀ n : ℕ, Fintype.card G = 2^n → ∀ a ≤ 2^n,
  ∃ A : Finset G, A.card = a ∧ schur A = minimum (2^n) a)

#check (centered_layers : ∀ n (A : Finset (ZMod (2^n))), Centered (n := n) A ↔
  ∀ x ∈ A, ∀ y : ZMod (2^n), Nat.gcd (2^n) y.val < Nat.gcd (2^n) x.val → y ∈ A)

#check (cyclic_centered : ∀ n (A : Finset (ZMod (2^n))),
  (∀ x ∈ A, ∀ y, addOrderOf x < addOrderOf y → y ∈ A) →
  additiveSchur A = minimum (2^n) A.card ∧ ∀ B : Finset (ZMod (2^n)),
  B.card = A.card → additiveSchur A ≤ additiveSchur B)

#check (long_wagner : ∀ n a : ℕ, a ≤ 2^n →
  (centered n a).card = a ∧ Centered (n := n) (centered n a) ∧
  additiveSchur (centered n a) = minimum (2^n) a ∧ ∀ b ≥ a, centered n a ⊆ centered n b)

#check (half_plus_one : ∀ (G : Type u) [Group G] [Fintype G] [DecidableEq G],
  ∀ n : ℕ, Fintype.card G = 2^(n+2) →
  IsLeast {z : ℤ | ∃ A : Finset G, A.card = 2^(n+1)+1 ∧ schur A = z} (3 * (2 : ℤ)^(n+1)))

#check (edge_values : ∀ (G : Type u) [Group G] [Fintype G] [DecidableEq G],
  ∀ n : ℕ, Fintype.card G = 2^n → schur (∅ : Finset G) = 0 ∧ minimum (2^n) 0 = 0 ∧
  schur (univ : Finset G) = (2^n : ℤ)^2 ∧ minimum (2^n) (2^n) = (2^n : ℤ)^2)

#check (minimum_formula : ∀ a b : ℕ, 0 < b →
  let N := a + b
  let h := ceilingPower b
  0 < N ∧ 0 < h ∧ b ≤ h ∧ (∀ k : ℕ, b ≤ 2^k → h ≤ 2^k) ∧
    (N : ℤ) * h * minimum N a =
      h * ((a : ℤ)^3 + (b : ℤ)^3) - N * ((b : ℤ)^3 + ((h : ℤ) - b)^3))

#check (enumeration_spec :
  (∀ k, (tuples k).Nodup ∧ ∀ xs, xs ∈ tuples k ↔ xs.length = k) ∧
  ∀ xs y, y ∈ sums xs ↔ ∃ ys : List (ZMod 16), ys.Sublist xs ∧ ys ≠ [] ∧ ys.sum = y)

#check (centered_thirteen : ∀ A : Finset (ZMod 16),
  (A.card = 13 ∧ Centered (n := 4) A) ↔ A = centeredFour ∨ A = centeredTwelve)

#check (c16_counts :
  exampleSet.card = 13 ∧ centeredFour.card = 13 ∧ centeredTwelve.card = 13 ∧
  orderedCount exampleSet = 500 ∧ distinctCount exampleSet = 46 ∧
  orderedCount centeredFour = 960 ∧ distinctCount centeredFour = 83 ∧
  orderedCount centeredTwelve = 960 ∧ distinctCount centeredTwelve = 83)

#check (c16_strict : ∀ A : Finset (ZMod 16), A.card = 13 → Centered (n := 4) A →
  exampleSet.card = A.card ∧ orderedCount exampleSet < orderedCount A ∧
  distinctCount exampleSet < distinctCount A)

-- Repeated factors count, and swapping factors gives two ordered pairs.
example : additiveSchur ({1,2,3} : Finset (ZMod 8)) = 3 := by decide +kernel
example : schur ({1} : Finset (Multiplicative (ZMod 8))) = 1 := by decide +kernel
example : [minimum 1 0, minimum 1 1, minimum 4 3, minimum 8 5, minimum 16 16] =
    [0,1,6,12,256] := by decide +kernel
example : [0,1,2,3,4,5,8,9].map ceilingPower = [1,1,2,4,4,8,8,16] := by decide +kernel

example : exampleSetᶜ = {0,2,14} ∧ centeredFourᶜ = {0,8,4} ∧
    centeredTwelveᶜ = {0,8,12} := by decide +kernel
example : sums [] = ∅ ∧ sums [1,1,1,1] = {1,2,3,4} ∧ sums [1,15] = {0,1,15} := by
  decide +kernel
example : (tuples 2).length = 256 ∧ (cubes {1,2,3} 2).length = 3 ∧
    (cubes {1,2,3} 2).toFinset.card = 2 := by decide +kernel
example (A : Finset (ZMod 16)) : orderedCount A = (cubes A 4).length := rfl
example (A : Finset (ZMod 16)) : distinctCount A = (cubes A 4).toFinset.card := rfl

end StatementAudit
