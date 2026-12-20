module
public import BandLaws.Average
public import BandLaws.Small

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {S : Finset ℕ} {A B C L U : ℕ}

lemma divisor_error (n : ℕ) (hn : 0 < n) (hu : n ≤ U) :
    (2 : ℝ)^n.primeFactors.card ≤ (((Ioc 0 U).filter (· ∣ n)).card : ℝ) := by
  have g : n.primeFactors.powerset.card ≤ ((Ioc 0 U).filter (· ∣ n)).card := by
    apply card_le_card_of_injOn (fun T => ∏ p ∈ T, p)
    · intro T hT
      have sub := mem_powerset.mp hT
      have d := (prod_dvd_prod_of_subset _ _ _ sub).trans n.prod_primeFactors_dvd
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨pprod_pos fun _ h => Nat.prime_of_mem_primeFactors
        (sub h), (Nat.le_of_dvd hn d).trans hu⟩, d⟩
    · intro T hT R hR e
      have p : ∀ q ∈ T, Nat.Prime q := fun _ h => Nat.prime_of_mem_primeFactors (mem_powerset.mp hT h)
      have r : ∀ q ∈ R, Nat.Prime q := fun _ h => Nat.prime_of_mem_primeFactors (mem_powerset.mp hR h)
      simpa only [Nat.primeFactors_prod p, Nat.primeFactors_prod r] using congrArg Nat.primeFactors e
  rw [card_powerset] at g
  exact_mod_cast g

lemma error_sum (U : ℕ) :
    ∑ n ∈ Ioc 0 U, (2 : ℝ)^n.primeFactors.card ≤ U * (1 + Real.log U) := by
  calc
    _ ≤ ∑ n ∈ Ioc 0 U, (((Ioc 0 U).filter (· ∣ n)).card : ℝ) :=
      sum_le_sum fun n hn => divisor_error n (mem_Ioc.mp hn).1 (mem_Ioc.mp hn).2
    _ = ∑ d ∈ Ioc 0 U, (((Ioc 0 U).filter (d ∣ ·)).card : ℝ) := by
      simp only [card_filter, Nat.cast_sum]; rw [sum_comm]
    _ ≤ ∑ d ∈ Ioc 0 U, U * (d : ℝ)⁻¹ := by
      apply sum_le_sum
      intro d hd
      have g := (mem_Ioc.mp hd).1
      rw [multiples_card g, Nat.zero_div, Nat.sub_zero, ← div_eq_mul_inv]
      exact (div_error g U).2
    _ = U * (harmonic U : ℝ) := by
      rw [← mul_sum, harmonic_eq_sum_Icc, show Ioc 0 U = Icc 1 U by ext; simp; omega]
      push_cast
      rfl
    _ ≤ _ := mul_le_mul_of_nonneg_left (harmonic_le_one_add_log U) (by positivity)

lemma lower_density (h : S ⊆ Ioc 0 U) :
    (S.card : ℝ)^2 / (factor U * U) ≤ ∑ n ∈ S, (n.totient : ℝ) / n := by
  by_cases e : S.Nonempty
  · have p : ∀ n ∈ S, 0 < (n : ℝ) / n.totient := by
      intro n hn
      have g := (mem_Ioc.mp (h hn)).1
      have := Nat.totient_pos.mpr g
      positivity
    have l := (sum_le_sum_of_subset_of_nonneg (f := fun n : ℕ => (n : ℝ) / n.totient)
      h (by intros; positivity)).trans (average U)
    have g := sq_sum_div_le_sum_sq_div S (fun _ => (1 : ℝ)) p
    simp only [one_pow, one_div, inv_div, sum_const, nsmul_eq_mul, mul_one] at g
    exact (div_le_div_of_nonneg_left (sq_nonneg _) (sum_pos p e) l).trans g
  · simp [not_nonempty_iff_eq_empty.mp e]

lemma quadratic_sieve (h : S ⊆ Ioc 0 U) (ab : A ≤ B) :
    (B - (A : ℝ)) * ((S.card : ℝ)^2 / (factor U * U)) - U * (1 + Real.log U) ≤
      ∑ n ∈ S, ((eligible (Ioc A B) n).card : ℝ) := by
  have err := (sum_le_sum_of_subset_of_nonneg (f := fun n : ℕ => (2 : ℝ)^n.primeFactors.card)
    h (by intros; positivity)).trans (error_sum U)
  refine (sub_le_sub (mul_le_mul_of_nonneg_left (lower_density h)
    (sub_nonneg.mpr (Nat.cast_le.mpr ab) : 0 ≤ (B : ℝ) - A)) err).trans ?_
  rw [mul_sum, ← sum_sub_distrib]
  apply sum_le_sum
  intro n hn
  rw [← mul_div_assoc]
  linarith [(abs_le.mp (sieve (mem_Ioc.mp (h hn)).1 ab)).1]

lemma quadratic (hV : Bounded V (C * N)) (hn : 0 < N) (hc : 0 < C)
    (l : C * U ≤ L) (t : L < N) (S : Finset ℕ)
    (hs : ∀ u ∈ S, u ∈ Icc 1 U ∧ Disjoint (multiples C u) V) :
    ((N : ℝ) - L - 1) * ((S.card : ℝ)^2 / (factor U * U)) - U * (1 + Real.log U) ≤
      ((∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M : ℕ) : ℝ) := by
  have g : S ⊆ Ioc 0 U := fun u h => mem_Ioc.mpr (mem_Icc.mp (hs u h).1)
  have b : C * N + L ≤ (C + 1) * N - 1 := by rw [add_mul, one_mul]; omega
  have e := quadratic_sieve g b
  have eq : Ioc (C * N + L) ((C + 1) * N - 1) = Ioo (C * N + L) ((C + 1) * N) := by
    ext m; simp; omega
  rw [eq, Nat.cast_sub (by nlinarith : 1 ≤ (C + 1) * N)] at e
  push_cast at e
  rw [show ((C : ℝ) + 1) * N - 1 - (C * N + L) = (N : ℝ) - L - 1 by ring] at e
  refine e.trans ?_
  have y := small_count hV hn hc l t S hs
  simp only [eligible, Nat.coprime_comm (n := _)] at *
  exact_mod_cast y

lemma rough_lower (hd : 0 < D) (h : ∀ p : ℕ, p.Prime → p ≤ C → p ∣ D)
    (l : C * U ≤ L) (V : Finset ℕ) :
    (U : ℝ) * D.totient / D - 2^D.primeFactors.card - (V ∩ Icc 1 L).card ≤
      (((eligible (Icc 1 U) D).filter fun u => Disjoint (multiples C u) V).card : ℝ) := by
  have e := (abs_le.mp (sieve hd (Nat.zero_le U))).1
  rw [show Ioc 0 U = Icc 1 U by ext; simp; omega, Nat.cast_zero, sub_zero] at e
  have g := Nat.cast_le (α := ℝ) |>.mpr (rough_count h l V)
  rw [Nat.cast_add] at g
  linarith
