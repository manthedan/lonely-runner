module

public import TwoGrids.Counts
public import Mathlib.NumberTheory.ArithmeticFunction.Misc
public import Mathlib.Algebra.GCDMonoid.Nat

/-! Explicit fourth-root divisor bound and the exceptional gcd counts. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

def overhead (p : ℕ) : ℕ := if p < 5 then 4 else if p < 16 then 2 else 1

theorem local_divisors (p k : ℕ) (hp : 2 ≤ p) :
    (k+1)^4 ≤ overhead p ^ 4 * p^k := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    by_cases h : k ≤ 5
    · unfold overhead
      split_ifs with hl hu
      · apply le_trans _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hp k))
        interval_cases k <;> decide
      · apply le_trans _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (show 5 ≤ p by omega) k))
        interval_cases k <;> decide
      · apply le_trans _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (show 16 ≤ p by omega) k))
        interval_cases k <;> decide
    obtain ⟨j,rfl⟩ : ∃ j, k = j+6 := ⟨k-6,by omega⟩
    rw [pow_succ p, ← mul_assoc]
    apply le_trans _ (Nat.mul_le_mul (ih (j+5) (by omega)) hp)
    nlinarith only [Nat.zero_le j, Nat.zero_le (j^2), Nat.zero_le (j^3), Nat.zero_le (j^4)]

theorem overhead_bound (n : ℕ) : ∏ p ∈ n.primeFactors, overhead p ≤ 256 := by
  let P : Finset ℕ := {2,3,5,7,11,13}
  have sub : n.primeFactors.filter (fun p => overhead p ≠ 1) ⊆ P := by
    intro p hp
    obtain ⟨h,h'⟩ := mem_filter.mp hp
    have pr := Sieve.factor_primes n p h
    have hl := pr.two_le
    have hu : p < 16 := by unfold overhead at h'; split_ifs at h' <;> omega
    unfold P
    interval_cases p <;> revert pr <;> decide
  rw [← prod_filter_ne_one]
  apply le_trans (prod_le_prod_of_subset_of_one_le sub ?_) (by unfold P; decide)
  intro i _ _
  unfold overhead
  split_ifs <;> decide

theorem divisor_power {n : ℕ} (hn : 0 < n) : n.divisors.card ^ 4 ≤ 256^4 * n := by
  rw [Nat.card_divisors hn.ne', ← prod_pow]
  calc
    _ ≤ ∏ p ∈ n.primeFactors, (overhead p ^ 4 * p ^ n.factorization p) :=
      prod_le_prod fun p h => local_divisors _ _ (Sieve.factor_primes n p h).two_le
    _ ≤ _ := by
      rw [prod_mul_distrib,prod_pow,← Nat.prod_primeFactors_pow_factorization hn.ne']
      exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (overhead_bound _) _)

theorem divisor_count {n : ℕ} (hn : 0 < n) :
    (n.divisors.card : ℝ) ≤ 256 * √(√(n : ℝ)) := by
  rw [← pow_le_pow_iff_left₀ (by positivity) (by positivity) (by decide : 4 ≠ 0),mul_pow]
  have h : √(√(n : ℝ)) ^ 4 = n := by
    rw [show 4 = 2*2 by rfl,pow_mul,Real.sq_sqrt (by positivity),Real.sq_sqrt (by positivity)]
  rw [h]
  exact_mod_cast divisor_power hn

theorem gcd_product (a b c : ℕ) : a.gcd (b*c) ∣ a.gcd b * a.gcd c := by
  exact gcd_mul_dvd_mul_gcd a b c

theorem mesh_gcd {a b q r : ℕ} (hc : a.Coprime b) (ha : 0 < a) (hb : 0 < b)
    (hq : 0 < q) :
    (a*q).gcd (b*r) ≤ q.gcd b * r.gcd a * q.gcd r := by
  have e := gcd_product (a*q) b r
  rw [Nat.gcd_comm _ b,Nat.gcd_comm _ r] at e
  have f := dvd_trans e (mul_dvd_mul (gcd_product b a q) (gcd_product r a q))
  rw [hc.symm.gcd_eq_one,one_mul,Nat.gcd_comm b q,Nat.gcd_comm r q,← mul_assoc] at f
  exact Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos (Nat.gcd_pos_of_pos_right q hb)
    (Nat.gcd_pos_of_pos_right r ha)) (Nat.gcd_pos_of_pos_left r hq)) f

