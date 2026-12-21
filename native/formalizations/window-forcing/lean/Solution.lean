module
public import WindowForcing

public section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing

theorem nearest_integer : ∀ (N : ℕ) (V : Finset ℕ) (t : ℝ),
    Clear N V t ↔ ∀ v ∈ V, 1 / (N : ℝ) < |v * t - round (v * t)| := by
  intro N V t
  exact distance_iff N V t

theorem weak_measure : ∀ {H : ℕ} {V : Finset ℕ}, Bounded V H → ∀ (N : ℕ),
    miss N V = volume.real {t ∈ Set.Ioc (0 : ℝ) 1 | ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * t - round (v * t)|} := by
  intro H V hV N
  exact weak_eq hV N

theorem exact_zero : ∀ {N H M : ℕ} {V : Finset ℕ}, 0 < N → 0 < H → 0 < M → Bounded V H →
    miss N V = 0 → K N V M = 0 := by
  intro N H M V hn hh hm hV e
  exact zero_of_exact hn hh hm hV e

theorem weak_iff_strict : ∀ {N M : ℕ}, 0 < N → 0 < M → ¬ N ∣ M → ∀ (b : ℕ) (V : Finset ℕ),
    (Clear N V (b / (M : ℝ)) ↔ ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))|) := by
  intro N M hn hm h b V
  exact weak_strict hn hm h b V

theorem band_law : ∀ {N M b s : ℕ} {V : Finset ℕ}, 0 < N → 0 < M → (b : ZMod M) * s = 1 →
    (Clear N V (b / (M : ℝ)) ↔ Avoid N V M s) := by
  intro N M b s V hn hm hi
  exact band_iff hn hm hi

