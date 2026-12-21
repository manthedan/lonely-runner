module

public import TwoGrids.Ranks

/-! Counting after successive prime exclusions. The error is expressed
in units of interval length, after dividing by the surviving density. -/
@[expose] public section

open Finset

namespace TwoGrids.Sieve

/-- Integral majorant for the normalized counting error after each prime exclusion. -/
def err : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | 2 => 4
  | 3 => 11
  | 4 => 27
  | 5 => 61
  | 6 => 134
  | 7 => 286
  | n+8 => 605 * 3^n

theorem next_err (n p : ℕ) (hp : primeBound n ≤ p) :
    2*p*err n + p ≤ (p-1)*err (n+1) + 1 := by
  by_cases h : n ≤ 7
  · interval_cases n <;> norm_num [err, primeBound] at * <;> omega
  · obtain ⟨k,rfl⟩ : ∃ k, n = k+8 := ⟨n-8,by omega⟩
    have h19 : 19 ≤ p := hp
    rw [err, show k + 8 + 1 = (k+1)+8 by omega, err, pow_succ]
    have e : 0 < 3^k := by positivity
    obtain ⟨b,rfl⟩ : ∃ b, p = b+19 := ⟨p-19,by omega⟩
    rw [show b+19-1 = b+18 by omega]
    nlinarith [Nat.mul_le_mul_left b (show 1 ≤ 3^k by omega)]

theorem growth {n : ℕ} (h : 8 ≤ n) : 16 * err n ^ 2 ≤ primorial n := by
  induction n, h using Nat.le_induction with
  | base => decide
  | succ n h ih =>
    obtain ⟨k,rfl⟩ : ∃ k, n = k+8 := ⟨n-8,by omega⟩
    rw [primorial, show primeBound (k+8) = 19 by rfl]
    have he : err (k+8+1) = 3 * err (k+8) := by
      rw [show k + 8 + 1 = (k+1)+8 by omega, err, err, pow_succ]
      ring
    rw [he]
    nlinarith

def survivors (s : Finset ℕ) (m M : ℕ) :=
  (Ioc m M).filter fun x => ∀ p ∈ s, ¬p ∣ x

/-- The survivors divisible by p correspond to survivors on the interval with both endpoints
divided by p and rounded down. -/
theorem count_insert {s : Finset ℕ} {p : ℕ} (hp : p.Prime) (hs : Primes s)
    (lt : ∀ q ∈ s, q < p) (m M : ℕ) :
    #(survivors (insert p s) m M) + #(survivors s (m/p) (M/p)) = #(survivors s m M) := by
  have e : survivors (insert p s) m M = (survivors s m M).filter (fun x => ¬p ∣ x) := by
    ext x
    simp only [survivors, mem_filter, forall_mem_insert]
    tauto
  have f : #(survivors s (m/p) (M/p)) = #((survivors s m M).filter (fun x => p ∣ x)) := by
    apply card_bij (fun i _ => i*p)
    · intro i hi
      simp only [survivors, mem_filter, mem_Ioc] at hi ⊢
      refine ⟨⟨⟨(Nat.div_lt_iff_lt_mul hp.pos).mp hi.1.1,
        (Nat.le_div_iff_mul_le hp.pos).mp hi.1.2⟩, ?_⟩,dvd_mul_left ..⟩
      intro q hq
      have hc := (Nat.coprime_primes (hs q hq) hp).mpr (lt q hq).ne
      exact fun h => hi.2 q hq (hc.dvd_of_dvd_mul_right h)
    · exact fun _ _ _ _ eq => Nat.eq_of_mul_eq_mul_right hp.pos eq
    · intro x hx
      simp only [survivors, mem_filter, mem_Ioc] at hx
      obtain ⟨⟨⟨hl,hu⟩,free⟩,dv⟩ := hx
      have eq := Nat.div_mul_cancel dv
      refine ⟨x/p, ?_,eq⟩
      simp only [survivors, mem_filter, mem_Ioc]
      refine ⟨⟨(Nat.div_lt_iff_lt_mul hp.pos).mpr (by rwa [eq]),
        Nat.div_le_div_right hu⟩, ?_⟩
      intro q hq h
      exact free q hq (eq ▸ dvd_mul_of_dvd_left h p)
  rw [e,f,add_comm]
  exact card_filter_add_card_filter_not _

theorem div_error (x p : ℕ) (hp : 0 < p) :
    0 ≤ (x : ℝ) - p * ((x / p : ℕ) : ℝ) ∧
      (x : ℝ) - p * ((x / p : ℕ) : ℝ) ≤ p - 1 := by
  have e : (p : ℝ) * ((x/p : ℕ) : ℝ) + (x%p : ℕ) = x := by exact_mod_cast Nat.div_add_mod x p
  have h : ((x%p : ℕ) : ℝ) + 1 ≤ p := by exact_mod_cast Nat.mod_lt x hp
  constructor <;> linarith [Nat.cast_nonneg (α := ℝ) (x%p)]

