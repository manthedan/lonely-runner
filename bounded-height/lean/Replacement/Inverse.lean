module

public import Replacement.Windows

@[expose] public section
open Finset
namespace Replacement
noncomputable section

def smallPrimes (K : ℕ) := (Ico 1 (K+1)).filter Nat.Prime

theorem small_card (K : ℕ) : (smallPrimes K).card ≤ K :=
  (card_filter_le _ _).trans (by rw [Nat.card_Ico]; omega)

theorem small_prime {K p : ℕ} (hp : p ∈ smallPrimes K) : Nat.Prime p := (mem_filter.mp hp).2

theorem sieve_prime {K q p : ℕ} (hp : p ∈ q.primeFactors ∪ smallPrimes K) : Nat.Prime p :=
  (mem_union.mp hp).elim Nat.prime_of_mem_primeFactors small_prime

theorem small_subset {K k : ℕ} (hk : k ≤ K) : k.primeFactors ⊆ smallPrimes K := by
  intro p hp
  exact mem_filter.mpr ⟨pf_subset hk hp,Nat.prime_of_mem_primeFactors hp⟩

namespace Race
variable (R : Race)

def finalTests (q K : ℕ) :=
  sift (q.primeFactors ∪ smallPrimes K) (R.gap q) (5 * R.gap q / 4)

def chosen (q : ℕ) := R.g * (R.mult q * q)

variable {R} {q K F U t k : ℕ} {x : ℝ} {e : ℤ}

theorem final_coprime (hq : q ∈ R.H) (hf : F ∈ R.finalTests q K) :
    F.Coprime q := coprime_sift hf (mem_holes.mp hq).1 subset_union_left

theorem final_small (hk : 0 < k) (hK : k ≤ K) (hf : F ∈ R.finalTests q K) :
    F.Coprime k := coprime_sift hf hk ((small_subset hK).trans subset_union_right)

theorem final_sizes (hK : 1 ≤ K) (hq : q ∈ R.H)
    (hd : 100 * (K : ℝ) * R.gap q ≤ R.n) (hf : F ∈ R.finalTests q K) :
    (R.gap q ≤ F ∧ (F : ℝ) < 5 * R.gap q / 4) ∧
      100 * R.gap q ≤ R.n ∧ (K + 1 : ℝ) * F ≤ R.n / 4 := by
  obtain ⟨h₁,h₂⟩ := (mem_sift.mp hf).1
  have h₃ : (1 : ℝ) ≤ K := by exact_mod_cast hK
  have h₄ : 100 * R.gap q ≤ R.n := by
    linarith [mul_le_mul_of_nonneg_right h₃ (gap_pos hq).le]
  exact ⟨⟨h₁,h₂⟩,h₄,by linarith [gap_pos hq,
    mul_le_mul_of_nonneg_left h₂.le (Nat.cast_nonneg (α := ℝ) K)]⟩

/-- Congruence at an integer insertion. Adding the missing part k(n-t)
makes both representatives nonnegative. -/
theorem inverse_congr {n h : ℕ} (ht : t ≤ n) (hq : q ≤ n)
    (hc : k * t ≡ h * F [MOD q]) :
    k * (n - q) ≡ h * F + k * (n - t) [MOD q] := by
  have h₁ : n - q ≡ n [MOD q] := by
    simpa only [Nat.sub_add_cancel hq] using
      (Nat.add_modEq_right (a := n-q) (n := q)).symm
  have h₂ := hc.add_right (k * (n-t))
  rw [← mul_add,Nat.add_sub_of_le ht] at h₂
  exact (h₁.mul_left k).trans h₂

