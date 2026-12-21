module

public import Mathlib

open Filter Equiv Finset

@[expose] public section

namespace CoprimeOdd

def Symmetric {n : ℕ} (A : Finset (ZMod n)) : Prop := ∀ x ∈ A, -x ∈ A

def triples {n : ℕ} (A : Finset (ZMod n)) : Finset (ZMod n × ZMod n) :=
  (A ×ˢ A).filter fun (x,y) => x+y ∈ A ∧ Nat.Coprime (x.val.gcd y.val) n

def Free {n : ℕ} (A : Finset (ZMod n)) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → ¬ Nat.Coprime (x.val.gcd y.val) n

def oddPrimes (n : ℕ) := n.primeFactors.erase 2

def secondPrimes (n : ℕ) := n.primeFactors.filter (fun p => p % 3 = 2)

/-- For orders coprime to six, the size of a pulled-back open middle third. -/
def thirdSize (n : ℕ) : ℕ :=
  if h : (secondPrimes n).Nonempty then
    let p := (secondPrimes n).min' h
    n / p * (p / 3 + 1)
  else n / 3

def bound (n : ℕ) : ℕ :=
  if 2 ∣ n then
    if h : (oddPrimes n).Nonempty then n / 2 + n / (2 * (oddPrimes n).min' h)
    else n / 2
  else if 15 ∣ n then n / 3 + 2 * (n / 15)
  else if 9 ∣ n then 4 * (n / 9)
  else if n = 3 then 1
  else if 3 ∣ n then n / 3 + 2 * (n / (3 * (n / 3).minFac))
  else thirdSize n

theorem coprime_sum_free_lower (n : ℕ) [NeZero n] :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = bound n := by sorry

theorem coprime_sum_free_max_special (n : ℕ) [NeZero n]
    (hn : n = 1 ∨ n.Prime ∨ 2 ∣ n ∨ (3 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 1) ∨
      (∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k)) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem ordinary_sum_free_max (n : ℕ) [NeZero n] (hn : n.Coprime 6) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧
      (∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) ∧ A.card = k} (bound n) := by sorry

