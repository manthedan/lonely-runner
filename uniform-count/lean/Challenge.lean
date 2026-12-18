module

public import Mathlib.GroupTheory.OrderOfElement
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Nat.Factorial.Basic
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

/-- A family of disjoint nonempty zero sums, all supported in S. -/
def Packs {I G : Type} [AddCommGroup G] (a : I → G) (S : Finset I) (l : ℕ) : Prop :=
  ∃ B : Fin l → Finset I, Pairwise (Function.onFun Disjoint B) ∧
    ∀ i, B i ⊆ S ∧ (B i).Nonempty ∧ ∑ x ∈ B i, a x = 0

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

theorem kernel_sums_sharp (n q m : ℕ) (hn : 0 < n) (hm : 1 ≤ m) (hmq : m ≤ q) :
    ∃ (ι : ZMod q →+ ZMod n × ZMod n × ZMod (n*q))
      (π : ZMod n × ZMod n × ZMod (n*q) →+ ZMod n × ZMod n × ZMod n)
      (a : Fin ((m+2)*n-3) → ZMod n × ZMod n × ZMod (n*q)),
      Function.Injective ι ∧ Function.Surjective π ∧ π.ker = ι.range ∧
      (∀ j : ℕ, ι j = (0, 0, ↑(n*j))) ∧
      (∀ x, π x = (x.1, x.2.1, (x.2.2.val : ZMod n))) ∧ ¬ HasNonemptyZeroSum a ∧
      (∀ c : ZMod q, (∃ s : Finset (Fin ((m+2)*n-3)), s.Nonempty ∧
        ∑ i ∈ s, a i = ι c) ↔ 0 < c.val ∧ c.val < m) := by sorry

theorem davenport_lower (n q : ℕ) (hn : 0 < n) (hq : 0 < q) :
    (n : ℝ) * q + 2 * n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) := by sorry

theorem davenport_prime_powers (p k j : ℕ) (hp : p.Prime) :
    let n := p^k
    let q := p^j
    (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) = (n : ℝ) * q + 2*n - 2 := by sorry

theorem short_vector_zero (n r : ℕ) (hn : 0 < n) (hr : 2 * 10^114 * n ≤ r)
    (a : Fin r → ZMod n × ZMod n × ZMod n) :
    ∃ s : Finset (Fin r), s.card = n ∧ ∑ i ∈ s, a i = 0 := by sorry

theorem kernel_sums_linear (n q m : ℕ) (hn : 0 < n) (hm : 1 ≤ m) (hmq : m ≤ q)
    (G : Type) [AddCommGroup G] [Finite G]
    (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n)
    (hi : Function.Injective ι) (hs : Function.Surjective π) (he : π.ker = ι.range)
    (r : ℕ) (a : Fin r → G) (hr : (m - 1 + 2 * 10^114) * n ≤ r) :
    HasNonemptyZeroSum a ∨
      ∃ A : Finset (ZMod q), m ≤ A.card ∧
        ∀ c ∈ A, ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c := by sorry

theorem davenport_linear (n q : ℕ) (hn : 0 < n) (hq : 0 < q) :
    davenport (ZMod n × ZMod n × ZMod (n*q)) ≤ (q - 1 + 2 * 10^114) * n := by sorry

