module

public import Replacement.Cover
public import Replacement.Moment

public section
open Finset
namespace Replacement.Race

variable {R : Race} {q : ℕ} {P W : ℝ}

theorem short_test_bound (hq : q ∈ R.H) (hc : R.LiftCost q P)
    (hw : Controlled R.n W) {l : ℝ} (hl : 0 ≤ l) (hlen : l ≤ q)
    (hy : 4 * (R.gap q + l) ≤ 3 * R.height q) :
    l ≤ 72 * P * R.r * loss q + W := by
  obtain ⟨hp,hqn,_⟩ := mem_holes.mp hq
  let T := sift q.primeFactors (R.gap q) (R.gap q + l)
  have ht : T ⊆ Ico (R.n - q) R.n := by
    intro F hF
    obtain ⟨ha,hb⟩ := (mem_sift.mp hF).1
    rw [← gap_cast hq] at ha
    unfold gap at hb
    exact mem_Ico.mpr ⟨by exact_mod_cast ha,by exact_mod_cast (show (F : ℝ) < R.n by linarith)⟩
  have hf : ∀ F ∈ T, Nat.Coprime F q := fun _ h ↦ coprime_sift h hp (Subset.refl _)
  have h := basic_tests hq hc ht hf fun F hF ↦ by linarith [(mem_sift.mp hF).1.2]
  have h₁ : (T.card : ℝ) ≤ 72 * P * R.r := by
    have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
    apply (mul_le_mul_iff_left₀ hn).mp
    exact h.trans (mul_le_mul_of_nonneg_left (by exact_mod_cast hqn.le)
      (by have := zero_lt_one.trans_le hc.1; positivity))
  have h₂ := (abs_le.mp (sift_error q.primeFactors (fun _ ↦ Nat.prime_of_mem_primeFactors)
    (gap_pos hq).le (le_add_of_nonneg_right hl))).1
  change -_ ≤ (T.card : ℝ) - (R.gap q + l - R.gap q) * freq q at h₂
  have h₃ : l * freq q ≤ 72 * P * R.r + 2 ^ q.primeFactors.card := by linarith
  have h₄ := mul_le_mul_of_nonneg_right h₃ (loss_pos q).le
  rw [mul_assoc l,loss_cancel,mul_one,add_mul] at h₄
  exact h₄.trans (add_le_add_right (hw.error hp hqn.le) _)

