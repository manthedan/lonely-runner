module
public import BandLaws.PrimeTail

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {A P Q : ℕ} {S : Finset ℕ} {ε : ℝ}

lemma bill_math {n r L e a : ℝ} (hn : 1 ≤ n) (he : 0 < ε) (he' : ε ≤ 1)
    (hr : 0 < r) (hr' : r ≤ 1) (g : 0 < e) (l : 0 ≤ L) (u : L ≤ ε * n + 1)
    (eq : a = r * ε^2 / (32 * e)) :
    r * L^2 / 2 + (e - 1) * L + (2 * n * r * L * (3 * ε / 16) + 2 * n * e * (a * (2 * n) + 1 / a)) ≤
      r * ε^2 * n^2 + (3 + 2 * e + 2 * e / a) * n := by
  have h : L ≤ 2 * n := by nlinarith
  have f : L^2 ≤ ε^2 * n^2 + 3 * n := by
    have z := (sq_le_sq₀ l (l.trans u)).mpr u
    nlinarith [mul_le_mul_of_nonneg_right he' (by linarith : 0 ≤ n)]
  have b : r * L^2 ≤ r * (ε^2 * n^2) + 3 * n := by
    linarith [mul_le_mul_of_nonneg_left f hr.le, mul_le_mul_of_nonneg_right hr' (by linarith : 0 ≤ n)]
  have c : r * L * ε ≤ r * ε^2 * n + 1 := by
    linarith [mul_le_mul_of_nonneg_right u (mul_pos hr he).le, (mul_le_of_le_one_left he.le hr').trans he']
  have d : 32 * e * a = r * ε^2 := by rw [eq]; field_simp
  rw [show 2 * e / a = 2 * e * (1 / a) by ring]
  linarith [mul_le_mul_of_nonneg_left c (by linarith : 0 ≤ n),
    mul_le_mul_of_nonneg_left h g.le, congrArg (fun x => x * n^2) d]

lemma window_bill (hn : 0 < N) (hp : 5 ≤ P) (he : 0 < ε) (he' : ε ≤ 1)
    (l : 4 ≤ ε * (P + 1)) (hq : 0 < Q) (q : ∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q)
    (ab : A ≤ 2 * N) (u : 2 * (N : ℝ) - A ≤ ε * N + 1) (s : S ⊆ eligible (Ioc A (2 * N)) Q) :
    let a := ratio Q * ε^2 / (32 * err Q)
    ((∑ m ∈ S, (2 * N - m.totient) : ℕ) : ℝ) ≤
      ratio Q * ε^2 * N^2 + (3 + 2 * err Q + 2 * err Q / a) * N := by
  intro a
  obtain ⟨r, r'⟩ := ratio_bounds hq
  have g : 0 < err Q := by unfold err; positivity
  have ha : 0 < a := by unfold a; positivity
  have h : 0 ≤ ((2 * N : ℕ) : ℝ) - A := sub_nonneg.mpr (Nat.cast_le.mpr ab)
  have e : ((∑ m ∈ S, (2 * N - m.totient) : ℕ) : ℝ) =
      (∑ m ∈ S, (((2 * N : ℕ) : ℝ) - m)) + ∑ m ∈ S, ((m : ℝ) - m.totient) := by
    rw [Nat.cast_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro m hm
    rw [Nat.cast_sub (m.totient_le.trans (mem_Ioc.mp (mem_filter.mp (s hm)).1).2)]
    ring
  rw [e]
  refine (add_le_add (gap_bill hq ab s) (prime_bill hq ab s q)).trans ?_
  have t := tail_budget hp he l (2 * N)
  have b := reciprocal_budget hp he l he' (2 * N) ha
  refine (add_le_add_right (add_le_add (mul_le_mul_of_nonneg_left t (by positivity :
      0 ≤ ((2 * N : ℕ) : ℝ) * ratio Q * (((2 * N : ℕ) : ℝ) - A)))
    (mul_le_mul_of_nonneg_left b (by positivity : 0 ≤ ((2 * N : ℕ) : ℝ) * err Q))) _).trans ?_
  push_cast at h ⊢
  rw [show (2 : ℝ)^Q.primeFactors.card = err Q - 1 by unfold err; ring]
  exact bill_math (by exact_mod_cast hn) he he' r r' g h u rfl

lemma epsilon_budget (hp : 5 ≤ P) (he : 0 < ε) (he' : ε ≤ 1) (l : 4 ≤ ε * (P + 1))
    (hq : 0 < Q) (q : ∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q) :
    ∃ c : ℝ, ∀ (N H : ℕ) (V : Finset ℕ), 3 ≤ N → Bounded V H → V.card ≤ N →
      let T := (Ico N (2 * N)).filter fun m : ℕ => (2 - ε) * N < m
      let S := T.filter fun m => m.Coprime Q ∧ Free V m
      2 * ((edges V S (· + ·)).card + (edges V S (fun x y => y - x)).card : ℝ) ≤
        (∑ M ∈ T, K N V M : ℕ) + (Q.totient : ℝ) / Q * ε^2 * N^2 + c * N := by
  let a := ratio Q * ε^2 / (32 * err Q)
  refine ⟨3 + 2 * err Q + 2 * err Q / a, ?_⟩
  intro N H V hn hV size T S
  let A := ⌊(2 - ε) * N⌋₊
  have g : 0 ≤ (2 - ε) * N := mul_nonneg (by linarith) (by positivity)
  have ab : A ≤ 2 * N := by
    have t : (A : ℝ) ≤ 2 * N := (Nat.floor_le g).trans (by nlinarith)
    exact_mod_cast t
  have u : 2 * (N : ℝ) - A ≤ ε * N + 1 := by
    have t : (2 - ε) * N < (A : ℝ) + 1 := Nat.lt_floor_add_one _
    linarith
  have s : S ⊆ eligible (Ioc A (2 * N)) Q := by
    intro m hm
    obtain ⟨ht, c, _⟩ := mem_filter.mp hm
    obtain ⟨hw, t⟩ := mem_filter.mp ht
    exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨Nat.floor_lt g |>.mpr t, (mem_Ico.mp hw).2.le⟩, c⟩
  have f : ∀ M ∈ S, 3 ≤ M ∧ N ≤ M ∧ M < 2 * N ∧ Free V M := by
    intro M hM
    obtain ⟨ht, _, e⟩ := mem_filter.mp hM
    obtain ⟨a, b⟩ := mem_Ico.mp (mem_filter.mp ht).1
    exact ⟨by omega, a, b, e⟩
  have b := Nat.cast_le (α := ℝ) |>.mpr
    (filtered_budget (by omega) hV size S T (filter_subset ..) f)
  rw [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_add, Nat.cast_add] at b
  rw [add_assoc]
  exact b.trans (add_le_add_right (window_bill (by omega) hp he he' l hq q ab u s) _)