theorem gcd_loss {Q : Finset ℕ} {N b : ℕ} (sub : Q ⊆ Ioc 0 N)
    (hb : 0 < b) {T : ℝ} (ht : 0 < T) :
    (#{q ∈ Q | T < q.gcd b} : ℝ) ≤ b.divisors.card * ((N : ℝ)/T) := by
  let F := fun d : ℕ => if T < d then {q ∈ Ioc 0 N | d ∣ q} else ∅
  rw [← nsmul_eq_mul, ← sum_const]
  apply cover_bound F
  · intro q hq
    obtain ⟨h,he⟩ := mem_filter.mp hq
    refine ⟨q.gcd b,Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_right ..,hb.ne'⟩,?_⟩
    simp only [F,ite_eq_left he]
    exact mem_filter.mpr ⟨sub h,Nat.gcd_dvd_left ..⟩
  · intro d hd
    unfold F
    split_ifs with h
    · exact (multiple_count (Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp hd).1 hb)).trans
        (div_le_div_of_nonneg_left (by positivity) ht h.le)
    · simp; positivity

theorem pair_loss {Q R : Finset ℕ} {N : ℕ} (sqQ : Q ⊆ Ioc 0 N) (sr : R ⊆ Ioc 0 N)
    {Y : ℝ} (hy : 2 ≤ Y) :
    (#{z ∈ Q ×ˢ R | Y < z.1.gcd z.2} : ℝ) ≤ 2 * (N : ℝ)^2 / Y := by
  let k := ⌊Y⌋₊
  have hk : 0 < k := by
    have h : 2 ≤ k := Nat.le_floor (by norm_num; exact hy)
    omega
  let F := fun d : ℕ => {q ∈ Ioc 0 N | d ∣ q}
  calc
    _ ≤ ∑ d ∈ Ioc k N, (N : ℝ)^2 * (1/(d : ℝ)^2) := by
      apply cover_bound (fun d => F d ×ˢ F d)
      · rintro ⟨q,r⟩ h
        obtain ⟨h,e⟩ := mem_filter.mp h
        obtain ⟨hq,hr⟩ := mem_product.mp h
        obtain ⟨l,u⟩ := mem_Ioc.mp (sqQ hq)
        have hlt : (k : ℝ) < q.gcd r := (Nat.floor_le (by linarith : 0 ≤ Y)).trans_lt e
        refine ⟨q.gcd r,mem_Ioc.mpr ⟨by exact_mod_cast hlt,
          (Nat.le_of_dvd l (Nat.gcd_dvd_left ..)).trans u⟩,?_⟩
        exact mem_product.mpr ⟨mem_filter.mpr ⟨sqQ hq,Nat.gcd_dvd_left ..⟩,
          mem_filter.mpr ⟨sr hr,Nat.gcd_dvd_right ..⟩⟩
      · intro d hd
        rw [card_product,Nat.cast_mul,← sq,mul_one_div,← div_pow]
        exact pow_le_pow_left₀ (by positivity) (multiple_count (hk.trans (mem_Ioc.mp hd).1)) _
    _ ≤ _ := by
      rw [← mul_sum]
      have h : Y ≤ 2*(k : ℝ) := by
        have e : Y < (k : ℝ) + 1 := Nat.lt_floor_add_one _
        linarith
      have he : 1/(k : ℝ) ≤ 2/Y := by
        rw [div_le_div_iff₀ (by positivity) (by linarith)]; linarith
      exact (mul_le_mul_of_nonneg_left ((reciprocal_tail k N hk).trans he) (sq_nonneg (N : ℝ))).trans
        (by exact le_of_eq (by ring))

end
end TwoGrids.Mass
