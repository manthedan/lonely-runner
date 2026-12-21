module

public import TwoGrids.Divisors
public import TwoGrids.Denominators

/-! For large reduced height, keep many denominator pairs whose two
lifted periods have sufficiently small common divisor. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

def cutoff (e : ℝ) := 2^124 / e^10

/-- Upper bound on each cross gcd after discarding exceptional denominators. -/
def gate (e : ℝ) (b : ℕ) := 131072 * √(√(b : ℝ)) / e

/-- Upper bound on the gcd of the two chosen denominators. -/
def cap (e : ℝ) := 65536 / e^2

variable {a b N : ℕ} {e : ℝ}

theorem cutoff_big (he : 0 < e) (hu : e ≤ 1/2) : 1024 ≤ cutoff e := by
  unfold cutoff
  rw [le_div_iff₀ (by positivity)]
  have h := pow_le_one₀ he.le (show e ≤ 1 by linarith) (n := 10)
  linarith

theorem supply (he : 0 < e) (hu : e ≤ 1/2)
    (hN : (384 * cutoff e ^ 2 / e)^2 ≤ N) {C : ℕ} (hc : 0 < C) (hC : C ≤ cutoff e ^ 2) :
    1 ≤ N ∧ ∃ Q : Finset ℕ, e*N/(96*C) ≤ (#Q : ℝ) ∧
      ∀ q ∈ Q, Good e N q ∧ q.Coprime C := by
  have h : 384 * cutoff e ^ 2 / e ≤ √(N : ℝ) := by
    simpa [Real.sqrt_sq (show 0 ≤ 384 * cutoff e ^ 2 / e by positivity)] using Real.sqrt_le_sqrt hN
  have hp : (1 : ℝ) ≤ C := by exact_mod_cast hc
  have hl : (1 : ℝ) ≤ √(N : ℝ) := by nlinarith [(div_le_iff₀ he).mp h]
  have hn : 1 ≤ N := by
    by_contra! h'
    rw [show N = 0 by omega] at hl
    norm_num at hl
  refine ⟨hn,good_denominators he hu hn hc ?_⟩
  have t : 384 * (C : ℝ) ≤ √(N : ℝ) * e := by linarith [(div_le_iff₀ he).mp h]
  have f := mul_le_mul_of_nonneg_right t (Real.sqrt_nonneg (N : ℝ))
  linarith [congrArg (fun x => x*e) (Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) N))]

theorem gate_pos (he : 0 < e) (hb : 0 < b) : 0 < gate e b := by unfold gate; positivity

theorem gate_loss (he : 0 < e) (ha : 0 < a) (hab : a ≤ b) (N : ℕ) :
    a.divisors.card * ((N : ℝ)/gate e b) ≤ e*N/512 := by
  have hb := ha.trans_le hab
  have hg := gate_pos he hb
  have h := (divisor_count ha).trans (mul_le_mul_of_nonneg_left
    (Real.sqrt_le_sqrt (Real.sqrt_le_sqrt (show (a : ℝ) ≤ b by exact_mod_cast hab))) (by norm_num))
  apply le_trans (mul_le_mul_of_nonneg_right h (by positivity))
  unfold gate
  apply le_of_eq
  field_simp
  ring

theorem gate_bound (he : 0 < e) (hb : 0 < b) (hB : cutoff e < b) :
    gate e b * gate e b * cap e ≤ e*b/32/8 := by
  have u : 2^62 / e^5 ≤ √(b : ℝ) := by
    rw [← Real.sqrt_sq (by positivity : (0 : ℝ) ≤ 2^62 / e^5)]
    apply Real.sqrt_le_sqrt
    apply le_trans _ hB.le
    unfold cutoff
    rw [div_pow, ← pow_mul, ← pow_mul]
  have e₁ := (div_le_iff₀ (pow_pos he 5)).mp u
  have e₂ := mul_le_mul_of_nonneg_right e₁ (Real.sqrt_nonneg (b : ℝ))
  have eq : gate e b * gate e b * cap e = 2^50 * √(b : ℝ)/e^4 := by
    unfold gate cap
    rw [← sq, div_pow, mul_pow, Real.sq_sqrt (by positivity)]
    ring
  rw [eq,div_le_iff₀ (by positivity)]
  have e₃ : √(b : ℝ) * e^5 * √(b : ℝ) = b*e^5 := by
    rw [mul_right_comm,← sq,Real.sq_sqrt (by positivity)]
  rw [e₃] at e₂
  linarith [Real.sqrt_nonneg (b : ℝ)]

