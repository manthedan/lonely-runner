module

public import CoprimeOdd.Maximum
public import CoprimeOdd.Stability
public import CoprimeOdd.Liminf
public import CoprimeOdd.Types
public import CoprimeOdd.ThreeCells
public import CoprimeOdd.CoverRows

/-!
# Symmetric coprime-sum-free sets. First wave

The registered statements are in Solution. The structures below specify
the remaining proofs and have no supplied inhabitants.

* A. `attain` combines the two-prime examples and the four classes at
  nine (`multiples_lower`) with the pulled-back middle third
  (`ordinary_lower`). `ordinary_third_upper` uses `Kneser.kneser`.
  `special_upper` combines `prime_upper`, `even_upper`, `third_bound` and
  `prime_power_bound`. The even proof uses `small_intersection` in place
  of the stronger matching theorem. The proof for multiples of three
  uses `difference_overlap` and `difference_size`; the remaining cases
  need a better estimate than summing all exceptional classes.
* B. `uniformRemoval` is the finite graph theorem for positive
  representatives, `removal` restores the cyclic convention, and
  `sparse_of_free` transfers free-set stability to sparse sets.
* D. `block_partition` and `imprimitive_three` give the imprimitive
  restrictions used in the paper. `PrimitiveTypes` is the separate
  literature input. `constructed_upper` uses `upper_two_primes` and
  `cover_ordinary`. `upper_liminf` has no hypothesis about classification
  or lower bounds. `liminf_from_formula` supplies the numerical limit
  when the eventual formula is known.
-/

@[expose] public section
namespace CoprimeOdd
open Finset Filter

/-- The four fixed comparison primes in the first reduction of the paper. -/
def SmallComparison (n : ℕ) : Prop :=
  5 ∣ n ∨ 11 ∣ n ∨ 17 ∣ n ∨ 23 ∣ n

/-- At orders prime to six we need only exclude nonordinary competitors
outside the already settled orders. -/
def RemainingUpper (P : ℕ → Prop) : Prop :=
  ∀ (n : ℕ) [NeZero n], P n → Odd n → 1 < n → ¬n.Prime →
    (¬ ∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k) →
    ∀ A : Finset (ZMod n), Symmetric A → Free A →
      (3 ∣ n ∨ ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A) → A.card ≤ bound n

structure UpperInputs : Prop where
  thirds : RemainingUpper fun n => 3 ∣ n ∧ 1 < (other n).card ∧
    bound n < n/3 + max (2*budget n) ((n/3)/(n/3).minFac)
  small : RemainingUpper fun n => n.Coprime 6 ∧ SmallComparison n
  away : RemainingUpper fun n => n.Coprime 6 ∧ ¬SmallComparison n ∧ ¬7 ∣ n
  seven : RemainingUpper fun n => n.Coprime 6 ∧ ¬SmallComparison n ∧ 7 ∣ n

theorem maximum_of_inputs (h : UpperInputs) (n : ℕ) [NeZero n] :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by
  refine ⟨attain n,?_⟩
  rintro k ⟨A,hs,hf,rfl⟩
  by_cases sp : n = 1 ∨ n.Prime ∨ 2 ∣ n ∨ (3 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 1) ∨
      (∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k)
  · exact special_upper sp hs hf
  obtain ⟨hn,hp,h2,h3,hpow⟩ := show n ≠ 1 ∧ ¬ n.Prime ∧ ¬ 2 ∣ n ∧
      ¬(3 ∣ n ∧ (other n).card ≤ 1) ∧ ¬(∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k) by
    unfold other
    simp only [not_or] at sp
    exact sp
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  have hn' : 1 < n := by have := NeZero.pos n; omega
  by_cases hd : 3 ∣ n
  · rcases le_or_gt (n/3 + max (2*budget n) ((n/3)/(n/3).minFac)) (bound n) with hle|hlt
    · exact (third_bound hd hs hf).trans hle
    have hno : 1 < (other n).card := lt_of_not_ge (fun h => h3 ⟨hd,h⟩)
    exact h.thirds n ⟨hd,hno,hlt⟩ ho hn' hp hpow A hs hf (.inl hd)
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr hd).symm⟩
  by_cases hsum : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  · have use_case {P : ℕ → Prop} (hu : RemainingUpper P) (hh : P n) :=
      hu n hh ho hn' hp hpow A hs hf (.inr hsum)
    by_cases hsm : SmallComparison n
    · exact use_case h.small ⟨hc,hsm⟩
    by_cases h7 : 7 ∣ n
    · exact use_case h.seven ⟨hc,hsm,h7⟩
    exact use_case h.away ⟨hc,hsm,h7⟩
  · push Not at hsum
    exact ordinary_upper hc hsum

/-- Free-set stability restricted to a family of orders. -/
def StableOn (P : ℕ → Prop) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
    ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → P n → ∀ A : Finset (ZMod n),
      Symmetric A → Free A → (bound n : ℝ) ≤ A.card + δ * n → Close A ε K

structure StabilityInputs : Prop where
  small : StableOn SmallComparison
  away : StableOn fun n => ¬SmallComparison n ∧ ¬7 ∣ n
  seven : StableOn fun n => ¬SmallComparison n ∧ 7 ∣ n

private lemma stable_split {P Q : ℕ → Prop} (h : StableOn P) (g : StableOn Q) :
    StableOn fun n => P n ∨ Q n := by
  intro ε he K
  obtain ⟨a,ha,N,hN⟩ := h ε he K
  obtain ⟨b,hb,M,hM⟩ := g ε he K
  refine ⟨min a b,lt_min ha hb,max N M,?_⟩
  intro n inst hn hc hp A hs hf hd
  rcases hp with hp|hp
  · apply hN n (by omega) hc hp A hs hf
    exact hd.trans (by gcongr; exact min_le_left ..)
  · apply hM n (by omega) hc hp A hs hf
    exact hd.trans (by gcongr; exact min_le_right ..)

theorem stability_of_inputs (h : StabilityInputs) : Stability true := by
  apply sparse_of_free
  intro ε he K
  obtain ⟨δ,hδ,N,hN⟩ := stable_split h.small (stable_split h.away h.seven) ε he K
  refine ⟨δ,hδ,N,?_⟩
  intro n inst hn hc A hs hf hd
  exact hN n hn hc (by tauto) A hs (by simpa using hf) hd

/-- In the open upper rows, the only degrees needed are multiples of nine
without five, three times a prime, primes, and orders prime to six with
no comparison prime. The lower bound is open in every family. -/
structure CoverInputs : Prop where
  upper : ∀ᶠ n : ℕ in atTop, Odd n → ¬Constructed n → gamma n ≤ coverSize n
  lower : PrimitiveTypes → Stability true →
    ∀ᶠ n : ℕ in atTop, Odd n → coverSize n ≤ gamma n

theorem formula_of_inputs (h : CoverInputs) (hs : StabilityInputs) (hp : PrimitiveTypes) :
    ∀ᶠ n : ℕ in atTop, Odd n → gamma n = coverSize n := by
  filter_upwards [h.upper,h.lower hp (stability_of_inputs hs),eventually_gt_atTop 3]
    with n hu hl hn ho
  refine le_antisymm ?_ (hl ho)
  by_cases hc : Constructed n
  · exact constructed_upper hn ho hc
  exact hu ho hc

end CoprimeOdd
