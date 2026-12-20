module
public import BandLaws

public section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws

-- Rational witnesses and Lebesgue measure
theorem nearest_integer : ∀ (N : ℕ) (V : Finset ℕ) (t : ℝ),
    Clear N V t ↔ ∀ v ∈ V, 1 / (N : ℝ) < |v * t - round (v * t)| := by
  exact distance_iff

theorem integer_distance : ∀ (N M b : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (Clear N V (b / (M : ℝ)) ↔ ∀ v ∈ V, ∀ k : ℤ, M < N * ((v : ℤ) * b - k * M).natAbs) := by
  exact fun _ _ b V n m => integer_test n m V b

theorem weak_survivors : ∀ (N H : ℕ) (V : Finset ℕ), Bounded V H →
    miss N V = volume.real {t ∈ Set.Ioc (0 : ℝ) 1 | ∀ v ∈ V,
      1 / (N : ℝ) ≤ |v * t - round (v * t)|} := by
  exact fun N _ _ h => weak_eq h N

theorem witness_density : ∀ (N H : ℕ) (V : Finset ℕ), 2 ≤ N → N ≤ H →
    V.Nonempty → Bounded V H →
    let s := (total N V (2 * H) : ℝ) / H^2
    s^2 / 24 ≤ miss N V ∧ miss N V ≤ 4 * Real.sqrt s ∧
      (miss N V = 0 ↔ total N V (2 * H) = 0) := by
  exact fun N _ _ hn hh hv h => ⟨lower (by omega) hh hv h, upper (by omega) hv h N,
    zero_iff (by omega) hh hv h⟩

theorem robust_transfer : ∀ (N H D : ℕ) (V : Finset ℕ), 0 < N → 0 < H → 0 < D →
    Bounded V H →
    2 * ∑ M ∈ Icc 1 D, weight N H D M * K N V M ≤ miss N V := by
  exact fun _ _ _ _ => transfer_all

-- Modular characterization and short lists of lifts
theorem band_law : ∀ (N M b s : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (b : ZMod M) * s = 1 → (Clear N V (b / (M : ℝ)) ↔ Avoid N V M s) := by
  exact fun _ _ _ _ _ => band_iff

theorem inverse_count : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    K N V M = ((units M).filter (Avoid N V M)).card := by
  exact fun _ _ V n m => count_avoid n m V

theorem blocked_or_zero_band : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M →
    (¬ Free V M → K N V M = 0) ∧ (M < N → Free V M → K N V M = M.totient) := by
  exact fun _ _ _ hn hm => ⟨blocked hn hm, zero_band hm⟩

theorem gcd_safety : ∀ M s v j : ℕ, 0 < M → s.Coprime M →
    fold M v = fold M (j * s) → v.gcd M = j.gcd M := by
  exact fun _ _ _ _ => gcd_safe

theorem band_count : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 0 < M → Free V M →
    M.totient ≤ K N V M + 2 * (M / N) * (V.filter fun v => v.gcd M ≤ M / N).card := by
  exact fun _ _ _ => obstruction

theorem first_band : ∀ (N M s : ℕ) (V : Finset ℕ), 0 < N → N ≤ M → M < 2 * N →
    (Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V, fold M v ≠ fold M s) := by
  exact fun _ _ _ _ => first

theorem second_band : ∀ (N M s : ℕ) (V : Finset ℕ), 0 < N → 2 * N ≤ M → M < 3 * N →
    (Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V,
      fold M v ≠ fold M s ∧ fold M v ≠ fold M (2 * s)) := by
  exact fun _ _ _ _ => second

theorem four_set : ∀ (N H x z : ℕ) (V : Finset ℕ), Bounded V H → 0 < x → 0 < z →
    x.Coprime z → H < 2 * x + z → 2 * N ≤ 2 * x + z → 2 * x + z < 3 * N →
    x.Coprime (2 * x + z) ∧ (Avoid N V (2 * x + z) x ↔ x ∉ V ∧ 2 * x ∉ V ∧ z ∉ V ∧ x + z ∉ V) := by
  exact fun _ _ _ _ _ h p q c l a b => ⟨by rw [add_comm]; exact (Nat.coprime_add_mul_right_right ..).mpr c,
    four h p q rfl l a b⟩

theorem extended_mediant : ∀ (N H x y : ℕ) (V : Finset ℕ), Bounded V H → 0 < x → x < y →
    x.Coprime y → H < 2 * x + y → N ≤ x + y → x + y < 2 * N →
    x.Coprime (x + y) ∧ (Avoid N V (x + y) x ↔ x ∉ V ∧ y ∉ V ∧ x + y ∉ V) := by
  exact fun _ _ _ _ _ h p q c l a b => ⟨by rw [add_comm]; exact Nat.coprime_add_self_right.mpr c,
    mediant h p q rfl l a b⟩

theorem schur_count : ∀ (N H : ℕ) (V : Finset ℕ) (P : Finset (ℕ × ℕ)), Bounded V H →
    (∀ p ∈ P, 0 < p.1 ∧ p.1 < p.2 ∧ p.1.Coprime p.2 ∧ p.1 + p.2 ∈ Ico N (2 * N) ∧
      H < 2 * p.1 + p.2 ∧ p.1 ∉ V ∧ p.2 ∉ V ∧ p.1 + p.2 ∉ V) →
    2 * P.card ≤ ∑ M ∈ Ico N (2 * N), K N V M := by
  exact fun _ _ _ P h => schur h P

-- Folds, walls and translation
theorem collisions : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M → M < 2 * N →
    Free V M → K N V M + 2 * (occupied V M).card = M.totient ∧
    2 * coll V M + M.totient = K N V M + 2 * (eligible V M).card ∧
    ((halves M).filter fun x => mult V M x ≠ 1).card ≤ K N V M / 2 + coll V M ∧
    (repeated V M).card ≤ 2 * coll V M := by
  exact fun _ _ V n m a b f => ⟨(collision n m a b f).1, (collision n m a b f).2,
    defect n m a b f, repeated_bound m V⟩

theorem parity_law : ∀ (N M : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M → M < 2 * N →
    Even M → ¬ Free V M ∨ M.totient - 2 * (V.filter Odd).card ≤ K N V M := by
  exact fun _ _ _ => parity

theorem blocking_lifts : ∀ (H M : ℕ) (V : Finset ℕ), Bounded V H →
    (H < 3 * M → (Free V M ↔ M ∉ V ∧ 2 * M ∉ V)) ∧ (H < 2 * M → (Free V M ↔ M ∉ V)) := by
  exact fun _ _ _ h => ⟨free_triple h, free_double h⟩

theorem divisor_walls : ∀ (N M d : ℕ) (V : Finset ℕ), 0 < N → 3 ≤ M → N ≤ M →
    M < 2 * N → Free V M → d ∣ M → M.totient - 2 * (eligible V d).card ≤ K N V M ∧
    (3 ≤ d → (∑ x ∈ halves d, 2 * (M.totient / d.totient - mult V d x)) ≤ K N V M) := by
  exact fun _ _ _ _ n m a b f h => ⟨divisor_wall n m a b f h, fun d => wall n m a b f d h⟩

theorem summed_wall : ∀ (N d : ℕ) (V : Finset ℕ), 3 ≤ N →
    (∑ M ∈ Ico N (2 * N) with d ∣ M ∧ Free V M, (M.totient - 2 * (eligible V d).card)) ≤
      ∑ M ∈ Ico N (2 * N), K N V M := by
  exact fun _ d V hn => wall_sum hn V d

theorem translation : ∀ (N H A B C : ℕ) (V : Finset ℕ), Bounded V H → A + C = 2 * B →
    3 ≤ A → 3 ≤ B → 2 * H < 3 * B → 2 * H < 3 * C → N ≤ C → C < 2 * N → Free V C →
    (∀ z, Shift V H A B C z →
      (∀ w ∈ Icc 1 H, fold C w = fold C (z + C - A) →
        w = z + C - A ∨ w + A = z ∨ w + z = A ∨ w + z = 2 * B) ∧
      (z ∈ repeated V A ∨ z ∈ repeated V B ∨ Avoid N V C (z + C - A))) ∧
    (V.filter (Shift V H A B C)).card ≤ 2 * coll V A + 2 * coll V B + 2 * K N V C := by
  exact fun _ _ _ _ _ _ h e a b p q l r f =>
    ⟨fun _ g => ⟨fun _ hw => candidates e p q (h _ g.1).2 (mem_Icc.mp hw) g.2.2.1 rfl g.2.1,
      shift_alternative h e a b p q l r f g⟩, shift_bound h e a b p q l r f⟩

-- Missing low speeds
theorem charging : ∀ (N H u : ℕ) (V S : Finset ℕ), Bounded V H → u ∉ V →
    (∀ M ∈ S, N + u < M ∧ M < 2 * N) →
    S.card ≤ 3 * capacity N (H + u) * (top N V).card + unc N V S u := by
  exact fun _ _ _ _ S h g => third_general h g S

theorem capacity_bounds : ∀ N L : ℕ, 0 < N →
    (L ≤ 3 * N → capacity N L ≤ 1) ∧ capacity N L ≤ ⌈L / (2 * (N : ℝ))⌉₊ := by
  exact fun _ L n => ⟨slots_low n, slots_ceil n L⟩

theorem charging_sum : ∀ (N : ℕ) (V U : Finset ℕ) (S : ℕ → Finset ℕ), 3 ≤ N →
    (∀ u ∈ U, ∀ M ∈ S u, M ∈ Ico N (2 * N) ∧ u.Coprime M ∧ 2 * u < M) →
    2 * (∑ u ∈ U, unc N V (S u) u) ≤ ∑ M ∈ U.biUnion S, K N V M := by
  exact fun _ V U S hn => unc_sum hn V U S

theorem one_third_law : ∀ (N H : ℕ) (V : Finset ℕ), 3 ≤ N → Bounded V H →
    H < 3 * N → 1 ∉ V → miss N V = 0 → N - 2 ≤ 3 * (top N V).card := by
  exact fun _ _ _ => one_third

theorem fixed_height : ∀ (N H u : ℕ) (C : ℝ) (V S : Finset ℕ), 0 < N → Bounded V H →
    (H : ℝ) ≤ C * N → u ∉ V → 2 * u < N → (∀ M ∈ S, N + u < M ∧ M < 2 * N) →
    S.card ≤ 3 * ⌈(2 * C + 1) / 4⌉₊ * (top N V).card + unc N V S u := by
  exact fun _ _ _ _ _ S n h g p l => fixed_third n h g p l S

-- Upper bands and coprime edges
theorem totient_average : ∀ U : ℕ, 1 ≤ factor U ∧ factor U < 2 ∧
    (∑ n ∈ Ioc 0 U, (n : ℝ) / n.totient) ≤ factor U * U := by
  exact fun U => ⟨(factor_bounds U).1, (factor_bounds U).2, average U⟩

theorem automatic_witness : ∀ (N C M u : ℕ) (V : Finset ℕ), Bounded V (C * N) →
    0 < N → C * N + C * u < M → M < (C + 1) * N → 0 < u → u.Coprime M →
    Disjoint (multiples C u) V → Avoid N V M u := by
  exact fun _ _ _ _ _ h n a b p _ => automatic h n a b p

theorem automatic_count : ∀ (N C L U : ℕ) (V S : Finset ℕ), Bounded V (C * N) →
    0 < N → 0 < C → C * U ≤ L → L < N →
    (∀ u ∈ S, u ∈ Icc 1 U ∧ Disjoint (multiples C u) V) →
    (∑ u ∈ S, ((Ioo (C * N + L) ((C + 1) * N)).filter fun M => u.Coprime M).card ≤
      ∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M) ∧
    ((N : ℝ) - L - 1) * ((S.card : ℝ)^2 / (factor U * U)) - U * (1 + Real.log U) ≤
      ((∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M : ℕ) : ℝ) := by
  exact fun _ _ _ _ _ S h n c l t g => ⟨small_count h n c l t S g, quadratic h n c l t S g⟩

theorem disjoint_multiples : ∀ C D x y : ℕ, (∀ p : ℕ, p.Prime → p ≤ C → p ∣ D) →
    x.Coprime D → y.Coprime D → x ≠ y → Disjoint (multiples C x) (multiples C y) := by
  exact fun _ _ _ _ => rough_disjoint

theorem small_speed_count : ∀ (C D L U : ℕ) (V : Finset ℕ), 0 < D →
    (∀ p : ℕ, p.Prime → p ≤ C → p ∣ D) → C * U ≤ L →
    (U : ℝ) * D.totient / D - 2^D.primeFactors.card - (V ∩ Icc 1 L).card ≤
      (((eligible (Icc 1 U) D).filter fun u => Disjoint (multiples C u) V).card : ℝ) := by
  exact fun _ _ _ _ V d h l => rough_lower d h l V

theorem exact_pair_budget : ∀ (N H : ℕ) (V S : Finset ℕ), 0 < N → Bounded V H →
    (∀ M ∈ S, 3 ≤ M ∧ N ≤ M ∧ M < 2 * N ∧ Free V M) →
    2 * ((edges V S (fun x y => x + y)).card + (edges V S (fun x y => y - x)).card) +
      ∑ M ∈ S, M.totient ≤ ∑ M ∈ S, (K N V M + 2 * (eligible V M).card) := by
  exact fun _ _ _ S n h => pair_budget n h S

theorem window_budget : ∀ (P Q : ℕ) (ε : ℝ), 5 ≤ P → 0 < ε → ε ≤ 1 → 4 ≤ ε * (P + 1) →
    0 < Q → (∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q) →
    ∃ c : ℝ, ∀ (N H : ℕ) (V : Finset ℕ), 3 ≤ N → Bounded V H → V.card ≤ N →
      let T := (Ico N (2 * N)).filter fun m : ℕ => (2 - ε) * N < m
      let S := T.filter fun m => m.Coprime Q ∧ Free V m
      2 * ((edges V S (fun x y => x + y)).card + (edges V S (fun x y => y - x)).card : ℝ) ≤
        (∑ M ∈ T, K N V M : ℕ) + (Q.totient : ℝ) / Q * ε^2 * N^2 + c * N := by
  exact fun _ _ _ => epsilon_budget

theorem zero_bands : ∀ N M : ℕ, 0 < M →
    (N ≤ M → M < 2 * N → K N ((Ico 1 (2 * N)).filter Odd) M = 0) ∧
    (M ≤ 2 * N → K N (Ioc N (2 * N)) M = 0) ∧
    (M ≤ 2 * N ∨ Even M ∧ M ≤ 4 * N → K N ((Ioc N (2 * N)).image (fun x => 2 * x)) M = 0) ∧
    (2 * M ≤ 3 * N ∨ 2 * N < M ∧ M ≤ 3 * N → K N (Ioc (2 * N) (3 * N)) M = 0) := by
  exact fun _ _ m => ⟨odds_zero, middle_zero m, doubled_zero m, high_zero m⟩
