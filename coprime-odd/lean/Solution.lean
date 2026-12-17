module

public import CoprimeOdd

open Filter Equiv Finset

@[expose] public section

namespace CoprimeOdd

theorem coprime_sum_free_lower (n : ℕ) [NeZero n] :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = bound n := by
  exact attain n

theorem coprime_sum_free_max_special (n : ℕ) [NeZero n]
    (hn : n = 1 ∨ n.Prime ∨ 2 ∣ n ∨ (3 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 1) ∨
      (∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k)) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = k}
      (bound n) := by
  refine ⟨attain n, ?_⟩
  rintro k ⟨A,hs,hf,rfl⟩
  exact special_upper hn hs hf

theorem ordinary_sum_free_max (n : ℕ) [NeZero n] (hn : n.Coprime 6) :
    IsGreatest {k : ℕ | ∃ A : Finset (ZMod n), Symmetric A ∧
      (∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) ∧ A.card = k} (bound n) := by
  refine ⟨ordinary_lower hn, ?_⟩
  rintro k ⟨A,_,hf,rfl⟩
  exact ordinary_upper hn hf

theorem symmetric_removal (ε : ℝ) (he : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ, ∀ (n : ℕ) [NeZero n], N ≤ n →
      ∀ A : Finset (ZMod n), Symmetric A → ((triples A).card : ℝ) < δ * n^2 →
        ∃ B ⊆ A, Symmetric B ∧ Free B ∧ ((A \ B).card : ℝ) ≤ ε * n := by
  exact removal ε he

theorem stability_of_free (h : Stability false) : Stability true := by
  exact sparse_of_free h

theorem imprimitive_partition {n : ℕ} {σ : Perm (Fin n)} {H : Subgroup (Perm (Fin n))}
    (htrans : MulAction.IsPretransitive H (Fin n))
    (himp : ¬ MulAction.IsPreprimitive H (Fin n)) (hmem : σ ∈ H) :
    ∃ b : ℕ, 1 < b ∧ b < n ∧ b ∣ n ∧ ∃ D : Multiset (Multiset ℕ),
      D.join = σ.partition.parts ∧ ∀ s ∈ D, Imprimitive.Cell b s := by
  exact block_partition htrans himp hmem

theorem imprimitive_three_parts {n x y z : ℕ} {σ : Perm (Fin n)}
    {H : Subgroup (Perm (Fin n))} (htrans : MulAction.IsPretransitive H (Fin n))
    (himp : ¬ MulAction.IsPreprimitive H (Fin n)) (hmem : σ ∈ H)
    (ht : σ.partition.parts = {x,y,z}) (hc : Nat.Coprime (Nat.gcd x y) n) :
    Grouped n σ.partition.parts := by
  exact imprimitive_three htrans himp hmem ht hc

theorem transitive_three_parts (classification : PrimitiveTypes)
    {n x y z : ℕ} (hn : 36 < n) {σ : Perm (Fin n)} {H : Subgroup (Perm (Fin n))}
    (htrans : MulAction.IsPretransitive H (Fin n)) (hproper : ¬ alternatingGroup (Fin n) ≤ H)
    (hmem : σ ∈ H) (ht : σ.partition.parts = {x,y,z}) (hc : Nat.Coprime (x.gcd y) n) :
    Grouped n σ.partition.parts ∨ PrimitiveThree n σ.partition.parts := by
  by_cases hp : MulAction.IsPreprimitive H (Fin n)
  · exact Or.inr ((classification n hn H hp hproper σ hmem).2 x y z ht hc)
  · exact Or.inl (imprimitive_three_parts htrans hp hmem ht hc)

theorem odd_alternating_upper (n p q : ℕ) (hn : Odd n) (hp : p.Prime) (hq : q.Prime)
    (hne : p ≠ q) (hd : p ∣ n) (he : q ∣ n) :
    2 * gamma n + n / p + n / q ≤ n + n / (p*q) + 4 := by
  exact upper_two_primes n p q hn hp hq hne hd he

theorem odd_alternating_ordinary_upper (n : ℕ) [NeZero n] (ho : Odd n)
    (hn : 1 < n) (hc : ¬ n.Prime) (A : Finset (ZMod n)) (hs : Symmetric A)
    (hf : ∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) : 2 * gamma n + A.card ≤ n + 1 := by
  exact cover_ordinary ho hn hc hs hf

theorem odd_alternating_liminf_upper (ε : ℝ) (hε : 0 < ε) :
    ∃ᶠ n : ℕ in atTop, Odd n ∧ (gamma n : ℝ) ≤ (4 / 15 + ε) * n := by
  exact upper_liminf ε hε

theorem odd_alternating_liminf_of_formula
    (formula : ∀ᶠ n : ℕ in atTop, Odd n → gamma n = coverSize n) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Odd n →
      (4 / 15 - ε) * (n : ℝ) ≤ gamma n) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Odd n ∧
      (gamma n : ℝ) ≤ (4 / 15 + ε) * n) := by
  exact liminf_from_formula formula

end CoprimeOdd
