module

public import CoprimeOdd.Maximum
public import CoprimeOdd.Stability
public import CoprimeOdd.Liminf
public import CoprimeOdd.Types
public import CoprimeOdd.ThreeCells
public import CoprimeOdd.CoverTable
public import CoprimeOdd.FiveStability
public import CoprimeOdd.WaveCases
public import CoprimeOdd.TwoTests
public import CoprimeOdd.ThirdsCombined
public import CoprimeOdd.WaveSmallTail

/-!
# Symmetric coprime-sum-free sets. Third wave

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
  `thirds_all_four_upper` uses the exact double-hit count and restores
  occupied labels at indices three and five. `two_block_upper` applies
  to two primes covering all triples, using `mixed_budget` and `good_row`
  when neither prime is two modulo three. `comparison_cut` uses a
  minimal family of tests and two separate reciprocal budgets.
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

/-- Further sufficient conditions at multiples of three. -/
def ThirdsExtra (n : ℕ) [NeZero n] : Prop :=
  #(n.primeFactors.erase 3) ≤ 4 ∨
  (15 ∣ n ∧ 100 * #(ThirdsSplit.doubleHits n) ≤ 8*n ∧ 5 * budget n ≤ 3*(n/3)) ∨
  n/3 + #(ThirdsSplit.doubleHits n) +
    (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac) ≤ bound n ∨
  (9 ∣ n ∧ n/3 + 3 * ThirdsSplit.pairBudget n + max (n/15) (budget n / 3) ≤ bound n)

theorem thirds_extra_upper {n : ℕ} [NeZero n] (hd : 3 ∣ n) (he : ThirdsExtra n)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : #A ≤ bound n := by
  rcases he with h|⟨h₅,hb,hc⟩|h|⟨h₉,h⟩
  · exact thirds_all_four_upper hd h hs hf
  · exact fifteen_budget_upper h₅ hb hc hs hf
  · exact thirds_distinct_upper hd h hs hf
  · exact thirds_nine_upper h₉ h hs hf

def ComparisonExtra (n : ℕ) : Prop :=
  ∃ l ∈ secondPrimes n,
    (l+3) * (∑ q ∈ n.primeFactors.erase l, n/q) ≤ n ∨ SplitComparison n l

/-- The remaining competitors at orders prime to six need at least
three primes to account for all their ordinary triples. -/
def RemainingUpper (P : ℕ → Prop) : Prop :=
  ∀ (n : ℕ) [NeZero n], n.Coprime 6 → P n → 2 < #n.primeFactors →
    ¬ComparisonCases n → ¬ComparisonExtra n →
    ∀ A : Finset (ZMod n), Symmetric A → Free A →
      (∃ x ∈ A, ∃ y ∈ A, x+y ∈ A) →
      (∃ z ∈ A, ∃ p ∈ n.primeFactors, ∃ q ∈ n.primeFactors,
        p ∣ z.val ∧ q ∣ z.val ∧ p ≠ q) →
      (∀ p ∈ n.primeFactors, ∀ q ∈ n.primeFactors, p ≠ q → ¬TwoBlocks A p q) →
      A.card ≤ bound n

structure UpperInputs : Prop where
  thirds : ∀ (n : ℕ) [NeZero n], Odd n → 3 ∣ n → ¬ThirdsCases n → ¬ThirdsExtra n →
    bound n < n/3 + max (2*budget n) ((n/3)/(n/3).minFac) →
    ∀ A : Finset (ZMod n), Symmetric A → Free A → A.card ≤ bound n
  small : RemainingUpper SmallComparison
  away : RemainingUpper fun n => ¬SmallComparison n ∧ ¬7 ∣ n
  seven : RemainingUpper fun n => ¬SmallComparison n ∧ 7 ∣ n

theorem maximum_of_inputs (h : UpperInputs) (n : ℕ) [NeZero n] :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by
  refine ⟨attain n,?_⟩
  rintro k ⟨A,hs,hf,rfl⟩
  by_cases h2 : 2 ∣ n
  · exact even_upper h2 hf
  rcases le_or_gt #n.primeFactors 2 with hcard|hcard
  · exact two_prime_upper hcard hs hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  by_cases hd : 3 ∣ n
  · rcases le_or_gt (n/3 + max (2*budget n) ((n/3)/(n/3).minFac)) (bound n) with hle|hlt
    · exact (third_bound hd hs hf).trans hle
    by_cases hno : ThirdsCases n
    · exact thirds_cases_upper hd hno hs hf
    by_cases hex : ThirdsExtra n
    · exact thirds_extra_upper hd hex hs hf
    exact h.thirds n ho hd hno hex hlt A hs hf
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr hd).symm⟩
  by_cases hcomp : ComparisonCases n
  · exact comparison_cases_upper hc hcomp hs hf
  by_cases he : ComparisonExtra n
  · obtain ⟨l,hl,hcut⟩ := he
    exact comparison_cut hc hl hcut hf
  by_cases hsum : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  swap
  · push Not at hsum
    exact ordinary_upper hc hsum
  by_cases hthin : ∀ z ∈ A, ∀ p ∈ n.primeFactors, ∀ q ∈ n.primeFactors,
      p ∣ z.val → q ∣ z.val → p = q
  · exact thin_support_upper hc hf hthin
  push Not at hthin
  by_cases ht : ∃ p ∈ n.primeFactors, ∃ q ∈ n.primeFactors, p ≠ q ∧ TwoBlocks A p q
  · obtain ⟨p,hp,q,hq,hne,hb⟩ := ht
    exact two_block_upper hc hp hq hne hs hf hb
  have use_case {P : ℕ → Prop} (hu : RemainingUpper P) (hh : P n) :=
    hu n hc hh hcard hcomp he A hs hf hsum hthin
      (fun p hp q hq hn hb => ht ⟨p,hp,q,hq,hn,hb⟩)
  by_cases hsm : SmallComparison n
  · exact use_case h.small hsm
  by_cases h7 : 7 ∣ n
  · exact use_case h.seven ⟨hsm,h7⟩
  exact use_case h.away ⟨hsm,h7⟩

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
