module

import Challenge

/-! A separate read-back of the challenge interface. No proof library is imported.
Check the combinatorial interpretation and the quantifiers independently of the
signature comparison. Examples here test statements, not their proofs. -/

open OddNormalCoverings Filter Finset Equiv

section
variable {n : ℕ} (A : Finset (ZMod n))

example (x y : ZMod n) :
    (x,y) ∈ triples A ↔ x ∈ A ∧ y ∈ A ∧ x+y ∈ A ∧ Nat.gcd (Nat.gcd x.val y.val) n = 1 := by
  simp [triples, Nat.Coprime, and_assoc]

example : Free A ↔ triples A = ∅ := by
  simp [Free, triples, Finset.ext_iff]
  grind

example [NeZero n] (ho : Odd n) (hf : Free A) : A.card * 15 ≤ n * 7 := by
  simpa only [mul_comm] using odd_bound n ho A hf

example [NeZero n] (ho : Odd n) :
    Free A ∧ 15 * A.card = 7 * n ↔
      15 ∣ n ∧ ∀ x : ZMod n, x ∈ A ↔ 3 ∣ x.val ∨ 5 ∣ x.val := by
  rw [odd_equality n ho]
  simp [Finset.ext_iff, multiples]

example (ε : ℝ) (hε : ε > 0) :
    ∃ δ : ℝ, δ > 0 ∧ ∀ (m : ℕ) [NeZero m], Odd m → ∀ B : Finset (ZMod m),
      (7/15 + ε) * m < (B.card : ℝ) → δ * m^2 < ((triples B).card : ℝ) := by
  obtain ⟨δ,hδ,h⟩ := odd_sparse ε hε
  exact ⟨δ,hδ,fun m _ ho B hb => lt_of_not_ge fun ht => hb.not_ge (h m ho B ht)⟩

-- The singleton group and the two forms of repetition matter.
example : (0,0) ∈ triples (univ : Finset (ZMod 1)) := by decide
example : (1,1) ∈ triples ({1,2} : Finset (ZMod 5)) := by decide
example : (0,1) ∈ triples ({0,1} : Finset (ZMod 5)) := by decide
example : (3,5) ∈ triples ({3,5,8} : Finset (ZMod 15)) := by decide
example : (3,6) ∉ triples ({3,6,9} : Finset (ZMod 15)) := by decide

example (C : Finset (Subgroup (alternatingGroup (Fin n)))) :
    NormalCover C ↔ (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : alternatingGroup (Fin n),
      ∃ H ∈ C, ∃ g : alternatingGroup (Fin n), g * x * g⁻¹ ∈ H := Iff.rfl

example : gamma n = sInf {k : ℕ | ∃ C : Finset (Subgroup (alternatingGroup (Fin n))),
    NormalCover C ∧ C.card = k} := rfl

example (ho : Odd n) (hd : 15 ∣ n) : (gamma n : ℝ) ≤ (4/15) * n + 2 := by
  have h : 15 * (gamma n : ℝ) ≤ 4 * n + 30 := by exact_mod_cast alternating_upper n ho hd
  linarith

example (ε : ℝ) (hε : 0 < ε) (N : ℕ) :
    ∃ m ≥ N, Odd m ∧ (gamma m : ℝ) / m ≤ 4/15 + ε := by
  obtain ⟨m,hm,ho,hu⟩ := frequently_atTop.mp (alternating_upper_frequently ε hε) N
  exact ⟨m,hm,ho,(div_le_iff₀ (Nat.cast_pos.mpr ho.pos)).mpr hu⟩

example (h : PrimitiveTypes) :
    sSup {a : ℝ | ∀ᶠ m : ℕ in atTop, Odd m → a ≤ (gamma m : ℝ) / m} = 4/15 := by
  simpa only [liminf_eq, eventually_inf_principal, Set.mem_ofPred] using alternating_liminf h

#print OddNormalCoverings.PrimitiveTypes
#print OddNormalCoverings.PrimitiveThree
end
