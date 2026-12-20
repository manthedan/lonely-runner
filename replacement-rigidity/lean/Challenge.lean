module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Data.Finset.Image
public import Mathlib.Data.Finset.SDiff
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Data.Nat.Factorial.Basic
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.MeasureTheory.Measure.Real
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.Prime.Basic

@[expose] public section
open Finset Real MeasureTheory
namespace ReplacementRigidity
noncomputable section

def distance (x : ℝ) : ℝ := |x - round x|

def template (n g : ℕ) : Finset ℕ :=
  (Ico 1 n).image (fun q ↦ g * q)

def Clear (n : ℕ) (V : Finset ℕ) (t : ℝ) : Prop :=
  ∀ v ∈ V, 1 / (n : ℝ) ≤ distance (v * t)

def Strict (n : ℕ) (V : Finset ℕ) : Prop :=
  ∃ t : ℝ, ∀ v ∈ V, 1 / (n : ℝ) < distance (v * t)

def Matched (n g : ℕ) (V : Finset ℕ) : Prop :=
  ∀ q : ℕ, 1 ≤ q → q < n → g * q ∉ V →
    ∃ k : ℕ, 2 ≤ k ∧ 2 * k * (n - q) < n ∧ g * (k * q) ∈ V \ template n g

def Exact (n : ℕ) (V : Finset ℕ) : Prop :=
  (∃ t, Clear n V t) ∧ ¬ Strict n V

def grid (n : ℕ) (D : Finset ℕ) := Ico 1 n \ D

def race (n g : ℕ) (D W : Finset ℕ) :=
  (grid n D).image (fun q ↦ g * q) ∪ W

def pairs (g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ) :=
  D.image fun q ↦ g * (k q * q)

def Paired (n : ℕ) (D : Finset ℕ) (k : ℕ → ℕ) : Prop :=
  ∀ q ∈ D, 0 < q ∧ q < n ∧ 2 ≤ k q ∧ 2 * k q * (n - q) ≤ n

def Gap (n q k : ℕ) : Prop :=
  ∀ F ∈ Ico (n - q) (k * (n - q)), ¬ Nat.Coprime F q

def SingleLaw (n g q w : ℕ) : Prop :=
  (∃ k : ℕ, 2 ≤ k ∧ w = g * (k * q) ∧ Gap n q k) ∨
    (n = 5 ∧ q = 2 ∧ w = g * 7) ∨ (n = 6 ∧ q = 2 ∧ w = g * 9)

def step (d : ℕ) := d + Nat.factorial (2 * d)

def tower (i : ℕ) := step^[i] 4

def towerHoles (r : ℕ) := (range r).image fun i ↦ tower r - tower i

def uncovered (n : ℕ) (D : Finset ℕ) : ℝ :=
  volume.real {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t}

def units (n q : ℕ) := (Ico (n - q) n).filter fun F ↦ Nat.Coprime F q

def cutoff (n q : ℕ) : ℝ := if 2 * q < n then 1 / 2 else 0

def miss (n : ℕ) (V : Finset ℕ) : ℝ :=
  volume.real {t ∈ Set.Ioo (0 : ℝ) 1 | ∀ v ∈ V, 1 / (n : ℝ) < distance (v * t)}

def Maximizes (n r : ℕ) (D : Finset ℕ) : Prop :=
  D ⊆ Ico 1 n ∧ D.card = r ∧
    ∀ E ⊆ Ico 1 n, E.card = r → uncovered n E ≤ uncovered n D

theorem distance_to_integer : ∀ x c : ℝ,
    (c ≤ distance x ↔ ∀ z : ℤ, c ≤ |x - z|) ∧ (c < distance x ↔ ∀ z : ℤ, c < |x - z|) := by
  sorry

theorem strict_measure : ∀ (n : ℕ) (V : Finset ℕ), Strict n V ↔ 0 < miss n V := by
  sorry

theorem elementary_replacement : ∀ (n g : ℕ) (V : Finset ℕ),
    10 ^ 8 ≤ n → 0 < g → V.card = n - 1 → (∀ v ∈ V, 0 < v) →
    101 * (1 + logb 2 n) * (V \ template n g).card ≤ (n : ℝ) →
    (∃ t, Clear n V t) ∧ (Strict n V ∨
      (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
        ∀ a : ℕ, a.Coprime n → Clear n V (a / ((g : ℝ) * n)))) := by
  sorry

