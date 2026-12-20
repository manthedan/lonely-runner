module
public import BandLaws.Deficit

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {A B P Q : ℕ} {S : Finset ℕ} {ε : ℝ}

lemma paired_tail (hp : 5 ≤ P) (B : ℕ) :
    2 * (∑ p ∈ primesIn P B, 1 / (p : ℝ)^2) ≤ 1 / ((P : ℝ) - 1) := by
  refine le_trans ?_ (paired_kernel hp B)
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  apply sum_le_sum
  intro p h
  have a : (1 : ℝ) < p := by exact_mod_cast (mem_filter.mp h).2.one_lt
  have b : 0 < (p : ℝ) - 1 := by linarith
  rw [div_div, sq]
  gcongr
  linarith

lemma tail_budget (hp : 5 ≤ P) (he : 0 < ε) (l : 4 ≤ ε * (P + 1)) (B : ℕ) :
    (∑ p ∈ primesIn P B, 1 / (p : ℝ)^2) ≤ 3 * ε / 16 := by
  have e : (5 : ℝ) ≤ P := by exact_mod_cast hp
  have g : 8 ≤ 3 * ε * ((P : ℝ) - 1) := by nlinarith
  have k : 1 / ((P : ℝ) - 1) ≤ 2 * (3 * ε / 16) := by
    rw [div_le_iff₀ (by linarith)]; linarith
  linarith [paired_tail hp B]

lemma reciprocal_budget (hp : 5 ≤ P) (he : 0 < ε) (l : 4 ≤ ε * (P + 1)) (e : ε ≤ 1)
    (B : ℕ) {a : ℝ} (ha : 0 < a) :
    (∑ p ∈ primesIn P B, 1 / (p : ℝ)) ≤ a * B + 1 / a := by
  calc
    _ ≤ ∑ p ∈ primesIn P B, (a + 1 / a * (1 / (p : ℝ)^2)) := by
      apply sum_le_sum
      intro p h
      have := (mem_filter.mp h).2.pos
      field_simp
      nlinarith [sq_nonneg (a * p - 1)]
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul, mul_comm _ a]
      have b : (primesIn P B).card ≤ B := (card_le_card (filter_subset ..)).trans
        (by rw [Nat.card_Ioc]; omega)
      apply add_le_add
      · gcongr
      · exact mul_le_of_le_one_right (by positivity) ((tail_budget hp he l B).trans (by linarith))

lemma prime_bill (hq : 0 < Q) (ab : A ≤ B) (s : S ⊆ eligible (Ioc A B) Q)
    (q : ∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q) :
    ∑ m ∈ S, ((m : ℝ) - m.totient) ≤
      (B : ℝ) * ratio Q * (B - (A : ℝ)) * (∑ p ∈ primesIn P B, 1 / (p : ℝ)^2) +
      B * err Q * (∑ p ∈ primesIn P B, 1 / (p : ℝ)) := by
  have u : ∀ m ∈ S, (m : ℝ) - m.totient ≤ ∑ p ∈ primesIn P B,
      if p ∣ m then (B : ℝ) / p else 0 := by
    intro m h
    obtain ⟨v, c⟩ := mem_filter.mp (s h)
    obtain ⟨a, b⟩ := mem_Ioc.mp v
    exact tot_loss (by omega) b c q
  refine (sum_le_sum u).trans ?_
  rw [sum_comm, mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro p hp
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  refine (mul_le_mul_of_nonneg_right (scaled_count hq ab s (mem_filter.mp hp).2.pos)
    (by positivity : 0 ≤ (B : ℝ) / p)).trans ?_
  exact le_of_eq (by ring)