/-- The matching inequality bounds k(n−t) by n/2 without a second tail estimate.
Thus the congruence is an equality. Coprimality forces k ∣ h, yet 0 < h < k. -/
theorem no_small_hit (hK : 1 ≤ K) (hq : q ∈ R.H)
    (hd : 100 * (K : ℝ) * R.gap q ≤ R.n) (hf : F ∈ R.finalTests q K)
    (hx : 2/3 < x) (hx' : x < 3/4) (hu : U * F ≡ 1 [MOD q])
    (ht : t ∈ R.H) (hp : R.Pair t k) (hk : k ≤ K)
    (hit : Hit R.n R.g q U (R.g * (k*t)) x e) : False := by
  obtain ⟨h,_,hc,hh⟩ := integer_hit hq hu (by linarith) hit
  obtain ⟨⟨hF,_⟩,hd',hKF⟩ := final_sizes hK hq hd hf
  obtain ⟨hlo,hhi⟩ := abs_le.mp hh
  have ht' := (mem_holes.mp ht).2.1
  have hq' := (mem_holes.mp hq).2.1
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  have hqr : (q : ℝ) < R.n := by exact_mod_cast hq'
  have htr : (t : ℝ) < R.n := by exact_mod_cast ht'
  have hkl : (2 : ℝ) ≤ k := by exact_mod_cast hp.1
  have hku : (k : ℝ) ≤ K := by exact_mod_cast hk
  have hkm := pair_small ht hp
  have hm : (3 : ℝ) * R.n < 2 * ↑(k*t) := by
    unfold gap at hkm
    rw [Nat.cast_mul]
    linarith [mul_le_mul_of_nonneg_right hkl hn.le]
  have hm' : (↑(k*t) : ℝ) ≤ K * (R.n : ℝ) := by
    rw [Nat.cast_mul]
    gcongr
  have hpos : 0 < h := by
    by_contra! h0
    rw [show h = 0 by omega,Nat.cast_zero] at hhi
    linarith [mul_le_mul_of_nonneg_left hx.le (Nat.cast_nonneg (α := ℝ) (k*t))]
  have hle : (h : ℝ) ≤ (K : ℝ) + 1 := by
    apply (mul_le_mul_iff_right₀ hn).mp
    linarith [mul_le_mul_of_nonneg_left (show x ≤ 1 by linarith)
      (Nat.cast_nonneg (α := ℝ) (k*t))]
  have he : k * (R.n - q) = h * F + k * (R.n - t) := by
    apply (inverse_congr ht'.le hq'.le hc).eq_of_lt_of_lt
    · have hl : (k : ℝ) * R.gap q < q := by
        have hi := mul_le_mul_of_nonneg_right hku (gap_pos hq).le
        unfold gap at hd hd' hi ⊢
        linarith
      rw [← gap_cast hq] at hl
      exact_mod_cast hl
    · have hl : (h : ℝ) * F + k * R.gap t < q := by
        unfold gap at hd'
        linarith [mul_le_mul_of_nonneg_right hle (Nat.cast_nonneg (α := ℝ) F)]
      rw [← gap_cast ht] at hl
      exact_mod_cast hl
  have hdvd : k ∣ h * F :=
    (Nat.dvd_add_iff_left (Nat.dvd_mul_right k (R.n-t))).mpr (he ▸ Nat.dvd_mul_right k (R.n-q))
  have hkp : 0 < k := by have := hp.1; omega
  have hkh := Nat.le_of_dvd hpos ((final_small hkp hk hf).symm.dvd_of_dvd_mul_right hdvd)
  rw [← gap_cast hq] at hF
  have hFn : R.n - q ≤ F := by exact_mod_cast hF
  have hl := Nat.mul_le_mul hkh hFn
  have hh' := Nat.mul_pos hkp (Nat.sub_pos_of_lt ht')
  omega