theorem step {p e f X Y U V : ℝ} (hp : 1 < p) (he : 2*p*e + p ≤ (p-1)*f + 1)
    (hx : |X - U| ≤ e) (hy : |Y - V| ≤ e) (hv : |U - p*V| ≤ p-1) :
    |p/(p-1)*(X-Y) - U| ≤ f := by
  rw [div_mul_eq_mul_div, div_sub' (by linarith : p-1 ≠ 0), abs_div,
    abs_of_pos (by linarith : 0 < p-1), div_le_iff₀ (by linarith), abs_le]
  obtain ⟨hl,hu⟩ := abs_le.mp hv
  have h₁ := mul_le_mul_of_nonneg_left (abs_le.mp hx).1 (by linarith : 0 ≤ p)
  have h₂ := mul_le_mul_of_nonneg_left (abs_le.mp hx).2 (by linarith : 0 ≤ p)
  have h₃ := mul_le_mul_of_nonneg_left (abs_le.mp hy).1 (by linarith : 0 ≤ p)
  have h₄ := mul_le_mul_of_nonneg_left (abs_le.mp hy).2 (by linarith : 0 ≤ p)
  constructor <;> linarith

/-- Normalize the count by a common factor c for every interval. In the induction c is
multiplied by p/(p−1) for each new prime. -/
theorem discrepancy {s : Finset ℕ} (hs : Primes s) :
    ∃ c : ℝ, ∀ m M : ℕ, m ≤ M →
      |c * #(survivors s m M) - ((M : ℝ)-m)| ≤ err s.card := by
  induction s using Finset.induction_on_max with
  | empty =>
    refine ⟨1, fun m M hm => ?_⟩
    simp [survivors, Nat.card_Ioc, Nat.cast_sub hm, err]
  | insert p s lt ih =>
    have hp := hs p (mem_insert_self ..)
    obtain ⟨c,hc⟩ := ih hs.sub
    have pp : (1 : ℝ) < p := by exact_mod_cast hp.one_lt
    refine ⟨(p : ℝ)/(p-1)*c, fun m M hm => ?_⟩
    have e := count_insert hp hs.sub lt m M
    have eq : (#(survivors (insert p s) m M) : ℝ) =
        #(survivors s m M) - (#(survivors s (m/p) (M/p)) : ℝ) := by
      apply eq_sub_of_add_eq
      exact_mod_cast e
    rw [eq, mul_assoc, mul_sub c, card_insert_of_notMem (show p ∉ s from fun h => (lt p h).false)]
    refine step pp ?_ (hc m M hm) (hc (m/p) (M/p) (Nat.div_le_div_right hm)) ?_
    · have bound := next_err _ p (rank_lower hp hs.sub lt)
      rw [show (p : ℝ) - 1 = ((p-1 : ℕ) : ℝ) by rw [Nat.cast_sub hp.one_lt.le, Nat.cast_one]]
      exact_mod_cast bound
    · rw [abs_le]
      obtain ⟨h₁,h₂⟩ := div_error m p hp.pos
      obtain ⟨h₃,h₄⟩ := div_error M p hp.pos
      constructor <;> linarith

theorem long_sieve {u m D : ℕ} (hu : 0 < u) (hw : 8 ≤ u.primeFactors.card)
    (hm : m ≤ D) (hl : u < 16 * (D-m)^2) :
    ∃ q, m < q ∧ q ≤ D ∧ q.Coprime u := by
  have he := (growth hw).trans (primorial_dvd_bound hu)
  have h : err u.primeFactors.card < D-m := by
    by_contra! h
    exact hl.not_ge ((Nat.mul_le_mul_left 16 (Nat.pow_le_pow_left h 2)).trans he)
  obtain ⟨c,hc⟩ := discrepancy (factor_primes u)
  have hn : (survivors u.primeFactors m D).Nonempty := by
    by_contra! bad
    have ht := (abs_le.mp (hc m D hm)).1
    rw [bad,card_empty,Nat.cast_zero,mul_zero] at ht
    have ht' : (err u.primeFactors.card : ℝ) + m < D := by
      exact_mod_cast (show err u.primeFactors.card + m < D by omega)
    linarith
  obtain ⟨q,hq⟩ := hn
  obtain ⟨hq,hf⟩ := mem_filter.mp hq
  exact ⟨q,(mem_Ioc.mp hq).1,(mem_Ioc.mp hq).2,coprime_of_free hu hf⟩

end TwoGrids.Sieve
