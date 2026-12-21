module
import Challenge

open Finset MeasureTheory
namespace BandLaws
open scoped Classical

#check (nearest_integer : ∀ (N : ℕ) (V : Finset ℕ) (t : ℝ),
    Clear N V t ↔ ∀ v ∈ V, 1 / (N : ℝ) < |v * t - round (v * t)|)

#check (integer_distance : ∀ (N M b : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (Clear N V (b / (M : ℝ)) ↔ ∀ v ∈ V, ∀ k : ℤ, M < N * ((v : ℤ) * b - k * M).natAbs))

#check (weak_survivors : ∀ (N H : ℕ) (V : Finset ℕ), Bounded V H →
    miss N V = volume.real {t ∈ Set.Ioc (0 : ℝ) 1 | ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * t - round (v * t)|})

#check (witness_density : ∀ (N H : ℕ) (V : Finset ℕ), 2 ≤ N → N ≤ H →
    V.Nonempty → Bounded V H →
    let s := (total N V (2 * H) : ℝ) / H^2
    s^2 / 24 ≤ miss N V ∧ miss N V ≤ 4 * Real.sqrt s ∧
      (miss N V = 0 ↔ total N V (2 * H) = 0))

#check (robust_transfer : ∀ (N H D : ℕ) (V : Finset ℕ), 0 < N → 0 < H → 0 < D →
    Bounded V H →
    2 * ∑ M ∈ Icc 1 D, weight N H D M * K N V M ≤ miss N V)

#check (band_law : ∀ (N M b s : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (b : ZMod M) * s = 1 → (Clear N V (b / (M : ℝ)) ↔ Avoid N V M s))

#check (inverse_count : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    K N V M = ((units M).filter (Avoid N V M)).card)

#check (blocked_or_zero_band : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (¬ Free V M → K N V M = 0) ∧ (M < N → Free V M → K N V M = M.totient))

#check (gcd_safety : ∀ M s v j : ℕ, 0 < M → s.Coprime M →
    fold M v = fold M (j * s) → v.gcd M = j.gcd M)

#check (band_count : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M → Free V M →
    M.totient ≤ K N V M + 2 * (M / N) * (V.filter fun v => v.gcd M ≤ M / N).card)

#check (first_band : ∀ (N M s : ℕ) (V : Finset ℕ), 0 < N → N ≤ M → M < 2 * N →
    (Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V, fold M v ≠ fold M s))

#check (second_band : ∀ (N M s : ℕ) (V : Finset ℕ), 0 < N → 2 * N ≤ M → M < 3 * N →
    (Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V,
      fold M v ≠ fold M s ∧ fold M v ≠ fold M (2 * s)))

#check (four_set : ∀ (N H x z : ℕ) (V : Finset ℕ), Bounded V H → 0 < x → 0 < z →
    x.Coprime z → H < 2 * x + z → 2 * N ≤ 2 * x + z → 2 * x + z < 3 * N →
    x.Coprime (2 * x + z) ∧ (Avoid N V (2 * x + z) x ↔ x ∉ V ∧ 2 * x ∉ V ∧ z ∉ V ∧ x + z ∉ V))

#check (extended_mediant : ∀ (N H x y : ℕ) (V : Finset ℕ), Bounded V H → 0 < x → x < y →
    x.Coprime y → H < 2 * x + y → N ≤ x + y → x + y < 2 * N →
    x.Coprime (x + y) ∧ (Avoid N V (x + y) x ↔ x ∉ V ∧ y ∉ V ∧ x + y ∉ V))

#check (schur_count : ∀ (N H : ℕ) (V : Finset ℕ) (P : Finset (ℕ × ℕ)), Bounded V H →
    (∀ p ∈ P, 0 < p.1 ∧ p.1 < p.2 ∧ p.1.Coprime p.2 ∧ p.1 + p.2 ∈ Ico N (2 * N) ∧
      H < 2 * p.1 + p.2 ∧ p.1 ∉ V ∧ p.2 ∉ V ∧ p.1 + p.2 ∉ V) →
    2 * P.card ≤ ∑ M ∈ Ico N (2 * N), K N V M)

