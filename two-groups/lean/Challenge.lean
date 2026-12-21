module

public import Mathlib.GroupTheory.SpecificGroups.Cyclic
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Finset.Sort
public import Mathlib.Order.Prod.Lex.Basic

@[expose] public section

open Finset

namespace TwoGroups

/-- Ordered pairs, with no distinctness restriction. -/
def schur {G : Type*} [Mul G] [DecidableEq G] (A : Finset G) : ℤ :=
  ((A ×ˢ A).filter fun p => p.1 * p.2 ∈ A).card

/-- Least power of two at least b, including the convention h(0) = 1. -/
def ceilingPower (b : ℕ) : ℕ := 2 ^ Nat.clog 2 b

/-- The sum-of-cubes quotient after cancelling the sum of its arguments. -/
def cubic (x y : ℕ) : ℤ := (x : ℤ)^2 - x * (y : ℤ) + (y : ℤ)^2

def maximum (b : ℕ) : ℤ :=
  if b = 0 then 0 else cubic b (ceilingPower b - b)

def minimum (N a : ℕ) : ℤ :=
  let b := N - a
  if b = 0 then (N : ℤ)^2 else cubic a b - maximum b

/-- All ties within an additive-order layer are allowed. -/
def Centered {n : ℕ} (A : Finset (ZMod (2 ^ n))) : Prop :=
  ∀ x ∈ A, ∀ y, addOrderOf x < addOrderOf y → y ∈ A

/-- One explicit order, breaking ties by increasing least residue. -/
@[instance_reducible] noncomputable def layerOrder (n : ℕ) : LinearOrder (ZMod (2 ^ n)) :=
  LinearOrder.lift' (fun x => toLex (OrderDual.toDual (addOrderOf x), x.val))
    (fun _ _ h => ZMod.val_injective _ (congrArg (fun p => (ofLex p).2) h))

noncomputable def centered (n a : ℕ) : Finset (ZMod (2 ^ n)) :=
  letI := layerOrder n
  ((univ.sort (· ≤ ·)).take a).toFinset

def additiveSchur {N : ℕ} (A : Finset (ZMod N)) : ℤ :=
  ((A ×ˢ A).filter fun p => p.1 + p.2 ∈ A).card

/-- The prior finite example reported in ProbXiv comment 1, 17 August 2026. -/
def exampleSet : Finset (ZMod 16) := ({0, 2, 14} : Finset (ZMod 16))ᶜ

def centeredFour : Finset (ZMod 16) := ({0, 8, 4} : Finset (ZMod 16))ᶜ
def centeredTwelve : Finset (ZMod 16) := ({0, 8, 12} : Finset (ZMod 16))ᶜ

/-- All ordered generator lists of a given length. Entries can repeat. -/
def tuples : ℕ → List (List (ZMod 16))
  | 0 => [[]]
  | k+1 => (tuples k).flatMap fun xs => (List.range 16).map fun i : ℕ => (i : ZMod 16) :: xs

/-- Subsets avoiding the head, the head alone, and the head with a nonempty tail subset. -/
def sums : List (ZMod 16) → Finset (ZMod 16)
  | [] => ∅
  | x :: xs => sums xs ∪ insert x ((sums xs).image (· + x))

/-- Retain one support per admissible ordered tuple. -/
def cubes (A : Finset (ZMod 16)) (k : ℕ) : List (Finset (ZMod 16)) :=
  (tuples k).filterMap fun xs => if sums xs ⊆ A then some (sums xs) else none

def orderedCount (A : Finset (ZMod 16)) : ℕ := (cubes A 4).length
def distinctCount (A : Finset (ZMod 16)) : ℕ := (cubes A 4).toFinset.card

/-- Cross-multiplied form of the two cubic quotients with positive denominators. -/
theorem minimum_formula (a b : ℕ) (hb : 0 < b) :
    let N := a + b
    let h := ceilingPower b
    0 < N ∧ 0 < h ∧ b ≤ h ∧ (∀ k : ℕ, b ≤ 2^k → h ≤ 2^k) ∧
    (N : ℤ) * h * minimum N a =
      h * ((a : ℤ)^3 + (b : ℤ)^3) - N * ((b : ℤ)^3 + ((h : ℤ) - b)^3) := by
  sorry

