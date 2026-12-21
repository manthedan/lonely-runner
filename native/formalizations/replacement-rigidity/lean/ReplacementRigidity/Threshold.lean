module

public import ReplacementRigidity.Elementary
public import ReplacementRigidity.Charge
public import ReplacementRigidity.Cover
public import ReplacementRigidity.Matching

/-! Apply the cost and density estimates at a single unpaired hole of
small weight, distinguishing a full period from two partial lengths. -/

public section
open Finset Real
namespace ReplacementRigidity.Race
variable {R : Race} {q : ℕ} {P : ℝ}

theorem long_period (hq : q ∈ R.H) (hc : R.LiftCost q P) (hs : 3 * q ≤ R.n) :
    (R.n : ℝ) ≤ 10 * P * R.r * loss q := by
  obtain ⟨hp, hqn, _⟩ := mem_holes.mp hq
  let T := (Ico (R.n - q) R.n).filter fun F ↦ q.Coprime F
  have ht : T.card = q.totient := by
    simpa only [Nat.sub_add_cancel hqn.le] using Nat.filter_coprime_Ico_eq_totient q (R.n - q)
  have hy (F : ℕ) (hF : F ∈ T) : 4 * (F : ℝ) ≤ 3 * R.height q := by
    have hF' : (F : ℝ) < R.n := by exact_mod_cast (mem_Ico.mp (mem_filter.mp hF).1).2
    have hl := (height_bounds hq).1
    unfold gap at hl
    linarith [show (3 : ℝ) * q ≤ R.n by exact_mod_cast hs]
  have h := basic_tests hq hc (filter_subset _ _) (fun _ h ↦ (mem_filter.mp h).2.symm) hy
  rw [ht, totient_formula] at h
  have hp' : (0 : ℝ) < q := by exact_mod_cast (show 0 < q from hp)
  have h₁ : freq q * R.n ≤ 10 * P * R.r := by
    apply (mul_le_mul_iff_right₀ hp').mp
    linarith
  have h₂ := mul_le_mul_of_nonneg_right h₁ (loss_pos q).le
  rw [mul_right_comm (freq q), loss_cancel, one_mul] at h₂
  exact h₂

theorem partial_period (hq : q ∈ R.H) (hc : R.LiftCost q P) (hs : 25000000 ≤ q)
    {l : ℝ} (hl : 0 ≤ l) (hlen : l ≤ q) (hy : 4 * (R.gap q + l) ≤ 3 * R.height q) :
    (l - q / 150) * R.n ≤ 10 * P * R.r * loss q * q := by
  obtain ⟨hp, hqn, _⟩ := mem_holes.mp hq
  let T := sift q.primeFactors (R.gap q) (R.gap q + l)
  have ht : T ⊆ Ico (R.n - q) R.n := by
    intro F hF
    obtain ⟨ha, hb⟩ := (mem_sift.mp hF).1
    rw [← gap_cast hq] at ha
    unfold gap at hb
    exact mem_Ico.mpr ⟨by exact_mod_cast ha, by exact_mod_cast (show (F : ℝ) < R.n by linarith)⟩
  have hf : ∀ F ∈ T, Nat.Coprime F q := fun _ h ↦ coprime_sift h hp (Subset.refl _)
  have h := basic_tests hq hc ht hf fun F hF ↦ by linarith [(mem_sift.mp hF).1.2]
  have h₂ := (abs_le.mp (sift_error q.primeFactors (fun _ ↦ Nat.prime_of_mem_primeFactors)
    (gap_pos hq).le (le_add_of_nonneg_right hl))).1
  change -_ ≤ (T.card : ℝ) - (R.gap q + l - R.gap q) * freq q at h₂
  have h₃ : l * freq q ≤ T.card + 2 ^ q.primeFactors.card := by linarith
  have h₄ := mul_le_mul_of_nonneg_right h₃ (loss_pos q).le
  rw [mul_assoc l, loss_cancel, mul_one, add_mul] at h₄
  have h₅ : l - q / 150 ≤ T.card * loss q := by linarith [discrepancy hs]
  linarith [mul_le_mul_of_nonneg_right h₅ (Nat.cast_nonneg (α := ℝ) R.n),
    mul_le_mul_of_nonneg_right h (loss_pos q).le]

theorem elementary_matching (R : Race) (hn : 10 ^ 8 ≤ R.n)
    (hr : 101 * (1 + logb 2 R.n) * R.r ≤ (R.n : ℝ)) : Matched R.n R.g R.V := by
  by_contra hm
  obtain ⟨q, hq, hu, hw⟩ := R.cheap_hole hm
  obtain ⟨hp, hqn, _⟩ := mem_holes.mp hq
  have h₁ := mul_le_mul_of_nonneg_right (elementary_loss hn hp hqn.le)
    (Nat.cast_nonneg (α := ℝ) R.r)
  have h₂ : 101 * (R.r : ℝ) * loss q ≤ 0.305 * R.n := by linarith
  have h₃ := mul_le_mul_of_nonneg_right h₂ (Nat.cast_nonneg (α := ℝ) q)
  have hn' : 0 < (R.n : ℝ) := by exact_mod_cast R.npos
  have hq' : 0 < (q : ℝ) := by exact_mod_cast (show 0 < q from hp)
  have hd := (height_bounds hq).1
  have hh : (R.n : ℝ) / 2 ≤ R.height q := by rw [height_unpaired hu]; exact le_max_left _ _
  rcases hw with ⟨hs, hc⟩|⟨hs, hc⟩
  · have hy : 4 * (R.gap q + (q : ℝ) / 6) ≤ 3 * R.height q := by
      unfold gap at *
      linarith
    have h := partial_period hq hc (by omega) (by positivity) (by linarith) hy
    linarith [mul_pos hq' hn']
  · by_cases hl : 3 * q ≤ R.n
    · linarith [long_period hq hc hl]
    have hy : 4 * (R.gap q + (q : ℝ) / 2) ≤ 3 * R.height q := by
      unfold gap at *
      linarith [show (2 : ℝ) * q < R.n by exact_mod_cast hs]
    have h := partial_period hq hc (by omega) (by positivity) (by linarith) hy
    linarith [mul_pos hq' hn']
