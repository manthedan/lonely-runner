import DoubleGap.Scale

/-! Finite prime bounds in the multiplicative moment argument.

All numerical checks reduce in the kernel. We sieve by the divisors up to
43 before summing and multiplying. Only the inclusion of the primes in
this sieve is needed. The upper bounds for the hundredth roots are generated
by integer bisection and then checked by taking hundredth powers.
-/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace PrimeCert

def pass (p : ℕ) : Bool :=
  decide (2 ≤ p) &&
    [2,3,5,7,11,13,17,19,23,29,31,37,41,43].all
      (fun d => (p ≤ d) || (p % d != 0))

def accepted (N : ℕ) := (Finset.range (N+1)).filter fun p => pass p

lemma prime_pass {p : ℕ} (hp : p.Prime) : pass p = true := by
  rw [pass, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true]
  refine ⟨hp.two_le,?_⟩
  intro d hd
  have hd' : d ≠ 1 := by
    intro h
    subst d
    simp at hd
  by_cases h : p % d = 0
  · have he := (hp.eq_one_or_self_of_dvd d (Nat.dvd_of_mod_eq_zero h)).resolve_left hd'
    simp [he]
  · simp [h]

lemma subset (N : ℕ) : primesTo N ⊆ accepted N := by
  intro p hp
  obtain ⟨hp,hp'⟩ := Finset.mem_filter.mp hp
  exact Finset.mem_filter.mpr ⟨hp,prime_pass hp'⟩

lemma two_le {N p : ℕ} (hp : p ∈ accepted N) : 2 ≤ p := by
  have h := (Finset.mem_filter.mp hp).2
  rw [pass, Bool.and_eq_true, decide_eq_true_eq] at h
  exact h.1

/-- Unit of fixed-point arithmetic. -/
def U : ℕ := 1000000

/-- Upper bound on the frequency with denominator U. -/
def c (p : ℕ) : ℕ :=
  if p = 2 then 100100 else if p = 3 then 108000 else if p = 5 then 156000
  else 41000+(U+p-1)/p

/-- Exponents with denominator 100. -/
def h (p : ℕ) := (2*U-9*c p)/20000
def e (p : ℕ) := (4500*c p^2)/(8*U^2)+1

def bisect (b d : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, _, hi => hi
  | i+1, lo, hi =>
    let m := (lo+hi)/2
    if b*m^100 < d then bisect b d i m hi else bisect b d i lo m

def t (p : ℕ) := bisect (p^h p) (U^100) 21 0 U
def w (p : ℕ) := bisect 1 (p^e p*U^100) 22 U (2*U)
def num (p : ℕ) := (p-1)*U
def den (p : ℕ) := p*(U-t p)
def numerator (p : ℕ) :=
  if p ≤ 19 then ((p-1)*den p+num p)*w p else num p
def denominator (p : ℕ) :=
  if p ≤ 19 then p*U*den p else den p

def approx (p : ℕ) : ℝ := (numerator p:ℝ) / denominator p

set_option maxRecDepth 20000 in
set_option maxHeartbeats 20000000 in
lemma squares_check :
    (∑ p ∈ accepted 6, c p ^ 2) ≤ 46100000000 ∧
    (∑ p ∈ accepted 16, c p ^ 2) ≤ 112000000000 ∧
    (∑ p ∈ accepted 700, c p ^ 2) ≤ 394000000000 := by
  decide +kernel

set_option maxRecDepth 20000 in
set_option maxHeartbeats 20000000 in
lemma roots_check : ∀ p ∈ accepted 2000,
    t p < U ∧ U^100 ≤ (t p)^100*p^h p ∧
    20000*h p+9*c p ≤ 2*U ∧
    denominator p ≤ numerator p ∧
    (p ≤ 19 → 4500*c p^2 ≤ 8*U^2*e p ∧ p^e p*U^100 ≤ (w p)^100) := by
  decide +kernel

set_option maxRecDepth 20000 in
set_option maxHeartbeats 20000000 in
lemma product_check : (∏ p ∈ accepted 2000, numerator p) ≤
    83 * ∏ p ∈ accepted 2000, denominator p := by
  decide +kernel

end PrimeCert
end LonelyRunner.DoubleGap
