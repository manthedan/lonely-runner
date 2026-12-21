module

public import GroupCubes.Differences

/-! Small quotient alternatives for large sum-free sets. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical

variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G}

lemma SF.index_cases (h : SF A) (hd : 368/1000 ≤ dens A) (ht : ¬ 3 ∣ Nat.card G) :
    (stab A).index = 2 ∨ (stab A).index = 4 ∨ (stab A).index = 5 ∨ (stab A).index = 8 := by
  have ha := dense_has (show 0 < dens A by linarith)
  have hb := h.index_bound ha
  have hi : (stab A).index ≤ 9 := by
    by_contra! hf
    have : (10:ℚ) ≤ (stab A).index := by exact_mod_cast hf
    nlinarith
  let := Fintype.ofFinite (G ⧸ stab A)
  let φ := QuotientAddGroup.mk' (stab A)
  have hf : Surjective φ := QuotientAddGroup.mk'_surjective _
  have he : φ.ker = stab A := by ext x; exact QuotientAddGroup.eq_zero_iff _
  obtain ⟨_, hl, hu⟩ := h.support ha hf he
  have eq : Fintype.card (G ⧸ stab A) = (stab A).index := by
    rw [AddSubgroup.index_eq_card, Nat.card_eq_fintype_card]
  rw [eq] at hu
  rw [dens_eq (A.image φ), eq, le_div_iff₀ (by exact_mod_cast (stab A).index_pos)] at hl
  have hl' : 368 * (stab A).index ≤ 1000 * #(A.image φ) := by
    have hp := mul_le_mul_of_nonneg_right hd (Nat.cast_nonneg (α := ℚ) (stab A).index)
    exact_mod_cast (show (368:ℚ) * (stab A).index ≤ 1000 * #(A.image φ) by linarith)
  have h3 : ¬ 3 ∣ (stab A).index := fun e => ht (e.trans (stab A).index_dvd_card)
  have := (stab A).index_pos
  omega

omit [Fintype G] in
lemma SF.no_zero (h : SF A) : 0 ∉ A := fun ha => h 0 ha 0 ha (by simpa)

lemma SF.near_half (h : SF A) (hd : 49/100 ≤ dens A) (s : Small G) :
    (multiples G 2).index = 2 ∧ ∀ x ∈ A, x ∉ multiples G 2 := by
  have ha := dense_has (show 0 < dens A by linarith)
  have hb := h.index_bound ha
  have hi : (stab A).index ≤ 2 := by
    by_contra! hf
    have : (3:ℚ) ≤ (stab A).index := by exact_mod_cast hf
    nlinarith
  have hz : (stab A).index ≠ 1 := by
    intro he
    obtain ⟨x, hx⟩ := ha
    have hx' : x ∈ stab A := by rw [AddSubgroup.index_eq_one.mp he]; trivial
    exact disjoint_left.mp h.miss (Kneser.extend A (Kneser.zero_period _) hx)
      (stab_subset ⟨x, hx⟩ hx')
  have := (stab A).index_pos
  have e : (stab A).index = 2 := by omega
  rw [s.unique_two e]
  exact ⟨e, fun _ hx hm => disjoint_left.mp h.miss
    (Kneser.extend A (Kneser.zero_period _) hx) (stab_subset ha hm)⟩

lemma SF.size_zmod {n : ℕ} [NeZero n] {φ : G →+ ZMod n} (hf : Surjective φ)
    (he : φ.ker = stab A) (h : SF A) (hd : 368/1000 ≤ dens A) :
    368 * n ≤ 1000 * #(A.image φ) ∧ 3 * #(A.image φ) ≤ n + 1 := by
  obtain ⟨_, hl, hu⟩ := h.support (dense_has (show 0 < dens A by linarith)) hf he
  rw [ZMod.card] at hu
  rw [dens_eq (A.image φ), ZMod.card, le_div_iff₀ (by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n))] at hl
  have hp := mul_le_mul_of_nonneg_right hd (Nat.cast_nonneg (α := ℚ) n)
  exact ⟨by exact_mod_cast (show (368:ℚ) * n ≤ 1000 * #(A.image φ) by linarith), hu⟩

lemma SF.large (h : SF A) (hd : 368/1000 ≤ dens A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (ev : ∃ x ∈ A, x ∈ multiples G 2) :
    (∃ φ : G →+ ZMod 5, Surjective φ ∧ SF (A.image φ) ∧ #(A.image φ) = 2) ∨
    (∃ φ : G →+ ZMod 8, Surjective φ ∧ SF (A.image φ) ∧ #(A.image φ) = 3) := by
  obtain ⟨_, hx, hm⟩ := ev
  obtain ⟨x, rfl⟩ := mem_mul.mp hm
  rcases h.index_cases hd ht with e | e | e | e
  · obtain ⟨φ, _, he⟩ := dyadic_map s (k := 1) rfl _ e
    apply False.elim
    apply (h.image he).no_zero
    have hh := mem_image_of_mem φ hx
    rwa [map_nsmul, show ∀ i : ZMod 2, (2:ℕ) • i = 0 by decide] at hh
  · obtain ⟨φ, hf, he⟩ := dyadic_map s (k := 2) rfl _ e
    have hs := h.image he
    have hl := h.size_zmod hf he hd
    have hx' := mem_image_of_mem φ hx
    rw [map_nsmul] at hx'
    have ht' : ∀ i j : ZMod 4, (2:ℕ) • i ≠ 0 → j ≠ 0 →
        j+j ≠ (2:ℕ) • i → j = (2:ℕ) • i := by decide
    have hc : #(A.image φ) ≤ 1 := by
      apply card_le_one.mpr
      have hh : ∀ j ∈ A.image φ, j = (2:ℕ) • φ x := fun j hj =>
        ht' _ _ (ne_of_mem_of_not_mem hx' hs.no_zero) (ne_of_mem_of_not_mem hj hs.no_zero)
          (fun eq => hs j hj j hj (eq ▸ hx'))
      exact fun i h₁ j h₂ => (hh i h₁).trans (hh j h₂).symm
    omega
  · have : Fact (Nat.Prime 5) := ⟨by decide⟩
    have hc : IsAddCyclic (G ⧸ stab A) :=
      isAddCyclic_of_prime_card ((stab A).index_eq_card.symm.trans e)
    obtain ⟨φ, hf, he⟩ := cyclic_map _ e hc
    have := h.size_zmod hf he hd
    exact Or.inl ⟨φ, hf, h.image he, by omega⟩
  · obtain ⟨φ, hf, he⟩ := dyadic_map s (k := 3) rfl _ e
    have := h.size_zmod hf he hd
    exact Or.inr ⟨φ, hf, h.image he, by omega⟩

end GroupCubes