theorem strip_count : ∀ {N H M : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    K N V M = 2 * ((halves M).filter fun a => gap V a ∧ M - 2 * a ∉ V ∧ M - a ∉ V).card := by
  intro N H M V hn hV g
  exact count_strip hn hV g

theorem strip_reductions : ∀ {N H M a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    a ∈ halves M →
    (H + 2 * a < M → (Avoid N V M a ↔ gap V a)) ∧
    (H + a < M → (Avoid N V M a ↔ gap V a ∧ M - 2 * a ∉ V)) ∧
    (H < 2 * a → (Avoid N V M a ↔ a ∉ V ∧ M - 2 * a ∉ V ∧ M - a ∉ V)) := by
  intro N H M a V hn hV g ha
  exact split_forms hn hV g ha

theorem ladder : ∀ {N H M s : ℕ} {V : Finset ℕ}, 0 < N → Bounded V H → H + (M / N) * s < M →
    s.Coprime M →
    (Clear N V (invRep M s / (M : ℝ)) ↔ ∀ j ∈ Icc 1 (M / N), j * s ∉ V) := by
  intro N H M s V hn hV h c
  exact ladder_clear hn hV h c

theorem top_fullness : ∀ {N H v a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H (2 * a + v) →
    0 < v → a.Coprime v → H + a < 2 * a + v → gap V a → K N V (2 * a + v) = 0 → v ∈ V := by
  intro N H v a V hn hV g hv c l e z
  exact top_fill hn hV g hv c l e z

theorem missing_difference : ∀ {N H x y : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → H < 2 * y → y < x →
    y.Coprime x → strip N H (x + y) → x ∉ V → y ∉ V → x - y ∉ V →
    0 < K N V (x + y) := by
  intro N H x y V hn hV l r c g hx hy d
  exact missing_diff hn hV l r c g hx hy d

theorem doubling_minimum : ∀ (n : ℕ),
    Covers (oddVal n) n ∧ low (oddVal n) n = T n ∧
    (∀ V, Covers V n → T n ≤ low V n) ∧ T n + T (n / 2) = n / 2 ∧
    (n : ℝ) / 3 - (↑(Nat.log 2 n) + 1) / 4 - 2 / 3 ≤ T n := by
  intro n
  exact min_cover n

theorem doubling_error : ∀ (n : ℕ),
    2 * n ≤ 6 * T n + Nat.log 2 n + 2 ∧ 6 * T n ≤ 2 * n + Nat.log 2 n + 1 := by
  intro n
  exact digits n

theorem cover_with_holes : ∀ (V : Finset ℕ) (n : ℕ),
    T n ≤ low V n + (holes V (n / 2)).card := by
  intro V n
  exact cover_error V n

theorem pair_witnesses : ∀ {N H M : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → strip N H M →
    2 * ((holes V M).filter fun a => H + 2 * a < M ∧ a.Coprime M).card ≤ K N V M := by
  intro N H M V hn hV g
  exact pair_count hn hV g

theorem pair_forcing : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H →
    (∀ M, strip N H M → K N V M = 0) →
    (∀ a, 0 < a → H + 3 * a < 3 * N → ¬ gap V a) ∧
    (∀ p, Nat.Prime p → strip N H p → ∀ a, 0 < a → H + 2 * a < p → ¬ gap V a) := by
  intro N H V hn hV e
  exact exact_pairs hn hV e

theorem pair_cost : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → ∀ {η : ℝ}, 0 < η →
    η ≤ 1 / 2 → ∀ (Y : ℕ),
    4 * η / (9 * (N : ℝ) ^ 2) * (↑(∑ a ∈ holes V Y, (pool N H a η).card) : ℝ) ≤ miss N V := by
  intro N H V hn hh hV η he hr Y
  exact pair_charge hn hh hV he hr Y

theorem doubling_forcing : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 2 * N - 1 ≤ H → H + 16 ≤ 3 * N →
    Bounded V H →
    let κ := (3 * (N : ℝ) - H) / N
    let Y := ⌊κ * N / 8⌋₊
    (T (2 * Y) : ℝ) - N * Real.sqrt (36 * miss N V / (5 * κ)) ≤ low V (2 * Y) := by
  intro N H V hn hl hr hV
  exact forced hn hl hr hV

theorem half_witness : ∀ {N H b a : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → 0 < b → b ∉ V →
    H < 2 * a → strip N H (2 * a + b) →
    (Avoid N V (2 * a + b) a ↔ a ∉ V ∧ a + b ∉ V) := by
  intro N H b a V _hn hV hb nb l g
  exact avoid_half _hn hV hb nb l g

theorem half_law : ∀ {N H b : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → 0 < b → b ∉ V →
    (∀ M, strip N H M → K N V M = 0) →
    (∀ a ∈ tests N H b 0, a ∈ V ∨ a + b ∈ V) ∧
    (tests N H b 0).card ≤ 2 * (V.filter fun v => H < 2 * v ∧ 2 * v < 3 * N + b).card := by
  intro N H b V hn hV hb nb e
  exact covered_half hn hV hb nb e

theorem half_budget : ∀ {N H : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → ∀ {η : ℝ}, 0 < η →
    η ≤ 1 / 2 →
    4 * η / (9 * (N : ℝ) ^ 2) * ↑(∑ b ∈ Ico 1 (3 * N) \ V, deficit V (tests N H b η) b) ≤ miss N V := by
  intro N H V hn hh hV η he hr
  exact half_cost hn hh hV he hr

theorem doubles_edge : ∀ {N b a : ℕ}, b % 2 = 1 → b < N → a ∈ tests N (2 * N) b 0 →
    let V := (Ioc 0 N).image (fun i => 2 * i)
    a ∈ V ↔ a + b ∉ V := by
  intro N b a h _l t
  exact even_edge h _l t

theorem doubles_sharp : ∀ (q : ℕ),
    let N := 4 * q + 2
    let V := (Ioc 0 N).image (fun i => 2 * i)
    (tests N (2 * N) 1 0).card = 2 * (V.filter fun v => 2 * N < 2 * v ∧ 2 * v < 3 * N + 1).card := by
  intro q
  exact sharp_half q

theorem four_windows : ∀ {N H m : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    H < 2 * m → m ∉ V → ∀ {X : ℕ}, 2 * X ≤ m + 1 →
    2 * u m X ≤ 2 * windows V m X + K N V m ∧
    2 * windows V m X + m.totient ≤ 2 * u m X + 2 * V.card + K N V m := by
  intro N H m V hn hV l r h hm X hx
  exact window_budget hn hV l r h hm hx

theorem additive_pairs : ∀ {N H m : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    H < 2 * m → m ∉ V →
    coll V m ≤ pairs V m ∧ pairs V m ≤ 2 * coll V m ∧
    2 * coll V m + m.totient = K N V m + 2 * (eligible V m).card ∧
    2 * coll V m + m.totient ≤ K N V m + 2 * V.card := by
  intro N H m V hn hV l r h hm
  exact pair_bounds hn hV l r h hm

theorem three_windows : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * u m (n + 1) ≤ 2 * W + K N V m ∧
    2 * W + m.totient ≤ 2 * u m (n + 1) + 2 * V.card + K N V m := by
  intro N H m n V hn hV l r h hm en
  exact conserve hn hV l r h hm en

theorem middle_cover : ∀ (V : Finset ℕ) (m n : ℕ),
    (J m n).card ≤ (V ∩ Ico (m - n) m).card + (V ∩ J m n).card +
      ((J m n).filter (gap V)).card := by
  intro V m n
  exact middle V m n

theorem middle_free : ∀ {N H m a n : ℕ} {V : Finset ℕ}, Bounded V H → m < 2 * N → 5 * H < 6 * m →
    m + n = H → a ∈ J m n →
    H < 3 * a ∧ a < N ∧ (gap V a ↔ Free V a) ∧ (gap V a → K N V a = a.totient) := by
  intro N H m a n V hV r h en ha
  exact zero_middle hV r h en ha

theorem top_budget : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    2 * ((V ∩ Ioc m H).card + T n + ((J m n).card - (V ∩ J m n).card -
      ((J m n).filter (gap V)).card)) + m.totient ≤
      2 * (n + (holes V (n / 2)).card + V.card) + K N V m := by
  intro N H m n V hn hV l r h hm en
  exact combined hn hV l r h hm en

theorem conservation : ∀ {N H m n : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → N ≤ m → m < 2 * N →
    2 * H < 3 * m → m ∉ V → m + n = H →
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * n ≤ 2 * W + 2 * (m - m.totient) + K N V m ∧
    2 * W ≤ 2 * n + (2 * V.card - m.totient) + K N V m := by
  intro N H m n V hn hV l r h hm en
  exact errors hn hV l r h hm en

theorem parity_threshold : ∀ {N H p : ℕ}, H < 3 * N → p ≤ H →
    ((H - p) / 2 ≤ (3 * N - 1 - H) / 3 ↔ 5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2)) := by
  intro N H p h l
  exact parity h l

theorem two_thirds : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → 2 * N - 1 ≤ H →
    H < 3 * N → p.Prime → 2 * H < 3 * p → p < 2 * N → p < H → p ∉ V → miss N V = 0 →
    5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2) →
    let n := H - p
    2 * ((V ∩ Ioc p H).card + T n) + (p - 1) ≤ 2 * (n + N) ∧
    ((V ∩ Ioc p H).card : ℝ) ≤ 2 * n / 3 + (2 * (N : ℝ) - p + 1) / 2 +
      ((Nat.log 2 n : ℝ) + 1) / 4 + 2 / 3 := by
  intro N H p V hn hV size hl hr hp h r l hm e t
  exact density hn hV size hl hr hp h r l hm e t

theorem density_bound : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → 2 * N - 1 ≤ H →
    H < 3 * N → p.Prime → 2 * H < 3 * p → p < 2 * N → p ∉ V → miss N V = 0 →
    5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2) →
    ∀ {ε : ℝ}, 0 < ε → 16 ≤ H - p → 16 ≤ ε ^ 2 * ↑(H - p) → 2 * (N : ℝ) - p ≤ ε * ↑(H - p) →
    ((V ∩ Ioc p H).card : ℝ) / ↑(H - p) ≤ 2 / 3 + ε := by
  intro N H p V hn hV size hl hr hp h r hm e t ε he l a b
  exact density_eps hn hV size hl hr hp h r hm e t he l a b

theorem three_primes : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card ≤ N → ∀ {q r : ℕ},
    p.Prime → q.Prime → r.Prime → p < q → q < r → 2 * N + H ≤ 2 * p → r < 2 * N →
    (∀ M ∈ Ico 1 N ∪ {p, q, r}, K N V M = 0) →
    Ico 1 N ⊆ V := by
  intro N H p V hn hV size q r hp hq hr pq qr h u z
  exact rigid hn hV size hp hq hr pq qr h u z

theorem rigidity_cost : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → 0 < H → Bounded V H → V.card ≤ N →
    ∀ {q r : ℕ}, p.Prime → q.Prime → r.Prime → p < q → q < r → 2 * N + H ≤ 2 * p → r < 2 * N →
    Ico 1 N ⊆ V ∨ 1 / (2 * (N : ℝ) ^ 3) ≤ miss N V := by
  intro N H p V hn hh hV size q r hp hq hr pq qr h u
  exact prime_cost hn hh hV size hp hq hr pq qr h u

theorem one_prime : ∀ {N H p : ℕ} {V : Finset ℕ}, 3 ≤ N → Bounded V H → V.card < N → p.Prime →
    2 * N + H < 2 * p → p < 2 * N →
    ∃ b M : ℕ, 0 < M ∧ (M ≤ N ∨ M = p) ∧ b.Coprime M ∧
      ∀ v ∈ V, 1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))| := by
  intro N H p V hn hV size hp h r
  exact lonely hn hV size hp h r