#check (collisions : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M → M < 2 * N →
    Free V M → K N V M + 2 * (occupied V M).card = M.totient ∧
    2 * coll V M + M.totient = K N V M + 2 * (eligible V M).card ∧
    ((halves M).filter fun x => mult V M x ≠ 1).card ≤ K N V M / 2 + coll V M ∧
    (repeated V M).card ≤ 2 * coll V M)

#check (parity_law : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M → M < 2 * N →
    Even M → ¬ Free V M ∨ M.totient - 2 * (V.filter Odd).card ≤ K N V M)

#check (blocking_lifts : ∀ (H M : ℕ) (V : Finset ℕ), Bounded V H →
    (H < 3 * M → (Free V M ↔ M ∉ V ∧ 2 * M ∉ V)) ∧ (H < 2 * M → (Free V M ↔ M ∉ V)))

#check (divisor_walls : ∀ (N M d : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M →
    M < 2 * N → Free V M → d ∣ M → M.totient - 2 * (eligible V d).card ≤ K N V M ∧
    (3 ≤ d → (∑ x ∈ halves d, 2 * (M.totient / d.totient - mult V d x)) ≤ K N V M))

#check (summed_wall : ∀ (N d : ℕ) (V : Finset ℕ), 3 ≤ N →
    (∑ M ∈ Ico N (2 * N) with d ∣ M ∧ Free V M, (M.totient - 2 * (eligible V d).card)) ≤
      ∑ M ∈ Ico N (2 * N), K N V M)

#check (translation : ∀ (N H A B C : ℕ) (V : Finset ℕ), Bounded V H → A + C = 2 * B →
    3 ≤ A → 3 ≤ B → 2 * H < 3 * B → 2 * H < 3 * C → N ≤ C → C < 2 * N → Free V C →
    (∀ z, Shift V H A B C z →
      (∀ w ∈ Icc 1 H, fold C w = fold C (z + C - A) →
        w = z + C - A ∨ w + A = z ∨ w + z = A ∨ w + z = 2 * B) ∧
      (z ∈ repeated V A ∨ z ∈ repeated V B ∨ Avoid N V C (z + C - A))) ∧
    (V.filter (Shift V H A B C)).card ≤ 2 * coll V A + 2 * coll V B + 2 * K N V C)

#check (charging : ∀ (N H u : ℕ) (V S : Finset ℕ), Bounded V H → u ∉ V →
    (∀ M ∈ S, N + u < M ∧ M < 2 * N) →
    S.card ≤ 3 * capacity N (H + u) * (top N V).card + unc N V S u)

#check (capacity_bounds : ∀ N L : ℕ, 0 < N →
    (L ≤ 3 * N → capacity N L ≤ 1) ∧ capacity N L ≤ ⌈L / (2 * (N : ℝ))⌉₊)

#check (charging_sum : ∀ (N : ℕ) (V U : Finset ℕ) (S : ℕ → Finset ℕ), 3 ≤ N →
    (∀ u ∈ U, ∀ M ∈ S u, M ∈ Ico N (2 * N) ∧ u.Coprime M ∧ 2 * u < M) →
    2 * (∑ u ∈ U, unc N V (S u) u) ≤ ∑ M ∈ U.biUnion S, K N V M)

#check (one_third_law : ∀ (N H : ℕ) (V : Finset ℕ), 3 ≤ N → Bounded V H →
    H < 3 * N → 1 ∉ V → miss N V = 0 → N - 2 ≤ 3 * (top N V).card)

#check (fixed_height : ∀ (N H u : ℕ) (C : ℝ) (V S : Finset ℕ), 0 < N → Bounded V H →
    (H : ℝ) ≤ C * N → u ∉ V → 2 * u < N → (∀ M ∈ S, N + u < M ∧ M < 2 * N) →
    S.card ≤ 3 * ⌈(2 * C + 1) / 4⌉₊ * (top N V).card + unc N V S u)

