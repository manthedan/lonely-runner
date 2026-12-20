module
import Challenge

open Finset MeasureTheory
open scoped Classical
namespace WindowForcing

#check (nearest_integer : ∀ (N : ℕ) (V : Finset ℕ) (t : ℝ),
    Clear N V t ↔ ∀ v ∈ V, 1 / (N : ℝ) < |v * t - round (v * t)|)

#check (weak_measure : ∀ {H : ℕ} {V : Finset ℕ}, Bounded V H → ∀ (N : ℕ),
    miss N V = volume.real {t ∈ Set.Ioc (0 : ℝ) 1 | ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * t - round (v * t)|})

#check (exact_zero : ∀ {N H M : ℕ} {V : Finset ℕ}, 0 < N → 0 < H → 0 < M → Bounded V H →
    miss N V = 0 → K N V M = 0)

#check (weak_iff_strict : ∀ {N M : ℕ}, 0 < N → 0 < M → ¬ N ∣ M → ∀ (b : ℕ) (V : Finset ℕ),
    (Clear N V (b / (M : ℝ)) ↔ ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))|))

#check (band_law : ∀ {N M b s : ℕ} {V : Finset ℕ}, 0 < N → 0 < M → (b : ZMod M) * s = 1 →
    (Clear N V (b / (M : ℝ)) ↔ Avoid N V M s))

#check (strip_count : ∀ {N H M : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    K N V M = 2 * ((halves M).filter fun a => gap V a ∧ M - 2 * a ∉ V ∧ M - a ∉ V).card)

#check (strip_reductions : ∀ {N H M a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    a ∈ halves M →
    (H + 2 * a < M → (Avoid N V M a ↔ gap V a)) ∧
    (H + a < M → (Avoid N V M a ↔ gap V a ∧ M - 2 * a ∉ V)) ∧
    (H < 2 * a → (Avoid N V M a ↔ a ∉ V ∧ M - 2 * a ∉ V ∧ M - a ∉ V)))

#check (ladder : ∀ {N H M s : ℕ} {V : Finset ℕ}, 0 < N → Bounded V H → H + (M / N) * s < M →
    s.Coprime M →
    (Clear N V (invRep M s / (M : ℝ)) ↔ ∀ j ∈ Icc 1 (M / N), j * s ∉ V))

#check (top_fullness : ∀ {N H v a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H (2 * a + v) →
    0 < v → a.Coprime v → H + a < 2 * a + v → gap V a → K N V (2 * a + v) = 0 → v ∈ V)

#check (missing_difference : ∀ {N H x y : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → H < 2 * y → y < x →
    y.Coprime x → strip N H (x + y) → x ∉ V → y ∉ V → x - y ∉ V →
    0 < K N V (x + y))

#check (doubling_minimum : ∀ (n : ℕ),
    Covers (oddVal n) n ∧ low (oddVal n) n = T n ∧
    (∀ V, Covers V n → T n ≤ low V n) ∧ T n + T (n / 2) = n / 2 ∧
    (n : ℝ) / 3 - (↑(Nat.log 2 n) + 1) / 4 - 2 / 3 ≤ T n)

#check (doubling_error : ∀ (n : ℕ),
    2 * n ≤ 6 * T n + Nat.log 2 n + 2 ∧ 6 * T n ≤ 2 * n + Nat.log 2 n + 1)

#check (cover_with_holes : ∀ (V : Finset ℕ) (n : ℕ),
    T n ≤ low V n + (holes V (n / 2)).card)

#check (pair_witnesses : ∀ {N H M : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    2 * ((holes V M).filter fun a => H + 2 * a < M ∧ a.Coprime M).card ≤ K N V M)

#check (pair_forcing : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H →
    (∀ M, strip N H M → K N V M = 0) →
    (∀ a, 0 < a → H + 3 * a < 3 * N → ¬ gap V a) ∧
    (∀ p, Nat.Prime p → strip N H p → ∀ a, 0 < a → H + 2 * a < p → ¬ gap V a))

#check (pair_cost : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → ∀ {η : ℝ}, 0 < η →
    η ≤ 1 / 2 → ∀ (Y : ℕ),
    4 * η / (9 * (N : ℝ) ^ 2) * (↑(∑ a ∈ holes V Y, (pool N H a η).card) : ℝ) ≤ miss N V)

#check (doubling_forcing : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 2 * N - 1 ≤ H → H + 16 ≤ 3 * N →
    Bounded V H →
    let κ := (3 * (N : ℝ) - H) / N
    let Y := ⌊κ * N / 8⌋₊
    (T (2 * Y) : ℝ) - N * Real.sqrt (36 * miss N V / (5 * κ)) ≤ low V (2 * Y))

#check (half_witness : ∀ {N H b a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → 0 < b → b ∉ V →
    H < 2 * a → strip N H (2 * a + b) →
    (Avoid N V (2 * a + b) a ↔ a ∉ V ∧ a + b ∉ V))

#check (half_law : ∀ {N H b : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → 0 < b → b ∉ V →
    (∀ M, strip N H M → K N V M = 0) →
    (∀ a ∈ tests N H b 0, a ∈ V ∨ a + b ∈ V) ∧
    (tests N H b 0).card ≤ 2 * (V.filter fun v => H < 2 * v ∧ 2 * v < 3 * N + b).card)

