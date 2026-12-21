module

public import ReplacementRigidity.Harmonic

/-! Count divisibility in a progression avoiding small primes. The average
deficit of the totient ratio is bounded by an elementary tail sum. -/

@[expose] public section
open Finset Real
namespace ReplacementRigidity
noncomputable section
variable {B K a L p q n : ℕ}

def label (K a j : ℕ) := K * (a + j) + 1

theorem label_inj (hK : 0 < K) (a : ℕ) : Function.Injective (label K a) := by
  intro i j h
  exact Nat.add_left_cancel (Nat.mul_left_cancel hK (Nat.add_right_cancel h))

theorem label_count (hp : p.Prime) (K a L : ℕ) :
    (((range L).filter fun j ↦ p ∣ label K a j).card : ℝ) ≤ (L : ℝ) / p + 1 := by
  have h : ((range L).filter fun j ↦ p ∣ label K a j).card ≤ L / p + 1 := by
    apply le_trans _ (card_range (L / p + 1)).le
    apply card_le_card_of_injOn (fun j ↦ j / p)
    · intro j hj
      exact mem_range.mpr (Nat.lt_succ_of_le
        (Nat.div_le_div_right (mem_range.mp (mem_filter.mp hj).1).le))
    intro i hi j hj he
    have hi' := (mem_filter.mp hi).2
    have hj' := (mem_filter.mp hj).2
    have hc : p.Coprime K := by
      apply hp.coprime_iff_not_dvd.mpr
      intro hd
      exact hp.not_dvd_one ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_left hd (a + i))).mpr hi')
    have hm : K * (a + i) + 1 ≡ K * (a + j) + 1 [MOD p] :=
      (Nat.modEq_zero_iff_dvd.mpr hi').trans (Nat.modEq_zero_iff_dvd.mpr hj').symm
    have heq : i ≡ j [MOD p] :=
      (Nat.ModEq.cancel_left_of_coprime hc (hm.add_right_cancel' _)).add_left_cancel' _
    calc
      i = i%p + p * (i / p) := (Nat.mod_add_div _ _).symm
      _ = j%p + p * (j / p) := by rw [show i%p = j%p from heq, show i / p = j / p from he]
      _ = j := Nat.mod_add_div _ _
  have hp' := hp.pos
  apply (Nat.cast_le.mpr h).trans
  rw [Nat.cast_add, Nat.cast_one]
  exact add_le_add_left ((le_div_iff₀ (by positivity : (0 : ℝ) < p)).mpr
    (by exact_mod_cast Nat.div_mul_le_self L p)) _

theorem deficit_sum (s : Finset ℕ) (hp : ∀ p ∈ s, Nat.Prime p) :
    1 - density s ≤ ∑ p ∈ s, 1 / (p : ℝ) := by
  induction s using Finset.induction_on with
  | empty => simp [density]
  | @insert p s hne ih =>
    have hs : ∀ i ∈ s, Nat.Prime i := fun _ hi ↦ hp _ (mem_insert_of_mem hi)
    have hl : density s ≤ 1 := prod_le_one₀ (fun _ h ↦ factor_nonneg (hs _ h).pos)
      fun _ _ ↦ sub_le_self _ (by positivity)
    rw [density, prod_insert hne, sum_insert hne, factor]
    change 1 - _ * density s ≤ _
    nlinarith [ih hs, show 0 ≤ 1 / (p : ℝ) by positivity]

theorem tail_sq (hB : 0 < B) (hn : B < n) :
    ∑ p ∈ Ico (B + 1) n, 1 / (p : ℝ) * (1 / p) ≤ 1 / (B : ℝ) := by
  let f := fun i : ℕ ↦ -(1 / (↑(i - 1 : ℕ) : ℝ))
  have he := sum_Ico_sub f (show B + 1 ≤ n from hn)
  apply le_trans (b := ∑ p ∈ Ico (B + 1) n, (f (p + 1) - f p))
  · apply sum_le_sum
    intro p hp
    have h1 := (mem_Ico.mp hp).1
    have hp' : 0 < p := by omega
    have h2 : (1 : ℝ) < p := by exact_mod_cast (show 1 < p by omega)
    simp only [f, Nat.add_sub_cancel, Nat.cast_sub (show 1 ≤ p by omega), Nat.cast_one]
    have h3 : 0 < (p : ℝ) - 1 := by linarith
    field_simp
    linarith
  rw [he]
  simp only [f, Nat.add_sub_cancel]
  linarith [show (0 : ℝ) ≤ 1 / ↑(n - 1 : ℕ) by positivity]

theorem tail_linear (hB : 0 < B) (hn : B < n) :
    ∑ p ∈ Ico (B + 1) n, 1 / (p : ℝ) ≤ log n + 1 := by
  apply le_trans (b := ∑ p ∈ Ico 1 n, 1 / (p : ℝ))
  · exact sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico (by omega) le_rfl)
      (fun _ _ _ ↦ by positivity)
  simpa using (reciprocals (by decide : 0 < 1) (by omega : 1 ≤ n)).2

/-- Along a progression congruent to one modulo B!, finitely many small
primes disappear. The other prime divisors cost a reciprocal - square tail. -/
theorem progression_sum (hB : 0 < B) (hn : B < n)
    (h : ∀ j ∈ range L, label B.factorial a j < n) :
    ∑ j ∈ range L, (1 - freq (label B.factorial a j)) ≤ L / (B : ℝ) + (log n + 1) := by
  let s := (Ico (B + 1) n).filter Nat.Prime
  let f := label B.factorial a
  have hs (j : ℕ) (hj : j ∈ range L) :
      (f j).primeFactors ⊆ s.filter (fun p ↦ p ∣ f j) := by
    intro p hp
    obtain ⟨hp',hd, hnz⟩ := Nat.mem_primeFactors.mp hp
    have hl : B < p := by
      by_contra! hle
      have hdiv := Nat.dvd_factorial hp'.pos hle
      exact hp'.not_dvd_one ((Nat.dvd_add_iff_right
        (dvd_mul_of_dvd_left hdiv (a + j))).mpr hd)
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Ico.mpr
      ⟨hl, (Nat.le_of_dvd (Nat.pos_of_ne_zero hnz) hd).trans_lt (h j hj)⟩, hp'⟩, hd⟩
  apply le_trans (b := ∑ j ∈ range L, ∑ p ∈ s with p ∣ f j, 1 / (p : ℝ))
  · exact sum_le_sum fun j hj ↦
      (deficit_sum _ (fun _ ↦ Nat.prime_of_mem_primeFactors)).trans
        (sum_le_sum_of_subset_of_nonneg (hs j hj) (fun _ _ _ ↦ by positivity))
  simp_rw [sum_filter (fun p ↦ p ∣ f _)]
  rw [sum_comm]
  apply le_trans (b := ∑ p ∈ s, ((L : ℝ) * (1 / (p : ℝ) * (1 / p)) + 1 / p))
  · apply sum_le_sum
    intro p hp
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    have hh := label_count (mem_filter.mp hp).2 B.factorial a L
    apply le_trans (mul_le_mul_of_nonneg_right hh (by positivity : 0 ≤ 1 / (p : ℝ)))
    exact le_of_eq (by ring)
  rw [sum_add_distrib,← mul_sum,← mul_one_div (L : ℝ)]
  apply add_le_add
  · apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact le_trans (sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      (fun _ _ _ ↦ by positivity)) (tail_sq hB hn)
  · exact le_trans (sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      (fun _ _ _ ↦ by positivity)) (tail_linear hB hn)
