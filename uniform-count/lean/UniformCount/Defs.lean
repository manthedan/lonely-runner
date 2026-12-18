module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Order.Lattice.Nat
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Group.Subgroup.Ker

/-! The Davenport constant in rank three. -/

@[expose] public section
namespace UniformCount

/-- Select a nonempty set of positions, counting equal entries separately. -/
def HasNonemptyZeroSum {G : Type} [AddCommMonoid G] {r : ℕ} (a : Fin r → G) : Prop :=
  ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = 0

/-- Least forcing length. The infimum of the empty set in ℕ is zero. -/
noncomputable def davenport (G : Type) [AddCommGroup G] : ℕ :=
  sInf {r : ℕ | ∀ a : Fin r → G, HasNonemptyZeroSum a}

/-- The threshold above which a tuple attains at least m kernel marks, or contains a nonempty zero sum. -/
def CountAt (n m : ℕ) (ε : ℝ) : Prop :=
  ∀ (q : ℕ), 1 ≤ q → m ≤ q → ∀ (G : Type) [AddCommGroup G] [Finite G]
    (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n),
    Function.Injective ι → Function.Surjective π → π.ker = ι.range →
    ∀ (r : ℕ) (a : Fin r → G), (m + 2 + ε) * n < (r : ℝ) →
    HasNonemptyZeroSum a ∨
      ∃ A : Finset (ZMod q), m ≤ A.card ∧
        ∀ c ∈ A, ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c

/-- Exclusion of the residual configurations in the projection argument. -/
def ProjectionCase (m : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ (p k : ℕ), p.Prime → N ≤ p^k →
    let n := p^k
    ∀ (q : ℕ), m ≤ q → q ≠ p → ∀ (G : Type) [AddCommGroup G] [Finite G]
      (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n),
      Function.Injective ι → Function.Surjective π → π.ker = ι.range →
      ∀ (r : ℕ) (a : Fin r → G), (m + 2 + ε) * n < (r : ℝ) →
      (∀ s : Finset (Fin r), s.Nonempty → ∑ i ∈ s, π (a i) = 0 →
        (1 + ε/2) * n < (s.card : ℝ)) →
      ∀ A : Finset (ZMod q), A.card = m-1 → 0 ∉ A →
      (∀ x, (∀ c ∈ A, c + x ∈ A) → x = 0) →
      (∀ c, (∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c) → c ∈ A) →
      (∀ U : Finset (Fin r), (r : ℝ) - U.card ≤ (1 + ε/2) * n →
        ∀ c ∈ A, ∃ s ⊆ U, s.Nonempty ∧ ∑ i ∈ s, a i = ι c) → False

/-- Exclusion after the first projection. The loss tolerance 1/L is chosen
before the row bound B. The threshold may depend on both, but never on q. -/
def RowCase (m : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ L : ℕ, 1 ≤ L ∧ ∀ B : ℕ, 2 ≤ B →
    ∃ N : ℕ, ∀ (p k : ℕ), p.Prime → N ≤ p^k →
    let n := p^k
    ∀ (q : ℕ), m ≤ q → q ≠ p → ∀ (G : Type) [AddCommGroup G] [Finite G]
      (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n),
      Function.Injective ι → Function.Surjective π → π.ker = ι.range →
      ∀ (r : ℕ) (a : Fin r → G), (m + 2 + ε) * n < (r : ℝ) →
      (∀ s : Finset (Fin r), s.Nonempty → ∑ i ∈ s, π (a i) = 0 →
        (1 + ε/2) * n < (s.card : ℝ)) →
      ∀ A : Finset (ZMod q), A.card = m-1 → 0 ∉ A →
      (∀ x, (∀ c ∈ A, c + x ∈ A) → x = 0) →
      (∀ c, (∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c) → c ∈ A) →
      (∀ U : Finset (Fin r), (r : ℝ) - U.card ≤ (1 + ε/2) * n →
        ∀ c ∈ A, ∃ s ⊆ U, s.Nonempty ∧ ∑ i ∈ s, a i = ι c) →
      ∀ S : Finset (Fin r), L*(r-S.card) ≤ r →
      ∀ f : ZMod n × ZMod n × ZMod n →+ ZMod n, n ≤ B * Nat.card f.range →
        (∀ i ∈ S, ∃ t : ℤ, f (π (a i)) = t ∧ t.natAbs ≤ B) → False

/-- Exclusion after two independent rows. The denominator L precedes the
height and kernel bound B. The loss is measured in units of n. -/
def PlaneCase (m : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ L : ℕ, 1 ≤ L ∧ ∀ B : ℕ, 2 ≤ B →
    ∃ N : ℕ, ∀ (p k : ℕ), p.Prime → N ≤ p^k →
    let n := p^k
    ∀ (q : ℕ), m ≤ q → q ≠ p → ∀ (G : Type) [AddCommGroup G] [Finite G]
      (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n),
      Function.Injective ι → Function.Surjective π → π.ker = ι.range →
      ∀ (r : ℕ) (a : Fin r → G), (m + 2 + ε) * n < (r : ℝ) →
      (∀ s : Finset (Fin r), s.Nonempty → ∑ i ∈ s, π (a i) = 0 →
        (1 + ε/2) * n < (s.card : ℝ)) →
      ∀ A : Finset (ZMod q), A.card = m-1 → 0 ∉ A →
      (∀ x, (∀ c ∈ A, c + x ∈ A) → x = 0) →
      (∀ c, (∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c) → c ∈ A) →
      (∀ U : Finset (Fin r), (r : ℝ) - U.card ≤ (1 + ε/2) * n →
        ∀ c ∈ A, ∃ s ⊆ U, s.Nonempty ∧ ∑ i ∈ s, a i = ι c) →
      ∀ S : Finset (Fin r), L*(r-S.card) ≤ n →
      ∀ f g : ZMod n × ZMod n × ZMod n →+ ZMod n, Nat.card (f.prod g).ker ≤ B*n →
        (∀ i ∈ S, ∃ x y : ℤ, f (π (a i)) = x ∧ g (π (a i)) = y ∧
          x.natAbs ≤ B ∧ y.natAbs ≤ B) → False

/-- The needed special case of supported cyclic selection. Zero weights
may be ignored and a zero column of positive weight gives the origin.
The index subtype S enforces support on the integer witness. -/
def Columns.Selection (m : ℕ) : Prop :=
  ∀ (I : Type) [Fintype I] (y : I → Fin 3 → ℤ) (w : I → ℝ),
    (∀ i, 0 ≤ w i) → (m:ℝ)+2 < ∑ i, w i →
    ∀ q : ℕ, m ≤ q → ∀ (c : I → ZMod q) (A : Finset (ZMod q)), A.card < m → 0 ∉ A →
    ∃ S : Finset I, S.Nonempty ∧ ∃ (z : S → ℤ) (t : S → ℝ),
      (∀ i, 0 < t i ∧ t i < w i) ∧
      (∀ j, ∑ i, t i * y i j = ↑(∑ i : S, z i * y i j : ℤ)) ∧
      (∑ i : S, z i • c i) ∉ A

end UniformCount