#check (totient_average : ∀ U : ℕ, 1 ≤ factor U ∧ factor U < 2 ∧
    (∑ n ∈ Ioc 0 U, (n : ℝ) / n.totient) ≤ factor U * U)

#check (automatic_witness : ∀ (N C M u : ℕ) (V : Finset ℕ), Bounded V (C * N) →
    0 < N → C * N + C * u < M → M < (C + 1) * N → 0 < u → u.Coprime M →
    Disjoint (multiples C u) V → Avoid N V M u)

#check (automatic_count : ∀ (N C L U : ℕ) (V S : Finset ℕ), Bounded V (C * N) →
    0 < N → 0 < C → C * U ≤ L → L < N →
    (∀ u ∈ S, u ∈ Icc 1 U ∧ Disjoint (multiples C u) V) →
    (∑ u ∈ S, ((Ioo (C * N + L) ((C + 1) * N)).filter fun M => u.Coprime M).card ≤
      ∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M) ∧
    ((N : ℝ) - L - 1) * ((S.card : ℝ)^2 / (factor U * U)) - U * (1 + Real.log U) ≤
      ((∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M : ℕ) : ℝ))

#check (disjoint_multiples : ∀ C D x y : ℕ, (∀ p : ℕ, p.Prime → p ≤ C → p ∣ D) →
    x.Coprime D → y.Coprime D → x ≠ y → Disjoint (multiples C x) (multiples C y))

#check (small_speed_count : ∀ (C D L U : ℕ) (V : Finset ℕ), 0 < D →
    (∀ p : ℕ, p.Prime → p ≤ C → p ∣ D) → C * U ≤ L →
    (U : ℝ) * D.totient / D - 2^D.primeFactors.card - (V ∩ Icc 1 L).card ≤
      (((eligible (Icc 1 U) D).filter fun u => Disjoint (multiples C u) V).card : ℝ))

#check (exact_pair_budget : ∀ (N H : ℕ) (V S : Finset ℕ), 0 < N → Bounded V H →
    (∀ M ∈ S, 3 ≤ M ∧ N ≤ M ∧ M < 2 * N ∧ Free V M) →
    2 * ((edges V S (fun x y => x + y)).card + (edges V S (fun x y => y - x)).card) +
      ∑ M ∈ S, M.totient ≤ ∑ M ∈ S, (K N V M + 2 * (eligible V M).card))

#check (window_budget : ∀ (P Q : ℕ) (ε : ℝ), 5 ≤ P → 0 < ε → ε ≤ 1 → 4 ≤ ε * (P + 1) →
    0 < Q → (∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q) →
    ∃ c : ℝ, ∀ (N H : ℕ) (V : Finset ℕ), 3 ≤ N → Bounded V H → V.card ≤ N →
      let T := (Ico N (2 * N)).filter fun m : ℕ => (2 - ε) * N < m
      let S := T.filter fun m => m.Coprime Q ∧ Free V m
      2 * ((edges V S (fun x y => x + y)).card + (edges V S (fun x y => y - x)).card : ℝ) ≤
        (∑ M ∈ T, K N V M : ℕ) + (Q.totient : ℝ) / Q * ε^2 * N^2 + c * N)

#check (zero_bands : ∀ N M : ℕ, 0 < M →
    (N ≤ M → M < 2 * N → K N ((Ico 1 (2 * N)).filter Odd) M = 0) ∧
    (M ≤ 2 * N → K N (Ioc N (2 * N)) M = 0) ∧
    (M ≤ 2 * N ∨ Even M ∧ M ≤ 4 * N → K N ((Ioc N (2 * N)).image (fun x => 2 * x)) M = 0) ∧
    (2 * M ≤ 3 * N ∨ 2 * N < M ∧ M ≤ 3 * N → K N (Ioc (2 * N) (3 * N)) M = 0))
