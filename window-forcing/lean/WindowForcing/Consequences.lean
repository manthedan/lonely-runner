module
public import WindowForcing.Forcing
public import WindowForcing.Half
public import WindowForcing.Top
public import WindowForcing.Pairs
public import WindowForcing.Primes

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma ladder_clear (hn : 0 < N) (hV : Bounded V H) (h : H + (M / N) * s < M)
    (c : s.Coprime M) :
    Clear N V (invRep M s / (M : ℝ)) ↔ ∀ j ∈ Icc 1 (M / N), j * s ∉ V := by
  exact (band_iff hn (by omega) ((mul_comm ..).trans (inv_eq c))).trans (ladder_iff hV h)

lemma min_cover (n : ℕ) : Covers (oddVal n) n ∧ low (oddVal n) n = T n ∧
    (∀ V, Covers V n → T n ≤ low V n) ∧ T n + T (n / 2) = n / 2 ∧
    (n : ℝ) / 3 - (↑(Nat.log 2 n) + 1) / 4 - 2 / 3 ≤ T n := by
  refine ⟨optimal n,?_, fun _ h => cover_min h, recursion n, third n⟩
  unfold low T
  rw [inter_eq_left.mpr (show oddVal n ⊆ Ioc 0 n from filter_subset ..)]

lemma forced (hn : 3 ≤ N) (hl : 2 * N - 1 ≤ H) (hr : H + 16 ≤ 3 * N) (hV : Bounded V H) :
    let κ := (3 * (N : ℝ) - H) / N
    let Y := ⌊κ * N / 8⌋₊
    (T (2 * Y) : ℝ) - N * Real.sqrt (36 * miss N V / (5 * κ)) ≤ low V (2 * Y) := by
  let κ := (3 * (N : ℝ) - H) / N
  have en : 0 < N := by omega
  have ek : κ = (↑(3 * N - H) : ℝ) / N := by
    rw [Nat.cast_sub (by omega : H ≤ 3 * N)]
    push_cast; rfl
  have eq : ⌊κ * N / 8⌋₊ = (3 * N - H) / 8 := by
    rw [ek, div_mul_cancel₀ _ (by positivity), Nat.floor_eq_iff (by positivity)]
    rw [le_div_iff₀ (by norm_num), div_lt_iff₀ (by norm_num)]
    exact_mod_cast (show (3 * N - H) / 8 * 8 ≤ 3 * N - H ∧ 3 * N - H < ((3 * N - H) / 8 + 1) * 8 by omega)
  dsimp only
  rw [eq]
  exact quantified hn hl hr hV ek

lemma pair_count (hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H M) :
    2 * ((holes V M).filter fun a => H + 2 * a < M ∧ a.Coprime M).card ≤ K N V M := by
  rw [signs hn g]
  apply Nat.mul_le_mul_left
  apply card_le_card
  intro a ha
  obtain ⟨t, l, c⟩ := mem_filter.mp ha
  have f : a ∈ halves M := half_mem.mpr ⟨c, by omega⟩
  exact mem_filter.mpr ⟨f, ((split_forms hn hV g f).1 l).mpr (mem_filter.mp t).2⟩