theorem retained (he : 0 < e) (ha : 0 < a) (hab : a ≤ b)
    {Q : Finset ℕ} (sub : Q ⊆ Ioc 0 N) (size : e*N/96 ≤ (#Q : ℝ)) :
    e*N/128 ≤ (#{q ∈ Q | (q.gcd a : ℝ) ≤ gate e b} : ℝ) := by
  apply le_trans _ (filter_bound _ _ (e*N/512) ?_)
  · linarith [show 0 ≤ e*N by positivity]
  · simp only [not_le]
    exact (gcd_loss sub ha (gate_pos he (ha.trans_le hab))).trans (gate_loss he ha hab _)

theorem retain_pairs (he : 0 < e) (hu : e ≤ 1/2) {Q R : Finset ℕ}
    (sq : Q ⊆ Ioc 0 N) (sr : R ⊆ Ioc 0 N)
    (hq : e*N/128 ≤ (#Q : ℝ)) (hr : e*N/128 ≤ (#R : ℝ)) :
    e^2*N^2/32768 ≤ (#{z ∈ Q ×ˢ R | (z.1.gcd z.2 : ℝ) ≤ cap e} : ℝ) := by
  have hc : 2 ≤ cap e := by
    unfold cap
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  have loss := pair_loss sq sr hc
  apply le_trans _ (filter_bound _ _ (2 * (N : ℝ)^2 / cap e) ?_)
  · rw [card_product,Nat.cast_mul]
    have eq : 2 * (N : ℝ)^2 / cap e = e^2*N^2/32768 := by
      unfold cap
      rw [div_div_eq_mul_div]
      ring
    rw [eq]
    linarith [mul_le_mul hq hr (by positivity) (by positivity)]
  · simpa only [not_le] using loss

theorem many_pairs (he : 0 < e) (hu : e ≤ 1/2) (ha : 0 < a) (hab : a ≤ b)
    (hc : a.Coprime b) (hB : cutoff e < b) (hN : (384 * cutoff e ^ 2 / e)^2 ≤ N) :
    ∃ P : Finset (ℕ × ℕ), e^2*N^2/32768 ≤ (#P : ℝ) ∧
      ∀ z ∈ P, Good e N z.1 ∧ Good e N z.2 ∧
        ((a*z.1).gcd (b*z.2) : ℝ) ≤ e*b/32/8 := by
  have h₀ := cutoff_big he hu
  obtain ⟨_,Q,hQ,h⟩ := supply he hu hN (by decide : 0 < 1) (by push_cast; nlinarith)
  rw [Nat.cast_one,mul_one] at hQ
  have sub : Q ⊆ Ioc 0 N := by
    intro q hq
    have e := (h q hq).1.bounds he hu
    exact mem_Ioc.mpr ⟨e.1,e.2.1⟩
  let R := {q ∈ Q | (q.gcd b : ℝ) ≤ gate e b}
  let S := {r ∈ Q | (r.gcd a : ℝ) ≤ gate e b}
  have hb := ha.trans_le hab
  have hr : R ⊆ Ioc 0 N := (filter_subset ..).trans sub
  have hs : S ⊆ Ioc 0 N := (filter_subset ..).trans sub
  refine ⟨_, retain_pairs he hu hr hs (retained he hb le_rfl sub hQ) (retained he ha hab sub hQ),?_⟩
  rintro ⟨q,r⟩ hz
  obtain ⟨hz,hqr⟩ := mem_filter.mp hz
  obtain ⟨hq,hr'⟩ := mem_product.mp hz
  obtain ⟨hq,gq⟩ := mem_filter.mp hq
  obtain ⟨hr',gr⟩ := mem_filter.mp hr'
  have hq' := (h q hq).1
  refine ⟨hq',(h r hr').1,?_⟩
  have ht := gate_pos he hb
  apply le_trans _ (gate_bound he hb hB)
  have h₁ := mesh_gcd (r := r) hc ha hb (hq'.bounds he hu).1
  apply le_trans (Nat.cast_le.mpr h₁)
  push_cast
  exact mul_le_mul (mul_le_mul gq gr (by positivity) ht.le) hqr (by positivity) (by positivity)

end
end TwoGrids.Mass
