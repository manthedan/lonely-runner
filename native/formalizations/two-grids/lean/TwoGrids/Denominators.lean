module

public import TwoGrids.Counts

/-! Denominators in a short progression with small reciprocal prime sum. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

variable {N x K t p : ℕ}

theorem strikes (hx : x.Coprime K) (hp : 0 < p) :
    (#{i ∈ range t | p ∈ (x+K*i).primeFactors} : ℝ) ≤ (t : ℝ)/p+1 := by
  by_cases hc : p.Coprime K
  · have e : {i ∈ range t | p ∈ (x+K*i).primeFactors} ⊆
        {i ∈ range t | p ∣ x+K*i} := by
      intro i hi
      obtain ⟨h,h'⟩ := mem_filter.mp hi
      exact mem_filter.mpr ⟨h,(Nat.mem_primeFactors.mp h').2.1⟩
    have le := (card_le_card e).trans (Sieve.strike_bound hc hp x t)
    apply le_trans (Nat.cast_le.mpr le)
    rw [Nat.cast_add_one]
    apply add_le_add_left _ _
    rw [le_div_iff₀ (by positivity : (0 : ℝ) < p)]
    exact_mod_cast (Nat.div_mul_le_self (t-1) p).trans (Nat.sub_le _ _)
  · have he : {i ∈ range t | p ∈ (x+K*i).primeFactors} = ∅ := by
      apply eq_empty_of_forall_notMem
      intro i hi
      have dv := (Nat.mem_primeFactors.mp (mem_filter.mp hi).2).2.1
      exact hc (Nat.Coprime.of_dvd_left dv ((Nat.coprime_add_mul_left_left ..).mpr hx))
    rw [he,card_empty,Nat.cast_zero]
    positivity

theorem ap_load (hx : x.Coprime K) (hk : 6 ∣ K) (hu : ∀ i < t, x+K*i ≤ N) :
    ∑ i ∈ range t, load (x+K*i) ≤ (t : ℝ)/4 + 2*√(N : ℝ) := by
  have sub (i : ℕ) (hi : i ∈ range t) : (x+K*i).primeFactors ⊆ Ioc 4 N := by
    intro p hp
    obtain ⟨pr,dv,ne⟩ := Nat.mem_primeFactors.mp hp
    refine mem_Ioc.mpr ⟨?_,(Nat.le_of_dvd (Nat.pos_of_ne_zero ne) dv).trans (hu i (mem_range.mp hi))⟩
    have hc : p.Coprime K := Nat.Coprime.of_dvd_left dv ((Nat.coprime_add_mul_left_left ..).mpr hx)
    have hnd := pr.coprime_iff_not_dvd.mp (Nat.Coprime.of_dvd_right hk hc)
    have := pr.two_le
    by_contra! h
    interval_cases p <;> first | exact hnd (by decide) | exact (by decide : ¬Nat.Prime 4) pr
  calc
    _ = ∑ i ∈ range t, ∑ p ∈ Ioc 4 N, if p ∈ (x+K*i).primeFactors then 1/(p : ℝ) else 0 := by
      apply sum_congr rfl
      intro i hi
      rw [sum_ite_mem,inter_eq_right.mpr (sub i hi)]
      rfl
    _ ≤ ∑ p ∈ Ioc 4 N, ((t : ℝ) * (1/(p : ℝ)^2) + 1/p) := by
      rw [sum_comm]
      apply sum_le_sum
      intro p hp
      have hp' : 0 < p := by have := (mem_Ioc.mp hp).1; omega
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      apply le_trans (mul_le_mul_of_nonneg_right (strikes (t := t) hx hp') (by positivity))
      apply le_of_eq
      ring
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum]
      have e := mul_le_mul_of_nonneg_left (reciprocal_tail 4 N (by decide)) (Nat.cast_nonneg (α := ℝ) t)
      have h : ∑ p ∈ Ioc 4 N, 1/(p : ℝ) ≤ ∑ p ∈ Ioc 0 N, 1/(p : ℝ) :=
        sum_le_sum_of_subset_of_nonneg (Ioc_subset_Ioc (by decide) le_rfl) (by intros; positivity)
      norm_num only [Nat.cast_ofNat] at e
      linarith [harmonic N]

theorem many_good (hx : x.Coprime K) (hk : 6 ∣ K) (hu : ∀ i < t, x+K*i ≤ N)
    {X : ℝ} (ht : 7 * X / 8 ≤ t) (hX : 32*√(N : ℝ) ≤ X) :
    X/8 ≤ (#{i ∈ range t | load (x+K*i) ≤ 3/8} : ℝ) := by
  let bad := {i ∈ range t | ¬load (x+K*i) ≤ 3/8}
  have h : (#bad : ℝ) * (3/8) ≤ ∑ i ∈ range t, load (x+K*i) := by
    calc
      _ = ∑ _i ∈ bad, (3/8 : ℝ) := by rw [sum_const,nsmul_eq_mul]
      _ ≤ ∑ i ∈ bad, load (x+K*i) := sum_le_sum fun _ h => (not_le.mp (mem_filter.mp h).2).le
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset ..) fun _ _ _ =>
        sum_nonneg (fun _ _ => by positivity)
  have e : (#{i ∈ range t | load (x+K*i) ≤ 3/8} : ℝ) + #bad = t := by
    exact_mod_cast (card_filter_add_card_filter_not (s := range t)
      (fun i => load (x+K*i) ≤ 3/8)).trans (card_range t)
  linarith [ap_load hx hk hu]

/-- Denominators in the slack window with a small reciprocal prime sum. -/
def Good (e : ℝ) (N q : ℕ) : Prop :=
  (1-e)*N < q ∧ (q : ℝ) ≤ (1-e/2)*N ∧ load q ≤ 3/8

variable {e : ℝ} {q : ℕ}

theorem Good.bounds (h : Good e N q) (he : 0 < e) (hu : e ≤ 1/2) :
    0 < q ∧ q ≤ N ∧ (N : ℝ)/2 ≤ q := by
  have hl : (N : ℝ)/2 ≤ (1-e)*N := by nlinarith [Nat.cast_nonneg (α := ℝ) N]
  have hh : (1-e/2)*N ≤ N := by nlinarith [Nat.cast_nonneg (α := ℝ) N]
  have hp : (0 : ℝ) < q := by linarith [h.1,Nat.cast_nonneg (α := ℝ) N]
  exact ⟨by exact_mod_cast hp, by exact_mod_cast h.2.1.trans hh, hl.trans h.1.le⟩

/-- Take consecutive representatives of 1 modulo 6C and keep those with load at most 3/8. -/
theorem good_denominators (he : 0 < e) (hu : e ≤ 1/2) (hn : 1 ≤ N)
    {C : ℕ} (hc : 0 < C) (hsize : 384 * (C : ℝ) * √(N : ℝ) ≤ e*N) :
    ∃ Q : Finset ℕ, e*N/(96*C) ≤ (#Q : ℝ) ∧
      ∀ q ∈ Q, Good e N q ∧ q.Coprime C := by
  let K := 6*C
  have hk : 0 < K := by unfold K; positivity
  have hk' : (0 : ℝ) < K := by positivity
  have hk6 : (K : ℝ) = 6*C := by unfold K; push_cast; rfl
  let A := (1-e)*N
  let X := e*N/(2*K)
  have hX : 32 * √(N : ℝ) ≤ X := by
    unfold X
    rw [le_div_iff₀ (by positivity),hk6]
    linarith
  have hn' : (1 : ℝ) ≤ N := by exact_mod_cast hn
  have hx16 : 16 ≤ X := by nlinarith [Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) N),Real.sqrt_nonneg (N : ℝ)]
  let t := ⌊7*X/8⌋₊+1
  let x := K * (⌊A/K⌋₊+1) + 1
  have hx : x.Coprime K := (Nat.coprime_mul_left_add_left ..).mpr (Nat.coprime_one_left _)
  have hlow : 7*X/8 ≤ (t : ℝ) := by rw [show (t : ℝ) = _ + 1 from Nat.cast_add_one _]; exact (Nat.lt_floor_add_one _).le
  have htop : (t : ℝ)+1 ≤ X := by
    unfold t
    rw [Nat.cast_add_one]
    linarith [Nat.floor_le (show 0 ≤ 7*X/8 by linarith)]
  have window (i : ℕ) (hi : i < t) : A < (↑(x+K*i) : ℝ) ∧ (↑(x+K*i) : ℝ) ≤ (1-e/2)*N := by
    have ha : 0 ≤ A := mul_nonneg (by linarith) (Nat.cast_nonneg _)
    have l := (div_lt_iff₀' hk').mp (Nat.lt_floor_add_one (A/K))
    have u := (le_div_iff₀' hk').mp (Nat.floor_le (div_nonneg ha hk'.le))
    have ti : (i : ℝ)+1 ≤ t := by exact_mod_cast hi
    have w : (K : ℝ)*X = e*N/2 := by unfold X; field_simp
    have h1 : (1 : ℝ) ≤ K := by exact_mod_cast hk
    unfold x
    push_cast
    constructor
    · linarith [mul_nonneg hk'.le (Nat.cast_nonneg (α := ℝ) i)]
    · unfold A at u
      linarith [mul_le_mul_of_nonneg_left (show (i : ℝ)+2 ≤ X by linarith) hk'.le]
  have ub (i : ℕ) (hi : i < t) : x+K*i ≤ N := by
    have h : (1-e/2)*N ≤ N := by nlinarith
    exact_mod_cast (window i hi).2.trans h
  let S := {i ∈ range t | load (x+K*i) ≤ 3/8}
  refine ⟨S.image (fun i => x+K*i),?_,?_⟩
  · rw [card_image_of_injective _ (fun _ _ h => Nat.eq_of_mul_eq_mul_left hk (Nat.add_left_cancel h))]
    have eq : e*N/(96*C) = X/8 := by unfold X; rw [hk6]; ring
    rw [eq]
    exact many_good hx (dvd_mul_right ..) ub hlow hX
  · intro q hq
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hq
    obtain ⟨hi,h⟩ := mem_filter.mp hi
    have hv := window i (mem_range.mp hi)
    exact ⟨⟨hv.1,hv.2,h⟩,Nat.Coprime.of_dvd_right (dvd_mul_left C 6)
      ((Nat.coprime_add_mul_left_left ..).mpr hx)⟩

end
end TwoGrids.Mass
