module

public import CoprimeClearance.Parameters
public import Mathlib.NumberTheory.PrimeCounting
import Mathlib.NumberTheory.Chebyshev
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Bound the small speeds by injecting them into the primes and the unit.
Use the Chebyshev upper bound at a fixed multiple of the cardinality. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Finset Filter

theorem few_small {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v)
    (hco : ∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) (X : ℝ) :
    (V.filter fun v : ℕ => (v : ℝ) ≤ X).card ≤ ⌊X⌋₊.primeCounting + 1 := by
  rw [← Nat.primesLE_card_eq_primeCounting]
  refine le_trans ?_ (card_insert_le 1 _)
  apply card_le_card_of_injOn Nat.minFac
  · intro v h
    obtain ⟨h₁, h₂⟩ := mem_filter.mp h
    by_cases he : v = 1
    · simp [he]
    exact mem_insert_of_mem (Nat.mem_primesLE.mpr
      ⟨(Nat.minFac_le (hv v h₁)).trans (Nat.le_floor h₂), Nat.minFac_prime he⟩)
  · intro u hu v hv' he
    by_contra hn
    have hg := (hco u (mem_filter.mp hu).1 v (mem_filter.mp hv').1 hn).gcd_eq_one
    have hd : u.minFac ∣ Nat.gcd u v :=
      Nat.dvd_gcd (Nat.minFac_dvd u) (he.symm ▸ Nat.minFac_dvd v)
    rw [hg] at hd
    have he₁ := Nat.eq_one_of_dvd_one hd
    have he₂ : v.minFac = 1 := he.symm.trans he₁
    exact hn ((by_contra fun h => (Nat.minFac_prime h).ne_one he₁ : u = 1).trans
      (by_contra fun h => (Nat.minFac_prime h).ne_one he₂ : v = 1).symm)

theorem small_density {V : Finset ℕ} (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hco : ∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v)
    {c : ℝ} (hc : 0 < c) (T : ℝ) :
    smallRatioDensity V c T ≤
      (2 * c / V.card * ((⌊T / (2 * c) * V.card⌋₊.primeCounting : ℝ) + 1)) ^ 2 := by
  let X := T / (2 * c) * V.card
  let W := V.filter fun v : ℕ => (v : ℝ) ≤ X
  have hn' : (0 : ℝ) < V.card := by exact_mod_cast (show 0 < V.card by omega)
  have hs : ((V ×ˢ V).filter fun q => q.1 ≠ q.2 ∧
      (max q.1 q.2 : ℕ) * (2 * c / V.card) ≤ T * Nat.gcd q.1 q.2) ⊆ W ×ˢ W := by
    intro q hq
    obtain ⟨h, hne, hb⟩ := mem_filter.mp hq
    obtain ⟨h₁, h₂⟩ := mem_product.mp h
    rw [(hco _ h₁ _ h₂ hne).gcd_eq_one, Nat.cast_one, mul_one] at hb
    have hm : ((max q.1 q.2 : ℕ) : ℝ) ≤ X := by
      unfold X
      rw [← mul_div_right_comm, le_div_iff₀ (by positivity)]
      rwa [← mul_div_assoc, div_le_iff₀ hn'] at hb
    rw [Nat.cast_max, max_le_iff] at hm
    exact mem_product.mpr ⟨mem_filter.mpr ⟨h₁, hm.1⟩, mem_filter.mpr ⟨h₂, hm.2⟩⟩
  have hh := card_le_card hs
  rw [card_product, ← sq] at hh
  have hx : W.card ≤ ⌊X⌋₊.primeCounting + 1 := few_small hv hco X
  have hy := hh.trans (Nat.pow_le_pow_left hx 2)
  rw [mul_pow]
  unfold smallRatioDensity
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  exact_mod_cast hy

theorem sparse {c T ε : ℝ} (hc : 0 < c) (hT : 0 < T) (hε : 0 < ε) :
    ∃ N : ℕ, 2 ≤ N ∧ ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
      (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) → smallRatioDensity V c T ≤ ε := by
  let X (n : ℕ) := T / (2 * c) * n
  let r := Real.sqrt ε
  have hr : 0 < r := Real.sqrt_pos_of_pos hε
  have ht : Tendsto X atTop atTop := Tendsto.const_mul_atTop (by positivity)
    tendsto_natCast_atTop_atTop
  have hg := ht.eventually (Chebyshev.eventually_primeCounting_le zero_lt_one)
  have hl := (Real.tendsto_log_atTop.comp ht).eventually
    (eventually_ge_atTop (2 * (Real.log 4 + 1) * T / r))
  have hn := (tendsto_natCast_atTop_atTop (R := ℝ)).eventually (eventually_ge_atTop (4 * c / r))
  obtain ⟨N, hN⟩ := eventually_atTop.mp (hg.and (hl.and hn))
  refine ⟨max N 2, le_max_right .., fun V hV hv hco => ?_⟩
  obtain ⟨h₀, h₂⟩ := max_le_iff.mp hV
  obtain ⟨h₁, hlog, hn'⟩ := hN _ h₀
  have hpos : (0 : ℝ) < V.card := by exact_mod_cast (show 0 < V.card by omega)
  have hlg : 0 < Real.log (X V.card) :=
    lt_of_lt_of_le (by have : 0 < Real.log 4 := Real.log_pos (by norm_num); positivity) hlog
  have ha : 2 * c / V.card * ((⌊X V.card⌋₊.primeCounting : ℝ)) ≤ r / 2 := by
    refine (mul_le_mul_of_nonneg_left h₁ (by positivity : 0 ≤ 2 * c / V.card)).trans ?_
    rw [← mul_div_assoc, div_le_iff₀ hlg]
    rw [div_le_iff₀ hr] at hlog
    have he : 2 * c / V.card * ((Real.log 4 + 1) * X V.card) = (Real.log 4 + 1) * T := by
      unfold X
      field_simp
    rw [he]
    change 2 * (Real.log 4 + 1) * T ≤ Real.log (X V.card) * r at hlog
    linarith
  have hb : 2 * c / V.card ≤ r / 2 := by
    rw [div_le_iff₀ hpos]
    rw [div_le_iff₀ hr] at hn'
    linarith
  refine (small_density h₂ hv hco hc T).trans ?_
  have he : r ^ 2 = ε := Real.sq_sqrt hε.le
  refine le_trans ?_ he.le
  refine pow_le_pow_left₀ (by positivity) ?_ 2
  change 2 * c / V.card * ((⌊X V.card⌋₊.primeCounting : ℝ) + 1) ≤ r
  linarith

end CoprimeClearance