#check (half_budget : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → ∀ {η : ℝ}, 0 < η →
    η ≤ 1 / 2 →
    4 * η / (9 * (N : ℝ) ^ 2) * ↑(∑ b ∈ Ico 1 (3 * N) \ V, deficit V (tests N H b η) b) ≤ miss N V)

#check (doubles_edge : ∀ {N b a : ℕ}, b % 2 = 1 → b < N → a ∈ tests N (2 * N) b 0 →
    let V := (Ioc 0 N).image (fun i => 2 * i)
    a ∈ V ↔ a + b ∉ V)

#check (doubles_sharp : ∀ (q : ℕ),
    let N := 4 * q + 2
    let V := (Ioc 0 N).image (fun i => 2 * i)
    (tests N (2 * N) 1 0).card = 2 * (V.filter fun v => 2 * N < 2 * v ∧ 2 * v < 3 * N + 1).card)

#check (four_windows : ∀ {N H m : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    H < 2 * m → m ∉ V → ∀ {X : ℕ}, 2 * X ≤ m + 1 →
    2 * u m X ≤ 2 * windows V m X + K N V m ∧
    2 * windows V m X + m.totient ≤ 2 * u m X + 2 * V.card + K N V m)

#check (additive_pairs : ∀ {N H m : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    H < 2 * m → m ∉ V →
    coll V m ≤ pairs V m ∧ pairs V m ≤ 2 * coll V m ∧
    2 * coll V m + m.totient = K N V m + 2 * (eligible V m).card ∧
    2 * coll V m + m.totient ≤ K N V m + 2 * V.card)

#check (three_windows : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * u m (n + 1) ≤ 2 * W + K N V m ∧
    2 * W + m.totient ≤ 2 * u m (n + 1) + 2 * V.card + K N V m)

#check (middle_cover : ∀ (V : Finset ℕ) (m n : ℕ),
    (J m n).card ≤ (V ∩ Ico (m - n) m).card + (V ∩ J m n).card +
      ((J m n).filter (gap V)).card)

#check (middle_free : ∀ {N H m a n : ℕ} {V : Finset ℕ}, Bounded V H → m < 2 * N → 5 * H < 6 * m →
    m + n = H → a ∈ J m n →
    H < 3 * a ∧ a < N ∧ (gap V a ↔ Free V a) ∧ (gap V a → K N V a = a.totient))

#check (top_budget : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    2 * ((V ∩ Ioc m H).card + T n + ((J m n).card - (V ∩ J m n).card -
      ((J m n).filter (gap V)).card)) + m.totient ≤
      2 * (n + (holes V (n / 2)).card + V.card) + K N V m)

#check (conservation : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * n ≤ 2 * W + 2 * (m - m.totient) + K N V m ∧
    2 * W ≤ 2 * n + (2 * V.card - m.totient) + K N V m)

#check (parity_threshold : ∀ {N H p : ℕ}, H < 3 * N → p ≤ H →
    ((H - p) / 2 ≤ (3 * N - 1 - H) / 3 ↔ 5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2)))

#check (two_thirds : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → 2 * N - 1 ≤ H →
    H < 3 * N → p.Prime → 2 * H < 3 * p → p < 2 * N → p < H → p ∉ V → miss N V = 0 →
    5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2) →
    let n := H - p
    2 * ((V ∩ Ioc p H).card + T n) + (p - 1) ≤ 2 * (n + N) ∧
    ((V ∩ Ioc p H).card : ℝ) ≤ 2 * n / 3 + (2 * (N : ℝ) - p + 1) / 2 +
      ((Nat.log 2 n : ℝ) + 1) / 4 + 2 / 3)

#check (density_bound : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → 2 * N - 1 ≤ H →
    H < 3 * N → p.Prime → 2 * H < 3 * p → p < 2 * N → p ∉ V → miss N V = 0 →
    5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2) →
    ∀ {ε : ℝ}, 0 < ε → 16 ≤ H - p → 16 ≤ ε ^ 2 * ↑(H - p) → 2 * (N : ℝ) - p ≤ ε * ↑(H - p) →
    ((V ∩ Ioc p H).card : ℝ) / ↑(H - p) ≤ 2 / 3 + ε)

#check (three_primes : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → ∀ {q r : ℕ},
    p.Prime → q.Prime → r.Prime → p < q → q < r → 2 * N + H ≤ 2 * p → r < 2 * N →
    (∀ M ∈ Ico 1 N ∪ {p, q, r}, K N V M = 0) →
    Ico 1 N ⊆ V)

#check (rigidity_cost : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → V.card ≤ N →
    ∀ {q r : ℕ}, p.Prime → q.Prime → r.Prime → p < q → q < r → 2 * N + H ≤ 2 * p → r < 2 * N →
    Ico 1 N ⊆ V ∨ 1 / (2 * (N : ℝ) ^ 3) ≤ miss N V)

#check (one_prime : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card < N → p.Prime →
    2 * N + H < 2 * p → p < 2 * N →
    ∃ b M : ℕ, 0 < M ∧ (M ≤ N ∨ M = p) ∧ b.Coprime M ∧
      ∀ v ∈ V, 1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))|)
