module

public import Replacement.Growth
public import Mathlib.Algebra.BigOperators.Field

@[expose] public section
open Finset
namespace Replacement
noncomputable section

def modulus (t : Finset ℕ) := ∏ p ∈ t, p
def coeff (t : Finset ℕ) : ℝ := ∏ p ∈ t, 8 / (p : ℝ)

theorem coeff_nonneg (t : Finset ℕ) : 0 ≤ coeff t :=
  prod_nonneg fun _ _ ↦ by positivity

theorem coeff_eq (t : Finset ℕ) : coeff t = 8 ^ t.card / (modulus t : ℝ) := by
  rw [coeff,prod_div_distrib,prod_const,modulus,Nat.cast_prod]

theorem modulus_dvd {t : Finset ℕ} {q : ℕ} (ht : t ⊆ q.primeFactors) : modulus t ∣ q :=
  (prod_dvd_prod_of_subset _ _ id ht).trans (Nat.prod_primeFactors_dvd _)

private theorem factor_bound {p : ℕ} (hp : 2 ≤ p) :
    (1 / factor p)^2 ≤ 1 + 8 / (p : ℝ) := by
  have h : (2 : ℝ) ≤ p := by exact_mod_cast hp
  have h' : (0 : ℝ) < p := by linarith
  have hf : 0 < factor p := (Real.exp_pos _).trans_le (factor_exp hp)
  have h1 : 1 / factor p ≤ 1 + 2 / (p : ℝ) := by
    rw [div_le_iff₀ hf,factor]
    field_simp
    linarith
  refine le_trans (pow_le_pow_left₀ (by positivity) h1 2) ?_
  field_simp
  linarith

theorem loss_expansion (q : ℕ) :
    loss q ^ 2 ≤ ∑ t ∈ q.primeFactors.powerset, coeff t := by
  unfold loss freq density coeff
  rw [← prod_one_add,one_div,← prod_inv_distrib,← prod_pow]
  exact prod_le_prod₀ (fun _ _ ↦ sq_nonneg _) fun p hp ↦ by
    simpa only [one_div] using factor_bound (Nat.prime_of_mem_primeFactors hp).two_le

private theorem telescoping (n : ℕ) :
    ∑ i ∈ Ico 1 (n+1), 8 / (i : ℝ) / i ≤ 16 := by
  let f := fun i : ℕ ↦ -(16 / (i : ℝ))
  calc
    _ ≤ ∑ i ∈ Ico 1 (n+1), (f (i+1) - f i) := by
      apply sum_le_sum
      intro i hi
      have hp : (1 : ℝ) ≤ i := by exact_mod_cast (mem_Ico.mp hi).1
      have hp' : (0 : ℝ) < i := by linarith
      unfold f
      push_cast
      field_simp
      linarith
    _ ≤ _ := by
      rw [sum_Ico_sub f (by omega)]
      unfold f
      norm_num
      linarith [show (0 : ℝ) ≤ 16 / ((n : ℝ) + 1) by positivity]

theorem euler_bound (n : ℕ) :
    ∑ t ∈ (Ico 1 (n+1)).powerset, coeff t / (modulus t : ℝ) ≤ Real.exp 16 := by
  have he (t : Finset ℕ) : coeff t / (modulus t : ℝ) = ∏ p ∈ t, 8 / (p : ℝ) / p := by
    rw [prod_div_distrib,modulus,Nat.cast_prod,coeff]
  simp only [he]
  rw [← prod_one_add]
  apply le_trans _ (Real.exp_le_exp.mpr (telescoping n))
  rw [Real.exp_sum]
  exact prod_le_prod₀ (fun _ _ ↦ by positivity) fun p _ ↦ by
    rw [add_comm]
    exact Real.add_one_le_exp _

theorem pf_subset {q n : ℕ} (h : q ≤ n) : q.primeFactors ⊆ Ico 1 (n+1) := by
  intro p hp
  obtain ⟨hp,hd,hq⟩ := Nat.mem_primeFactors.mp hp
  exact mem_Ico.mpr ⟨hp.pos,Nat.lt_succ_of_le ((Nat.le_of_dvd (Nat.pos_of_ne_zero hq) hd).trans h)⟩

def short (n : ℕ) (L : ℝ) :=
  (Ico 1 (n+1)).powerset.filter fun t ↦ (modulus t : ℝ) ≤ L

/-- Truncate the divisor sum at the interval length. The remaining weight
at a single q is bounded by 9^ω(q) divided by the length. -/
theorem truncated {n q : ℕ} {W L : ℝ} (hw : Controlled n W)
    (hL : W ≤ L) (hq : 0 < q) (hqn : q ≤ n) :
    loss q ^ 2 ≤ 1 + ∑ t ∈ short n L, if modulus t ∣ q then coeff t else 0 := by
  have hp : 0 < L := zero_lt_one.trans_le (hw.1.trans hL)
  let f := fun t ↦ if modulus t ∣ q then coeff t else 0
  let T := q.primeFactors.powerset
  have hn (t : Finset ℕ) : 0 ≤ f t := by unfold f; split; exact coeff_nonneg _; exact le_rfl
  have hc (t : Finset ℕ) (ht : t ∈ T) :
      coeff t ≤ 8 ^ t.card / L + (if (modulus t : ℝ) ≤ L then f t else 0) := by
    by_cases h : (modulus t : ℝ) ≤ L
    · rw [ite_eq_left h,show f t = coeff t from ite_eq_left (modulus_dvd (mem_powerset.mp ht))]
      exact le_add_of_nonneg_left (by positivity)
    · rw [ite_eq_right h,add_zero,coeff_eq]
      exact div_le_div_of_nonneg_left (by positivity) hp (le_of_not_ge h)
  have he : ∑ t ∈ T, (8 : ℝ) ^ t.card = 9 ^ q.primeFactors.card := by
    simp only [T,← prod_const,← prod_one_add]
    norm_num
  apply (loss_expansion q).trans
  apply (sum_le_sum hc).trans
  rw [sum_add_distrib,← sum_div,he,← sum_filter]
  refine add_le_add ((div_le_one hp).mpr ((hw.2 q hq hqn).trans hL))
    (sum_le_sum_of_subset_of_nonneg ?_ (fun t _ _ ↦ hn t))
  exact filter_subset_filter _ (powerset_mono.mpr (pf_subset hqn))