lemma exact_pairs (hn : 3 ≤ N) (hV : Bounded V H)
    (e : ∀ M, strip N H M → K N V M = 0) :
    (∀ a, 0 < a → H + 3 * a < 3 * N → ¬ gap V a) ∧
    (∀ p, Nat.Prime p → strip N H p → ∀ a, 0 < a → H + 2 * a < p → ¬ gap V a) := by
  refine ⟨fun _ => exact_hit hn hV e,?_⟩
  intro p hp g a l r
  exact pair_hit hn hV g r (Nat.coprime_of_lt_prime l.ne' (by omega) hp).symm (e _ g)

lemma weak_strict (hn : 0 < N) (hm : 0 < M) (h : ¬ N ∣ M) (b : ℕ) (V : Finset ℕ) :
    Clear N V (b / (M : ℝ)) ↔ ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))| := by
  rw [distance_iff]
  refine ⟨fun g _ hv => (g _ hv).le,?_⟩
  intro g v hv
  apply (g v hv).lt_of_ne
  generalize round (v * (b / (M : ℝ))) = k
  intro e
  rw [← mul_div_assoc, div_sub' (by positivity : (M : ℝ) ≠ 0), abs_div,
    abs_of_pos (by positivity : 0 < (M : ℝ)), div_eq_div_iff (by positivity) (by positivity),
    one_mul] at e
  apply h
  refine ⟨((v : ℤ) * b - M * k).natAbs,?_⟩
  rw [← Nat.cast_inj (R := ℝ), Nat.cast_mul,← Int.cast_natCast (R := ℝ) (Int.natAbs _),
    Int.natCast_natAbs]
  push_cast
  rwa [mul_comm (N : ℝ)]

lemma log_sq (n : ℕ) (h : 16 ≤ n) : Nat.log 2 n ^ 2 ≤ n := by
  have g : ∀ k : ℕ, 4 ≤ k → k ^ 2 ≤ 2 ^ k := by
    intro k hk
    induction k, hk using Nat.le_induction with
    | base => decide
    | succ k hk ih =>
      rw [pow_succ 2 k]
      nlinarith
  exact (g _ (Nat.le_log_of_pow_le (by decide) h)).trans (Nat.pow_log_le_self _ (by omega))

lemma density_eps (hn : 3 ≤ N) (hV : Bounded V H) (size : V.card ≤ N) (hl : 2 * N - 1 ≤ H)
    (hr : H < 3 * N) (hp : p.Prime) (h : 2 * H < 3 * p) (r : p < 2 * N) (hm : p ∉ V)
    (e : miss N V = 0) (t : 5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2)) {ε : ℝ} (he : 0 < ε)
    (l : 16 ≤ H - p) (a : 16 ≤ ε ^ 2 * ↑(H - p)) (b : 2 * (N : ℝ) - p ≤ ε * ↑(H - p)) :
    ((V ∩ Ioc p H).card : ℝ) / ↑(H - p) ≤ 2 / 3 + ε := by
  let n := H - p
  have f : 16 ≤ (n : ℝ) := by exact_mod_cast l
  have g : (Nat.log 2 n : ℝ) ^ 2 ≤ n := by exact_mod_cast log_sq n l
  have y : 16 * (n : ℝ) ≤ (ε * n) ^ 2 := by
    rw [mul_pow, pow_two (n : ℝ),← mul_assoc]
    exact mul_le_mul_of_nonneg_right a (by positivity)
  have x : 4 * (Nat.log 2 n : ℝ) ≤ ε * n := by
    apply le_of_sq_le_sq _ (by positivity)
    nlinarith
  have w : 16 ≤ ε * n := by
    apply le_of_sq_le_sq _ (by positivity)
    linarith
  rw [div_le_iff₀ (by exact lt_of_lt_of_le (by norm_num) f)]
  have d := (density hn hV size hl hr hp h r (by omega) hm e t).2
  unfold n at x w
  linarith

lemma missing_diff (hn : 3 ≤ N) (hV : Bounded V H) (l : H < 2 * y) (r : y < x)
    (c : y.Coprime x) (g : strip N H (x + y)) (hx : x ∉ V) (hy : y ∉ V)
    (d : x - y ∉ V) : 0 < K N V (x + y) := by
  have f : y ∈ halves (x + y) := half_mem.mpr
    ⟨Nat.coprime_add_self_right.mpr c, by omega⟩
  apply witness_pos (by omega) (by omega) (mem_filter.mp f).1
  apply ((split_forms hn hV g f).2.2 l).mpr
  rw [show x + y - 2 * y = x - y by omega, Nat.add_sub_cancel]
  exact ⟨hy, d, hx⟩
