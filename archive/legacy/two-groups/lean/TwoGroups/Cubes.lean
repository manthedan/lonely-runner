module

public import TwoGroups.Basic

@[expose] public section
open Finset
namespace TwoGroups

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

end TwoGroups