theorem symmetric_removal (ε : ℝ) (he : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ, ∀ (n : ℕ) [NeZero n], N ≤ n →
      ∀ A : Finset (ZMod n), Symmetric A → ((triples A).card : ℝ) < δ * n^2 →
        ∃ B ⊆ A, Symmetric B ∧ Free B ∧ ((A \ B).card : ℝ) ≤ ε * n := by sorry

def Close {n : ℕ} [NeZero n] (A : Finset (ZMod n)) (ε : ℝ) (K : ℕ) : Prop :=
  ∃ (m : ℕ) (_ : 1 < m) (ψ : ZMod n →+ ZMod m), Function.Surjective ψ ∧
    (∀ h : (secondPrimes n).Nonempty, (secondPrimes n).min' h ≤ K →
      m = (secondPrimes n).min' h) ∧
    (m > K ∨ ∃ h : (secondPrimes n).Nonempty, m = (secondPrimes n).min' h) ∧
    let S := univ.filter (fun x => m < 3 * (ψ x).val ∧ 3 * (ψ x).val < 2 * m)
    (((A \ S).card : ℝ) + (S \ A).card ≤ ε * n) ∧
      |(A.card : ℝ) - bound n| ≤ ε * n

def Stability (sparse : Bool) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
    ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → ∀ A : Finset (ZMod n), Symmetric A →
      (if sparse then ((triples A).card : ℝ) < δ * n^2 else Free A) →
      (bound n : ℝ) ≤ A.card + δ * n → Close A ε K

theorem stability_of_free (h : Stability false) : Stability true := by sorry

def Imprimitive.Cell (b : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ u : ℕ, 0 < u ∧ s.sum = u * b ∧ ∀ a ∈ s, 0 < a ∧ u ∣ a

theorem imprimitive_partition {n : ℕ} {σ : Perm (Fin n)} {H : Subgroup (Perm (Fin n))}
    (htrans : MulAction.IsPretransitive H (Fin n))
    (himp : ¬ MulAction.IsPreprimitive H (Fin n)) (hmem : σ ∈ H) :
    ∃ b : ℕ, 1 < b ∧ b < n ∧ b ∣ n ∧ ∃ D : Multiset (Multiset ℕ),
      D.join = σ.partition.parts ∧ ∀ s ∈ D, Imprimitive.Cell b s := by sorry

def Grouped (n : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ c u v b : ℕ, s = {c,u,v} ∧ 1 < b ∧ b < n ∧ b ∣ n ∧ b ∣ c ∧
    (n-c)/b ∣ u ∧ (n-c)/b ∣ v

theorem imprimitive_three_parts {n x y z : ℕ} {σ : Perm (Fin n)}
    {H : Subgroup (Perm (Fin n))} (htrans : MulAction.IsPretransitive H (Fin n))
    (himp : ¬ MulAction.IsPreprimitive H (Fin n)) (hmem : σ ∈ H)
    (ht : σ.partition.parts = {x,y,z}) (hc : Nat.Coprime (Nat.gcd x y) n) :
    Grouped n σ.partition.parts := by sorry

def PrimitiveThree (n : ℕ) (s : Multiset ℕ) : Prop :=
  (IsPrimePow n ∧ Odd n ∧ s = {1,(n-1)/2,(n-1)/2}) ∨
  (∃ p : ℕ, p.Prime ∧ Odd p ∧ n = p^2 ∧ s = {1,p-1,p*(p-1)}) ∨
  (∃ q a b : ℕ, IsPrimePow q ∧ 0 < a ∧ 0 < b ∧ Nat.Coprime a b ∧
    n = (q^(a+b)-1)/(q-1) ∧
    s = {(q^a-1)/(q-1),(q^b-1)/(q-1),(q^a-1)*(q^b-1)/(q-1)})

/-- Eberhard–Mellon Lemma 3.2, cases 1–5. Parts include fixed points. -/
def PrimitiveTypes : Prop :=
  ∀ n : ℕ, 36 < n → ∀ H : Subgroup (Perm (Fin n)),
    MulAction.IsPreprimitive H (Fin n) → ¬ alternatingGroup (Fin n) ≤ H →
    ∀ σ ∈ H,
      (∀ x y : ℕ, σ.partition.parts = {x,y} → x.Coprime y →
        (IsPrimePow n ∨ IsPrimePow (n-1)) ∧ σ.partition.parts = {1,n-1}) ∧
      (∀ x y z : ℕ, σ.partition.parts = {x,y,z} → Nat.Coprime (x.gcd y) n →
        PrimitiveThree n σ.partition.parts)

theorem transitive_three_parts (classification : PrimitiveTypes)
    {n x y z : ℕ} (hn : 36 < n) {σ : Perm (Fin n)} {H : Subgroup (Perm (Fin n))}
    (htrans : MulAction.IsPretransitive H (Fin n)) (hproper : ¬ alternatingGroup (Fin n) ≤ H)
    (hmem : σ ∈ H) (ht : σ.partition.parts = {x,y,z}) (hc : Nat.Coprime (x.gcd y) n) :
    Grouped n σ.partition.parts ∨ PrimitiveThree n σ.partition.parts := by sorry

def NormalCover {G : Type*} [Group G] (C : Finset (Subgroup G)) : Prop :=
  (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : G, ∃ H ∈ C, ∃ g : G, g * x * g⁻¹ ∈ H

noncomputable def gamma (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ C : Finset (Subgroup (alternatingGroup (Fin n))), NormalCover C ∧ C.card = k}

def coverSize (n : ℕ) : ℕ :=
  if 15 ∣ n then 4 * (n / 15) + 2
  else if 9 ∣ n then (5 * n + 9) / 18
  else if 3 ∣ n then
    let m := n / 3
    if m.Prime then m - 1 else m - m / m.minFac + 2
  else if (secondPrimes n).Nonempty then (n + 1 - thirdSize n) / 2
  else (n - 1) / 3

theorem odd_alternating_upper (n p q : ℕ) (hn : Odd n) (hp : p.Prime) (hq : q.Prime)
    (hne : p ≠ q) (hd : p ∣ n) (he : q ∣ n) :
    2 * gamma n + n / p + n / q ≤ n + n / (p*q) + 4 := by sorry

theorem odd_alternating_ordinary_upper (n : ℕ) [NeZero n] (ho : Odd n)
    (hn : 1 < n) (hc : ¬ n.Prime) (A : Finset (ZMod n)) (hs : Symmetric A)
    (hf : ∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) : 2 * gamma n + A.card ≤ n + 1 := by sorry

theorem odd_alternating_liminf_upper (ε : ℝ) (hε : 0 < ε) :
    ∃ᶠ n : ℕ in atTop, Odd n ∧ (gamma n : ℝ) ≤ (4 / 15 + ε) * n := by sorry

theorem odd_alternating_liminf_of_formula
    (formula : ∀ᶠ n : ℕ in atTop, Odd n → gamma n = coverSize n) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Odd n →
      (4 / 15 - ε) * (n : ℝ) ≤ gamma n) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Odd n ∧
      (gamma n : ℝ) ≤ (4 / 15 + ε) * n) := by sorry

def ThirdsCases (n : ℕ) : Prop :=
  (n.primeFactors.erase 3).card ≤ 2 ∨
  (¬9 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 3) ∨
  (∃ p ∈ n.primeFactors.erase 3,
    (p+2) * (∑ r ∈ (n.primeFactors.erase 3).erase p, n / (3*r)) ≤ p * (n / (3*p))) ∨
  n / 3 + (n / 3) / (n / 3).minFac + 3 *
    (∑ p ∈ n.primeFactors.erase 3, ∑ r ∈ (n.primeFactors.erase 3).filter (p < ·),
      n / (3 * (p*r))) ≤ bound n

def ComparisonCases (n : ℕ) : Prop :=
  (5 ∣ n ∧ n.primeFactors.erase 5 = {7}) ∨
    ∃ p ∈ secondPrimes n, 2 * (∑ q ∈ n.primeFactors.erase p, n/q) ≤ n/p

def ThinFive (n : ℕ) : Prop :=
  5 ∣ n ∧ 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n

theorem coprime_sum_free_max_thirds (n : ℕ) [NeZero n] (hd : 3 ∣ n) (hc : ThirdsCases n) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem coprime_sum_free_max_comparison (n : ℕ) [NeZero n] (hn : n.Coprime 6)
    (hc : ComparisonCases n) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem coprime_sum_free_triangle {n p : ℕ} [NeZero n] {A : Finset (ZMod n)}
    (hf : Free A) {x y : ZMod n} (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hpx : ¬p ∣ x.val) (hpy : ¬p ∣ y.val) (hpz : ¬p ∣ (x+y).val) :
    3 * #A ≤ n + 2 * ∑ q ∈ n.primeFactors.erase p, n / q := by sorry

theorem coprime_sum_free_five_rigidity (n : ℕ) [NeZero n] (hp : ThinFive n)
    (A : Finset (ZMod n)) (hs : Symmetric A) (hf : Free A) (ha : 3999*n ≤ 10000*#A) :
    ∃ ψ : ZMod n →+ ZMod 5, Function.Surjective ψ ∧
      ∀ x ∈ A, 5 < 3 * (ψ x).val ∧ 3 * (ψ x).val < 10 := by sorry

theorem coprime_sum_free_five_stability :
    ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
      ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → ThinFive n → ∀ A : Finset (ZMod n),
        Symmetric A → ((triples A).card : ℝ) < δ * n^2 →
        (bound n : ℝ) ≤ A.card + δ * n → Close A ε K := by sorry

theorem odd_alternating_blocks {n p : ℕ} (hp : 2 ≤ p) (hd : p ∣ n) (hlt : p < n) :
    ∃ P : Subgroup (alternatingGroup (Fin n)), P ≠ ⊤ ∧
      ∀ σ : alternatingGroup (Fin n),
        (let s := (σ : Perm (Fin n)).partition.parts
         (∀ i ∈ s, p ∣ i) ∨ (∀ i ∈ s, n / p ∣ i) ∨ n-p ∈ s) →
        ∃ g : alternatingGroup (Fin n), g * σ * g⁻¹ ∈ P := by sorry

theorem odd_alternating_table_upper (n : ℕ) (hn : 5 ≤ n) (ho : Odd n) :
    gamma n ≤ coverSize n := by sorry

def other (n : ℕ) := n.primeFactors.erase 3

def budget (n : ℕ) := ∑ p ∈ other n, n / (3*p)

def hits (n : ℕ) [NeZero n] (p : ℕ) := univ.filter fun x : ZMod n => p ∣ x.val

namespace ThirdsSplit

def pairBudget (n : ℕ) :=
  ∑ p ∈ other n, ∑ r ∈ (other n).filter (p < ·), n / (3 * (p*r))

def doubleHits (n : ℕ) [NeZero n] :=
  (other n).biUnion fun p => ((other n).filter (p < ·)).biUnion fun q =>
    hits n p ∩ hits n q

end ThirdsSplit

def ThirdsExtra (n : ℕ) [NeZero n] : Prop :=
  #(n.primeFactors.erase 3) ≤ 4 ∨
  (15 ∣ n ∧ 100 * #(ThirdsSplit.doubleHits n) ≤ 8*n ∧ 5 * budget n ≤ 3*(n/3)) ∨
  n/3 + #(ThirdsSplit.doubleHits n) +
    (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac) ≤ bound n ∨
  (9 ∣ n ∧ n/3 + 3 * ThirdsSplit.pairBudget n + max (n/15) (budget n / 3) ≤ bound n)

def SplitComparison (n l : ℕ) : Prop :=
  ∃ U ⊆ n.primeFactors.erase l,
    (2*l+1) * (∑ q ∈ U, n/q) ≤ n ∧
    (2*l+1) * (∑ q ∈ n.primeFactors.erase l \ U, n/q) ≤ n

def ComparisonExtra (n : ℕ) : Prop :=
  ∃ l ∈ secondPrimes n,
    (l+3) * (∑ q ∈ n.primeFactors.erase l, n/q) ≤ n ∨ SplitComparison n l

def TwoBlocks {n : ℕ} (A : Finset (ZMod n)) (p q : ℕ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → (p ∣ x.val ∧ p ∣ y.val) ∨ (q ∣ x.val ∧ q ∣ y.val)

theorem coprime_sum_free_max_two_primes (n : ℕ) [NeZero n] (h : #n.primeFactors ≤ 2) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem coprime_sum_free_max_thirds_extra (n : ℕ) [NeZero n] (hd : 3 ∣ n) (h : ThirdsExtra n) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem coprime_sum_free_max_comparison_extra (n : ℕ) [NeZero n] (hc : n.Coprime 6)
    (h : ComparisonExtra n) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by sorry

theorem coprime_sum_free_two_tests {n p q : ℕ} [NeZero n] (hc : n.Coprime 6)
    (hp : p ∈ n.primeFactors) (hq : q ∈ n.primeFactors) (hne : p ≠ q)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) (h : TwoBlocks A p q) :
    #A ≤ bound n := by sorry

theorem coprime_sum_free_thin_support {n : ℕ} [NeZero n] (hc : n.Coprime 6)
    {A : Finset (ZMod n)} (hf : Free A)
    (ht : ∀ z ∈ A, ∀ p ∈ n.primeFactors, ∀ q ∈ n.primeFactors,
      p ∣ z.val → q ∣ z.val → p = q) :
    #A ≤ bound n := by sorry

end CoprimeOdd
