module
import Challenge

open Finset Real
namespace ReplacementRigidity

#check (distance_to_integer : ∀ x c : ℝ,
    (c ≤ distance x ↔ ∀ z : ℤ, c ≤ |x - z|) ∧ (c < distance x ↔ ∀ z : ℤ, c < |x - z|))

#check (strict_measure : ∀ (n : ℕ) (V : Finset ℕ), Strict n V ↔ 0 < miss n V)

#check (elementary_replacement : ∀ (n g : ℕ) (V : Finset ℕ),
    10 ^ 8 ≤ n → 0 < g → V.card = n - 1 → (∀ v ∈ V, 0 < v) →
    101 * (1 + logb 2 n) * (V \ template n g).card ≤ (n : ℝ) →
    (∃ t, Clear n V t) ∧ (Strict n V ∨
      (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
        ∀ a : ℕ, a.Coprime n → Clear n V (a / ((g : ℝ) * n)))))

#check (matching_bijection : ∀ (n g : ℕ) (V : Finset ℕ),
    0 < g → V.card = n - 1 → Matched n g V →
    let D := (Ico 1 n).filter fun q ↦ g * q ∉ V
    ∃ k : ℕ → ℕ, (∀ q ∈ D, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (D : Set ℕ) ∧ pairs g D k = V \ template n g)

#check (paired_equality : ∀ (n g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ),
    4 ≤ n → 0 < g → Paired n D k → (∀ q ∈ D, Gap n q (k q)) →
    Exact n (race n g D (pairs g D k)))

#check (one_hole : ∀ n g q k : ℕ, 4 ≤ n → 0 < g → 0 < q → q < n →
    2 ≤ k → 2 * k * (n - q) ≤ n → (Exact n (race n g {q} {g * (k * q)}) ↔ Gap n q k))

#check (cross_hole : ∀ (n g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ),
    0 < g → Paired n D k → ¬ Strict n (race n g D (pairs g D k)) →
    ∀ q ∈ D, ∀ F ∈ Ico (n - q) (k q * (n - q)), F.Coprime q →
    ∀ x : ℝ, 1 / (k q : ℝ) < x → x < ↑(n - q : ℕ) / (F : ℝ) →
    ∃ j ∈ D, ∃ e : ℕ, j ≠ q ∧ 1 ≤ e ∧ e ≤ k j ∧
      k j * (n - q) ≡ e * F + k j * (n - j) [MOD q] ∧
      (k j * (n - q) = e * F + k j * (n - j) → n - j < n - q ∧ e < k j) ∧
      |↑(k j * j : ℕ) * x - n * (e : ℝ)| ≤ q)

#check (single_replacement : ∀ n g q w : ℕ, 4 ≤ n → 0 < g → 0 < q → q < n →
    0 < w → w ∉ template n g → let V := race n g {q} {w}
    (∃ t, Clear n V t) ∧ (Exact n V ↔ SingleLaw n g q w) ∧
      (Strict n V ↔ ¬ SingleLaw n g q w))

#check (strict_top_replacement : ∀ n g w : ℕ, 4 ≤ n → 0 < g →
    0 < w → w ∉ template n g → Strict n (race n g {n - 1} {w}))

#check (six_obstruction : ∀ n g : ℕ, 8 ≤ n → 0 < g → n % 6 = 2 →
    Exact n (race n g {n - 2} {g * (2 * (n - 2))}))

#check (factorial_obstruction : ∀ r g : ℕ, 0 < g →
    let n := tower r
    let D := towerHoles r
    let W := pairs g D (fun _q ↦ 2)
    (∀ q ∈ D, 0 < q ∧ q < n ∧ 4 * (n - q) < n ∧ Gap n q 2) ∧
    D.card = r ∧ W.card = r ∧ Disjoint W (template n g) ∧
      Clear n (race n g D W) (1 / ((g : ℝ) * n)) ∧ Exact n (race n g D W))

#check (log_star_bounds : ∀ r : ℕ, (∀ j ≤ r + 1, 1 < log^[j] (tower r)) ∧
    log^[r + 3] (tower r) ≤ 1)

#check (uncovered_bound : ∀ (n : ℕ) (D : Finset ℕ), 4 ≤ n → D ⊆ Ico 1 n →
    uncovered n D ≤ min 1 (2 * (D.card : ℝ) / n))

#check (singleton_formula : ∀ n q : ℕ, 4 ≤ n → 0 < q → q < n →
    uncovered n {q} = 2 / (q * n : ℝ) *
      ∑ F ∈ units n q, (↑(n - q : ℕ) / (F : ℝ) - cutoff n q))

#check (top_deletion : ∀ n : ℕ, 4 ≤ n →
    uncovered n {n - 1} = 2 / (n * (↑(n - 1 : ℕ) : ℝ)) *
      ∑ F ∈ Ico 1 (n - 1) with Nat.Coprime F (n - 1), 1 / (F : ℝ))

#check (prime_deletion : ∀ n q : ℕ, 4 ≤ n → q.Prime → q < n → n < 2 * q →
    uncovered n {q} = 2 * ↑(n - q : ℕ) / (q * n : ℝ) *
      ((∑ F ∈ Ico 1 (n - q), 1 / ((F : ℝ) + q)) + ∑ F ∈ Ico (n - q) q, 1 / (F : ℝ)) ∧
    |uncovered n {q} - 2 * ↑(n - q : ℕ) / (q * n : ℝ) * log ((n : ℝ) / ↑(n - q : ℕ))| ≤
      4 / (n : ℝ) ^ 2)

#check (singleton_bounds : ∀ n q : ℕ, 4 ≤ n → 0 < q → q < n →
    (2 * q < n → (n : ℝ) * uncovered n {q} ≤ 1) ∧
    (n : ℝ) * uncovered n {q} ≤ 2 * log 2 + 4 / n)

#check (sum_of_singles : ∀ (n : ℕ) (D : Finset ℕ), 4 ≤ n → D ⊆ Ico 1 n →
    ∑ q ∈ D, uncovered n {q} ≤ uncovered n D)

#check (singleton_maximum : ∀ ε : ℝ, 0 < ε →
    ∃ N : ℕ, ∀ n ≥ N, ∃ q : ℕ, Maximizes n 1 {q} ∧
      |(n : ℝ) * uncovered n {q} - 2 * log 2| ≤ ε)

#check (sublinear_maximum : ∀ ε : ℝ, 0 < ε →
    ∃ C N : ℕ, 0 < C ∧ ∀ n ≥ N, ∀ r : ℕ, C * r ≤ n →
      ∃ D, Maximizes n r D ∧ (2 * log 2 - ε) * r ≤ n * uncovered n D ∧
        (n : ℝ) * uncovered n D ≤ 2 * r)