/-- For small q a full period is available. Otherwise a window of length n/8 fits. -/
theorem unpaired_bound (hq : q ∈ R.H) (hc : R.LiftCost q P)
    (hw : Controlled R.n W) (hu : ¬ R.Paired q) :
    (R.n : ℝ) ≤ 576 * P * R.r * loss q + 8*W := by
  obtain ⟨hp,hqn,_⟩ := mem_holes.mp hq
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  have he := height_unpaired hu
  have hl : 2 * R.gap q ≤ R.height q := (height_bounds hq).1
  have hh : (R.n : ℝ) / 2 ≤ R.height q := he.symm ▸ le_max_left _ _
  by_cases hs : (R.n : ℝ) / 8 ≤ q
  · have h := short_test_bound hq hc hw (by positivity) hs (by linarith)
    linarith
  let T := (Ico (R.n-q) R.n).filter fun F ↦ q.Coprime F
  have ht : T.card = q.totient := by
    simpa only [Nat.sub_add_cancel hqn.le] using Nat.filter_coprime_Ico_eq_totient q (R.n-q)
  have hy (F : ℕ) (hF : F ∈ T) : 4 * (F : ℝ) ≤ 3 * R.height q := by
    have hF' : (F : ℝ) < R.n := by exact_mod_cast (mem_Ico.mp (mem_filter.mp hF).1).2
    unfold gap at hl
    linarith
  have h := basic_tests hq hc (filter_subset _ _) (fun _ h ↦ (mem_filter.mp h).2.symm) hy
  rw [ht,totient_formula] at h
  have hp' : (0 : ℝ) < q := by exact_mod_cast (show 0 < q from hp)
  have h₁ : freq q * R.n ≤ 72 * P * R.r := by
    apply (mul_le_mul_iff_right₀ hp').mp
    linarith
  have h₂ := mul_le_mul_of_nonneg_right h₁ (loss_pos q).le
  rw [mul_right_comm (freq q),loss_cancel,one_mul] at h₂
  linarith [hw.1]

theorem multiplier_bound (hq : q ∈ R.H) (hc : R.LiftCost q P)
    (hw : Controlled R.n W) (hp : R.Paired q) :
    R.mult q * R.gap q ≤ 288 * P * R.r * loss q + 4*W := by
  have hd := (height_bounds hq).1
  have hs : 2 * R.height q < R.n := by
    rw [height_paired hp, ← mul_assoc]
    exact pair_small hq (R.mult_spec hp)
  have hh := height_pos hq
  have hl : R.height q / 4 ≤ (q : ℝ) := by unfold gap at hd; linarith
  have h := short_test_bound hq hc hw (by positivity) hl (by linarith)
  rw [← height_paired hp]
  linarith

theorem failed_iff : ¬ Matched R.n R.g R.V ↔ ∃ q ∈ R.H, ¬ R.Paired q := by
  simp only [Matched,Paired,Pair,not_forall,mem_holes,exists_prop,I,H]
  constructor
  · rintro ⟨q,hp,hn,hv,h⟩
    exact ⟨q,⟨hp,hn,hv⟩,h⟩
  · rintro ⟨q,⟨hp,hn,hv⟩,h⟩
    exact ⟨q,hp,hn,hv,h⟩

theorem failed_pos (hu : ¬ Matched R.n R.g R.V) : 1 ≤ (R.r : ℝ) := by
  obtain ⟨q,hq,_⟩ := (failed_iff (R := R)).mp hu
  rw [← R.hcard]
  exact_mod_cast (show 1 ≤ R.H.card from card_pos.mpr ⟨q,hq⟩)

/-- An unpaired hole forces r ≥ D W once n exceeds the indicated threshold.
The elementary prime product suffices since W grows at most as a fourth root. -/
theorem sparse_range (hu : ¬ Matched R.n R.g R.V) (hw : Controlled R.n W)
    {D : ℝ} (hD : 1 ≤ D) (hn : 3000 * D^2 * W^3 < R.n) : D * W ≤ R.r := by
  obtain ⟨q,hq,h⟩ := (failed_iff (R := R)).mp hu
  have h1 := unpaired_bound hq (sparse_cost hq) hw h
  have hr := failed_pos (R := R) hu
  have hw' := hw.1
  have hp : 0 < W := by linarith
  have hs : sieveCost R.r ≤ 4 * R.r := by
    apply le_of_pow_le_pow_left₀ (by decide : 2 ≠ 0) (by positivity)
    rw [cost_sq]
    nlinarith
  have hf := hw.loss (mem_holes.mp hq).1 (mem_holes.mp hq).2.1.le
  by_contra! hl
  have he : 576 * sieveCost R.r * R.r * loss q ≤ 576 * (4 * (D*W)) * (D*W) * W := by
    have := loss_pos q
    have := cost_one R.r
    gcongr
    · linarith
  have hm := one_le_mul_of_one_le_of_one_le (one_le_pow₀ hD (n := 2)) (one_le_pow₀ hw' (n := 2))
  linarith [mul_le_mul_of_nonneg_right hm hp.le]

theorem cost_bound {B : ℝ} (hw : Controlled R.n W) (hr : W ≤ R.r)
    (hq : q ∈ R.H) (hb : R.weight q ≤ B) :
    (R.Paired q → R.mult q * R.gap q ≤ 600 * Real.exp (2*B) * R.r * loss q) ∧
    (¬ R.Paired q → (R.n : ℝ) ≤ 600 * Real.exp (2*B) * R.r * loss q) := by
  have hc := weighted_cost hq hb
  have h : W ≤ Real.exp (2*B) * R.r * loss q := by
    exact hr.trans ((le_mul_of_one_le_left (Nat.cast_nonneg R.r) hc.1).trans
      (le_mul_of_one_le_right (by positivity) (loss_one _)))
  constructor
  · intro hp
    linarith [multiplier_bound hq hc hw hp,hw.1]
  · intro hp
    linarith [unpaired_bound hq hc hw hp,hw.1]
