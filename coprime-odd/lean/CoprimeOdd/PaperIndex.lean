module

public import CoprimeOdd.Maximum
public import CoprimeOdd.Stability
public import CoprimeOdd.Liminf
public import CoprimeOdd.Types
public import CoprimeOdd.ThreeCells
public import CoprimeOdd.CoverTable
public import CoprimeOdd.FiveStability
public import CoprimeOdd.WaveCases

/-!
# Symmetric coprime-sum-free sets. Second wave

The registered statements are in Solution. The structures below specify
the remaining proofs and have no supplied inhabitants.

* A. `attain` combines the two-prime examples and the four classes at
  nine (`multiples_lower`) with the pulled-back middle third
  (`ordinary_lower`). `ordinary_third_upper` uses `Kneser.kneser`.
  `special_upper` combines `prime_upper`, `even_upper`, `third_bound` and
  `prime_power_bound`. The even proof uses `small_intersection` in place
  of the stronger matching theorem. The proof for multiples of three
  uses `difference_overlap` and `difference_size`. The two-test and
  pair counts give `thirds_cases_upper`. The heaviest-row argument and
  the separate five-seven case give `comparison_cases_upper`.
* B. `uniformRemoval` is the finite graph theorem for positive
  representatives, `removal` restores the cyclic convention, and
  `sparse_on` transfers free-set stability to sparse sets.
  `five_rigidity` supplies stability in the family `ThinFive`.
* D. `block_partition` and `imprimitive_three` give the imprimitive
  restrictions used in the paper. `PrimitiveTypes` is the separate
  literature input. `constructed_upper` uses `upper_two_primes` and
  `cover_ordinary`. `cover_table` adds the remaining four constructions
  using `nine_upper`, `prime_cover_upper`, `type_three_upper`,
  `three_prime_upper` and `alt_blocks`. `upper_liminf` has no hypothesis about classification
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
  thirds : RemainingUpper fun n => 3 ∣ n ∧ ¬ThirdsCases n ∧
    bound n < n/3 + max (2*budget n) ((n/3)/(n/3).minFac)
  small : RemainingUpper fun n => n.Coprime 6 ∧ ¬ComparisonCases n ∧ SmallComparison n
  away : RemainingUpper fun n => n.Coprime 6 ∧ ¬ComparisonCases n ∧ ¬SmallComparison n ∧ ¬7 ∣ n
  seven : RemainingUpper fun n => n.Coprime 6 ∧ ¬ComparisonCases n ∧ ¬SmallComparison n ∧ 7 ∣ n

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
    by_cases hno : ThirdsCases n
    · exact thirds_cases_upper hd hno hs hf
    exact h.thirds n ⟨hd,hno,hlt⟩ ho hn' hp hpow A hs hf (.inl hd)
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr hd).symm⟩
  by_cases hcomp : ComparisonCases n
  · exact comparison_cases_upper hc hcomp hs hf
  by_cases hsum : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  · have use_case {P : ℕ → Prop} (hu : RemainingUpper P) (hh : P n) :=
      hu n hh ho hn' hp hpow A hs hf (.inr hsum)
    by_cases hsm : SmallComparison n
    · exact use_case h.small ⟨hc,hcomp,hsm⟩
    by_cases h7 : 7 ∣ n
    · exact use_case h.seven ⟨hc,hcomp,hsm,h7⟩
    exact use_case h.away ⟨hc,hcomp,hsm,h7⟩
  · push Not at hsum
    exact ordinary_upper hc hsum

structure StabilityInputs : Prop where
  small : StableOn fun n => SmallComparison n ∧ ¬ThinFive n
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
  obtain ⟨δ,hδ,N,hN⟩ :=
    stable_split thin_five_stable (stable_split h.small (stable_split h.away h.seven)) ε he K
  refine ⟨δ,hδ,N,?_⟩
  intro n inst hn hc A hs hf hd
  exact hN n hn hc (by tauto) A hs (by simpa using hf) hd

/-- Only the lower bound remains. It needs counting for omitted sizes
and the local exclusions, in addition to the two indicated inputs. -/
structure CoverInputs : Prop where
  lower : PrimitiveTypes → Stability true →
    ∀ᶠ n : ℕ in atTop, Odd n → coverSize n ≤ gamma n

theorem formula_of_inputs (h : CoverInputs) (hs : StabilityInputs) (hp : PrimitiveTypes) :
    ∀ᶠ n : ℕ in atTop, Odd n → gamma n = coverSize n := by
  filter_upwards [h.lower hp (stability_of_inputs hs),eventually_ge_atTop 5] with n hl hn ho
  exact le_antisymm (cover_table hn ho) (hl ho)

end CoprimeOdd