theorem final_upper (hK : 1 ≤ K) (hq : q ∈ R.H)
    (hd : 100 * (K : ℝ) * R.gap q ≤ R.n) (hb : R.weight q ≤ 1)
    {G : Finset ℕ} (hs : G ⊆ R.H) (hg : ∀ t ∈ G, R.Paired t ∧ R.mult t ≤ K) :
    ((R.finalTests q K).card : ℝ) ≤ 72 * Real.exp 2 * (R.I \ G.image R.chosen).card := by
  have ht : R.finalTests q K ⊆ Ico (R.n-q) R.n := by
    intro F hF
    obtain ⟨⟨hl,hu⟩,hd',_⟩ := final_sizes hK hq hd hF
    rw [← gap_cast hq] at hl
    exact mem_Ico.mpr ⟨by exact_mod_cast hl,by
      exact_mod_cast (show (F : ℝ) < R.n by linarith [gap_pos hq])⟩
  have hc : R.LiftCost q (Real.exp 2) := by simpa using weighted_cost hq hb
  have hqn : (q : ℝ) ≤ R.n := by exact_mod_cast (mem_holes.mp hq).2.1.le
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  apply (mul_le_mul_iff_left₀ hn).mp
  apply le_trans _ (mul_le_mul_of_nonneg_left hqn (by positivity))
  apply test_bound (a := 2/3) (b := 3/4) (C := 1) hq hc ht (fun _ ↦ final_coprime hq)
    sdiff_subset (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  · intro F hF x hx hx'
    have h := (mem_sift.mp hF).1.2
    constructor
    · linarith [(height_bounds hq).1,mul_lt_mul_of_pos_right hx (height_pos hq)]
    · linarith [mul_le_mul_of_nonneg_right hx'.le (Nat.cast_nonneg (α := ℝ) F),gap_pos hq]
  · intro F hF x hx hx' U hu v hv e hit
    refine mem_sdiff.mpr ⟨hv,?_⟩
    intro h
    obtain ⟨t,ht,rfl⟩ := mem_image.mp h
    exact no_small_hit hK hq hd hF hx hx' hu (hs ht) (R.mult_spec (hg t ht).1) (hg t ht).2 hit

/-- Sieve out every prime up to K simultaneously. The extra loss is at most
2√(2K+1), and the extra error factor is at most 2^K. -/
theorem final_lower (hq : q ∈ R.H) (K : ℕ) {W : ℝ} (hw : Controlled R.n W) :
    R.gap q ≤ 4 * sieveCost K * (((R.finalTests q K).card : ℝ) * loss q + 2^K * W) := by
  let T := q.primeFactors ∪ smallPrimes K
  have hp := (mem_holes.mp hq).1
  have hd := gap_pos hq
  have he := (abs_le.mp (sift_error T (fun _ ↦ sieve_prime) hd.le
    (show R.gap q ≤ 5 * R.gap q / 4 by linarith))).1
  have h₁ : R.gap q * (freq q * density (smallPrimes K)) ≤
      4 * (((R.finalTests q K).card : ℝ) + 2^T.card) := by
    have h := density_union (s := q.primeFactors) (t := smallPrimes K)
      (fun _ ↦ Nat.prime_of_mem_primeFactors) (fun _ ↦ small_prime)
    apply le_trans (mul_le_mul_of_nonneg_left h hd.le)
    unfold finalTests
    unfold T at he ⊢
    linarith
  have h₂ : 2 ^ T.card * loss q ≤ 2 ^ K * W := by
    have hc : T.card ≤ K + q.primeFactors.card := by
      have h := card_union_le q.primeFactors (smallPrimes K)
      unfold T
      have := small_card K
      omega
    calc
      _ ≤ 2 ^ (K + q.primeFactors.card) * loss q :=
        mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hc) (loss_pos q).le
      _ ≤ _ := by
        rw [pow_add,mul_assoc]
        exact mul_le_mul_of_nonneg_left (hw.error hp (mem_holes.mp hq).2.1.le) (by positivity)
  have hs := prime_product (fun _ ↦ small_prime) (small_card K)
  have hl := loss_pos q
  have hcost := zero_lt_one.trans_le (cost_one K)
  calc
    _ ≤ R.gap q * (sieveCost K * density (smallPrimes K)) :=
      le_mul_of_one_le_right hd.le hs
    _ = sieveCost K * (R.gap q * (freq q * density (smallPrimes K)) * loss q) := by
      rw [mul_assoc (R.gap q) _ (loss q),mul_right_comm (freq q),loss_cancel]
      ring
    _ ≤ sieveCost K * (4 * (((R.finalTests q K).card : ℝ) + 2^T.card) * loss q) := by gcongr
    _ ≤ _ := by linarith [mul_le_mul_of_nonneg_left h₂ hcost.le]