theorem kernel_sums_one (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, CountAt n 1 ε := by sorry

theorem davenport_shared_power (ε : ℝ) (hε : 0 < ε) :
    ∃ D : ℕ, ∀ (p k j n : ℕ), p.Prime → D ≤ p^k → 0 < n → p^k ∣ n →
      let q := p^j
      (n : ℝ) * q + 2*n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ≤
        (n : ℝ) * q + 2*n - 2 + ε*n := by sorry

theorem davenport_cube (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, 3 * (n : ℝ) - 2 ≤ (davenport (ZMod n × ZMod n × ZMod n) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod n) : ℝ) ≤ 3 * (n : ℝ) - 2 + ε*n := by sorry

theorem kernel_sums_prime_kernel {p n r m : ℕ} (hp : p.Prime) (k : ℕ) (hn : n = p^k)
    {G : Type} [AddCommGroup G] (ι : ZMod p →+ G)
    (π : G →+ ZMod n × ZMod n × ZMod n) (hs : Function.Surjective π)
    (he : π.ker = ι.range) (a : Fin r → G) (hr : (m+2)*n ≤ r+2) :
    HasNonemptyZeroSum a ∨
      ∃ A : Finset (ZMod p), m ≤ A.card ∧
        ∀ c ∈ A, ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c := by sorry

theorem exchange_growth {G : Type} [AddCommGroup G] {m : ℕ} (hm : 1 ≤ m)
    (a : Fin m → G) (ha : ∀ i, (m - 1).factorial • a i ≠ 0)
    (z : G) (A : Finset G) (hA : ∀ s : Finset (Fin m), z + ∑ i ∈ s, a i ∈ A) :
    m ≤ A.card := by sorry

theorem exchange_exponent {G V : Type} [AddCommGroup G] [AddCommGroup V]
    (π : G →+ V) (S : Set G) (f g h : V → G) (b n : ℕ)
    (hp : ∀ v, f v + g (-v) = 0 ∧ f v + h (-v) = 0 ∧ g v + h (-v) = 0)
    (ht : ∀ v w, f v + g w + h (-(v+w)) = 0)
    (hs : ∀ x ∈ S, b • x + f (-π x) = 0 ∨ b • x + g (-π x) = 0 ∨ b • x + h (-π x) = 0)
    (hn : ∀ v : V, n • v = 0) :
    ∀ x ∈ AddSubgroup.closure S, (π x = 0 → b • x = 0) ∧ (b*n) • x = 0 := by sorry

theorem plane_disjoint {I : Type} {b c l : ℕ} (hb : 0 < b) (hc : 0 < c) (hbc : b ∣ c) (hl : 1 ≤ l)
    (a : I → ZMod b × ZMod c) (S : Finset I) (hs : b + l*c ≤ S.card+1) : Packs a S l := by sorry

theorem box_disjoint {I : Type} {a b c l : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hab : a ∣ b) (hbc : b ∣ c) (hl : 1 ≤ l)
    (v : I → ZMod a × ZMod b × ZMod c) (S : Finset I)
    (hs : 2 * 10^114 * (a-1) + 1 + b + l*c ≤ S.card + 2*a) :
    Packs v S l := by sorry

theorem first_vector_projection (m L : ℕ) (hm : 1 ≤ m) :
    ∃ B : ℕ, 2 ≤ B ∧ ∀ p e : ℕ, p.Prime → B ≤ p^e →
      let n := p^e
      ∀ r : ℕ, (m+2)*n ≤ r → ∀ v : Fin r → ZMod n × ZMod n × ZMod n,
      (∀ t : Finset (Fin r), t.Nonempty → ∑ i ∈ t, v i = 0 → n < t.card) →
      ¬ Packs v Finset.univ m →
      ∃ S : Finset (Fin r), L*(r-S.card) ≤ r ∧
        ∃ f : ZMod n × ZMod n × ZMod n →+ ZMod n, n ≤ B * Nat.card f.range ∧
          ∀ i ∈ S, ∃ t : ℤ, f (v i) = t ∧ t.natAbs ≤ B := by sorry

theorem class_lift_concentration {I G V : Type} [DecidableEq I] [AddCommGroup G] [AddCommGroup V]
    {m q : ℕ} (hm : 1 ≤ m) (a : I → G) {ι : ZMod q →+ G} (π : G →+ V)
    (he : π.ker = ι.range) (A : Finset (ZMod q)) (hA : A.card < m)
    (ha : ∀ t : Finset I, t.Nonempty → ∀ c, ∑ i ∈ t, a i = ι c → c ∈ A)
    (C : Finset I) (v : V) (hv : ∀ i ∈ C, π (a i) = v)
    (s : Finset I) (hs : ∑ i ∈ s, π (a i) = 0)
    (hl : m < (s ∩ C).card) (hr : (s ∩ C).card + m ≤ C.card) :
    ∃ W ⊆ C, C.card ≤ W.card + 2*m ∧
      ∀ i ∈ W, ∀ j ∈ W, (m-1).factorial • a i = (m-1).factorial • a j := by sorry

theorem supported_selection_line {I G : Type} [Fintype I] [AddCommGroup G] [Finite G]
    (v : I → ℤ) (w : I → ℝ) (c : I → G)
    (hv : ∀ i, v i ≠ 0) (hw : ∀ i, 0 < w i)
    (hgen : ∃ e : I → ℤ, ∑ i, e i * v i = 1)
    {m : ℕ} (hm : (m : ℝ) < ∑ i, w i)
    (A : Finset G) (h0 : 0 ∉ A)
    (ha : ∀ (t : I → ℝ) (z : I → ℤ), (∀ i, 0 < t i ∧ t i < w i) →
      ∑ i, t i * (v i : ℝ) = ↑(∑ i, z i * v i) → ∑ i, z i • c i ∈ A) :
    m ≤ A.card := by sorry

theorem translated_planar_long {G : Type} [AddCommGroup G] [Finite G]
    {I J : Type} [Fintype I] [Fintype J]
    (v : I → ℤ) (w : I → ℝ) (x y : J → ℤ) (u : J → ℝ)
    (hv : ∀ i, v i ≠ 0) (hw : ∀ i, 0 < w i) (hy : ∀ j, y j ≠ 0) (hu : ∀ j, 0 < u j)
    (c d : G) (hgen : ∀ g : G, ∃ i j : ℤ, i • c + j • d = g)
    {m : ℕ} (hl : (addOrderOf c : ℝ) < ∑ i, w i) (hm : (m : ℝ) < ∑ j, u j)
    (z₁ z₂ : ℝ) (A : Finset G)
    (ha : ∀ (s : I → ℝ) (t : J → ℝ), (∀ i, 0 < s i ∧ s i < w i) →
      (∀ j, 0 < t j ∧ t j < u j) → ∀ i j : ℤ,
      z₁ + (∑ k, s k * (v k : ℝ)) + (∑ k, t k * (x k : ℝ)) = i →
      z₂ + (∑ k, t k * (y k : ℝ)) = j → i • c + j • d ∈ A) :
    min (m * addOrderOf c) (Nat.card G) ≤ A.card := by sorry

theorem kernel_sums_exact_sequence_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → RowCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ m : ℕ, 1 ≤ m → CountAt n m ε := by sorry

theorem davenport_uniform_asymptotic_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → RowCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ q : ℕ, 1 ≤ q →
      (n : ℝ) * q + 2 * n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ≤ (n : ℝ) * q + 2*n - 2 + ε*n := by sorry

end UniformCount