theorem matching_bijection : ∀ (n g : ℕ) (V : Finset ℕ),
    0 < g → V.card = n - 1 → Matched n g V →
    let D := (Ico 1 n).filter fun q ↦ g * q ∉ V
    ∃ k : ℕ → ℕ, (∀ q ∈ D, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (D : Set ℕ) ∧ pairs g D k = V \ template n g := by
  sorry

theorem paired_equality : ∀ (n g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ),
    4 ≤ n → 0 < g → Paired n D k → (∀ q ∈ D, Gap n q (k q)) →
    Exact n (race n g D (pairs g D k)) := by
  sorry

theorem one_hole : ∀ n g q k : ℕ, 4 ≤ n → 0 < g → 0 < q → q < n →
    2 ≤ k → 2 * k * (n - q) ≤ n → (Exact n (race n g {q} {g * (k * q)}) ↔ Gap n q k) := by
  sorry

theorem cross_hole : ∀ (n g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ),
    0 < g → Paired n D k → ¬ Strict n (race n g D (pairs g D k)) →
    ∀ q ∈ D, ∀ F ∈ Ico (n - q) (k q * (n - q)), F.Coprime q →
    ∀ x : ℝ, 1 / (k q : ℝ) < x → x < ↑(n - q : ℕ) / (F : ℝ) →
    ∃ j ∈ D, ∃ e : ℕ, j ≠ q ∧ 1 ≤ e ∧ e ≤ k j ∧
      k j * (n - q) ≡ e * F + k j * (n - j) [MOD q] ∧
      (k j * (n - q) = e * F + k j * (n - j) → n - j < n - q ∧ e < k j) ∧
      |↑(k j * j : ℕ) * x - n * (e : ℝ)| ≤ q := by
  sorry

theorem single_replacement : ∀ n g q w : ℕ, 4 ≤ n → 0 < g → 0 < q → q < n →
    0 < w → w ∉ template n g → let V := race n g {q} {w}
    (∃ t, Clear n V t) ∧ (Exact n V ↔ SingleLaw n g q w) ∧
      (Strict n V ↔ ¬ SingleLaw n g q w) := by
  sorry

theorem strict_top_replacement : ∀ n g w : ℕ, 4 ≤ n → 0 < g →
    0 < w → w ∉ template n g → Strict n (race n g {n - 1} {w}) := by
  sorry

theorem six_obstruction : ∀ n g : ℕ, 8 ≤ n → 0 < g → n % 6 = 2 →
    Exact n (race n g {n - 2} {g * (2 * (n - 2))}) := by
  sorry

theorem factorial_obstruction : ∀ r g : ℕ, 0 < g →
    let n := tower r
    let D := towerHoles r
    let W := pairs g D (fun _q ↦ 2)
    (∀ q ∈ D, 0 < q ∧ q < n ∧ 4 * (n - q) < n ∧ Gap n q 2) ∧
    D.card = r ∧ W.card = r ∧ Disjoint W (template n g) ∧
      Clear n (race n g D W) (1 / ((g : ℝ) * n)) ∧ Exact n (race n g D W) := by
  sorry

theorem log_star_bounds : ∀ r : ℕ, (∀ j ≤ r + 1, 1 < log^[j] (tower r)) ∧
    log^[r + 3] (tower r) ≤ 1 := by
  sorry

theorem uncovered_bound : ∀ (n : ℕ) (D : Finset ℕ), 4 ≤ n → D ⊆ Ico 1 n →
    uncovered n D ≤ min 1 (2 * (D.card : ℝ) / n) := by
  sorry

theorem singleton_formula : ∀ n q : ℕ, 4 ≤ n → 0 < q → q < n →
    uncovered n {q} = 2 / (q * n : ℝ) *
      ∑ F ∈ units n q, (↑(n - q : ℕ) / (F : ℝ) - cutoff n q) := by
  sorry

theorem top_deletion : ∀ n : ℕ, 4 ≤ n →
    uncovered n {n - 1} = 2 / (n * (↑(n - 1 : ℕ) : ℝ)) *
      ∑ F ∈ Ico 1 (n - 1) with Nat.Coprime F (n - 1), 1 / (F : ℝ) := by
  sorry

theorem prime_deletion : ∀ n q : ℕ, 4 ≤ n → q.Prime → q < n → n < 2 * q →
    uncovered n {q} = 2 * ↑(n - q : ℕ) / (q * n : ℝ) *
      ((∑ F ∈ Ico 1 (n - q), 1 / ((F : ℝ) + q)) + ∑ F ∈ Ico (n - q) q, 1 / (F : ℝ)) ∧
    |uncovered n {q} - 2 * ↑(n - q : ℕ) / (q * n : ℝ) * log ((n : ℝ) / ↑(n - q : ℕ))| ≤
      4 / (n : ℝ) ^ 2 := by
  sorry

theorem singleton_bounds : ∀ n q : ℕ, 4 ≤ n → 0 < q → q < n →
    (2 * q < n → (n : ℝ) * uncovered n {q} ≤ 1) ∧
    (n : ℝ) * uncovered n {q} ≤ 2 * log 2 + 4 / n := by
  sorry

theorem sum_of_singles : ∀ (n : ℕ) (D : Finset ℕ), 4 ≤ n → D ⊆ Ico 1 n →
    ∑ q ∈ D, uncovered n {q} ≤ uncovered n D := by
  sorry

theorem singleton_maximum : ∀ ε : ℝ, 0 < ε →
    ∃ N : ℕ, ∀ n ≥ N, ∃ q : ℕ, Maximizes n 1 {q} ∧
      |(n : ℝ) * uncovered n {q} - 2 * log 2| ≤ ε := by
  sorry

theorem sublinear_maximum : ∀ ε : ℝ, 0 < ε →
    ∃ C N : ℕ, 0 < C ∧ ∀ n ≥ N, ∀ r : ℕ, C * r ≤ n →
      ∃ D, Maximizes n r D ∧ (2 * log 2 - ε) * r ≤ n * uncovered n D ∧
        (n : ℝ) * uncovered n D ≤ 2 * r := by
  sorry