theorem schur_upper {G : Type*} [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) :
    schur A ≤ maximum A.card := by
  sorry

theorem schur_lower {G : Type*} [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) :
    minimum (2^n) A.card ≤ schur A := by
  sorry

theorem schur_attained (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) (a : ℕ) (ha : a ≤ 2^n) :
    ∃ A : Finset G, A.card = a ∧ schur A = minimum (2^n) a := by
  sorry

/-- GCD with the modulus is the power of two labeling a layer, with zero last. -/
theorem centered_layers (n : ℕ) (A : Finset (ZMod (2^n))) :
    Centered (n := n) A ↔
      ∀ x ∈ A, ∀ y : ZMod (2^n), Nat.gcd (2^n) y.val < Nat.gcd (2^n) x.val → y ∈ A := by
  sorry

/-- Any tie choices in the last layer are optimal. -/
theorem cyclic_centered (n : ℕ) (A : Finset (ZMod (2^n))) (h : Centered (n := n) A) :
    additiveSchur A = minimum (2^n) A.card ∧
    ∀ B : Finset (ZMod (2^n)), B.card = A.card → additiveSchur A ≤ additiveSchur B := by
  sorry

/-- Long–Wagner Conjecture 1.7 with a specified nested family of minimizers. -/
theorem long_wagner (n a : ℕ) (ha : a ≤ 2^n) :
    (centered n a).card = a ∧ Centered (n := n) (centered n a) ∧
    additiveSchur (centered n a) = minimum (2^n) a ∧
    ∀ b ≥ a, centered n a ⊆ centered n b := by
  sorry

theorem edge_values (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^n) :
    schur (∅ : Finset G) = 0 ∧ minimum (2^n) 0 = 0 ∧
    schur (univ : Finset G) = (2^n : ℤ)^2 ∧ minimum (2^n) (2^n) = (2^n : ℤ)^2 := by
  sorry

theorem half_plus_one (G : Type*) [Group G] [Fintype G] [DecidableEq G]
    (n : ℕ) (size : Fintype.card G = 2^(n+2)) :
    IsLeast {t : ℤ | ∃ A : Finset G, A.card = 2^(n+1)+1 ∧ schur A = t}
      (3 * (2 : ℤ)^(n+1)) := by
  sorry

/-- Enumeration counts every ordered tuple once and uses exactly nonempty index subsets. -/
theorem enumeration_spec :
    (∀ k, (tuples k).Nodup ∧ ∀ xs, xs ∈ tuples k ↔ xs.length = k) ∧
    ∀ xs y, y ∈ sums xs ↔ ∃ ys : List (ZMod 16), ys.Sublist xs ∧ ys ≠ [] ∧ ys.sum = y := by
  sorry

theorem centered_thirteen (A : Finset (ZMod 16)) :
    (A.card = 13 ∧ Centered (n := 4) A) ↔ A = centeredFour ∨ A = centeredTwelve := by
  sorry

theorem c16_counts :
    exampleSet.card = 13 ∧ centeredFour.card = 13 ∧ centeredTwelve.card = 13 ∧
    orderedCount exampleSet = 500 ∧ distinctCount exampleSet = 46 ∧
    orderedCount centeredFour = 960 ∧ distinctCount centeredFour = 83 ∧
    orderedCount centeredTwelve = 960 ∧ distinctCount centeredTwelve = 83 := by
  sorry

/-- Finite d = 4 counterexample relevant to Long–Wagner Conjecture 1.9. -/
theorem c16_strict (A : Finset (ZMod 16)) (ha : A.card = 13) (h : Centered (n := 4) A) :
    exampleSet.card = A.card ∧ orderedCount exampleSet < orderedCount A ∧
    distinctCount exampleSet < distinctCount A := by
  sorry

end TwoGroups
