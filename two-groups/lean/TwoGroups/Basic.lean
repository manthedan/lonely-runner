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

end TwoGroups
