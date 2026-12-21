module

public import GroupCubes

public section
namespace GroupCubes
open Finset

variable {G : Type*} [groupG : AddCommGroup G] [finiteG : Fintype G]

/-- Rigidity within one thousandth of five eighths. -/
theorem five_eighths_containment (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (A : Finset G) (h : CubeFree A) (hd : 624 * Fintype.card G ≤ 1000 * #A) :
    8 ∣ Fintype.card G ∧ A ⊆ extremal G := by
  have ht : ¬ 3 ∣ Nat.card G := by rwa [Nat.card_eq_fintype_card]
  have he := (density_ge (m := 624) (n := 1000) (by decide)).mpr hd
  norm_num at he
  simpa only [Nat.card_eq_fintype_card] using rigidity h h₂.small ht (by linarith)

/-- Strict gap when the displayed construction is unavailable. -/
theorem density_gap (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : ¬ 8 ∣ Fintype.card G) (A : Finset G) (h : CubeFree A) :
    1000 * #A < 624 * Fintype.card G := by
  exact lt_of_not_ge fun hd => h₈ (five_eighths_containment h₂ h₃ A h hd).1

/-- The construction itself does not need the restriction on three. -/
theorem five_eighths_sharp (h₂ : CyclicSylowTwo G) (h₈ : 8 ∣ Fintype.card G) :
    CubeFree (extremal G) ∧ 8 * #(extremal G) = 5 * Fintype.card G := by
  obtain ⟨hf, he⟩ := construction h₂.small (by rwa [Nat.card_eq_fintype_card])
  exact ⟨hf, (density_eq (by decide : 0 < 8)).mp (by norm_num; exact he)⟩

theorem five_eighths_bound (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (A : Finset G) (h : CubeFree A) : 8 * #A ≤ 5 * Fintype.card G := by
  by_contra! hn
  obtain ⟨he, hs⟩ := five_eighths_containment h₂ h₃ A h (by omega)
  have := (five_eighths_sharp h₂ he).2
  have := card_le_card hs
  omega

/-- The greatest possible cardinality when the order is divisible by eight. -/
theorem five_eighths_maximum (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : 8 ∣ Fintype.card G) :
    IsGreatest {n : ℕ | ∃ A : Finset G, CubeFree A ∧ #A = n} (5 * Fintype.card G / 8) := by
  obtain ⟨hf, he⟩ := five_eighths_sharp h₂ h₈
  refine ⟨⟨extremal G, hf, by omega⟩, ?_⟩
  rintro n ⟨A, h, rfl⟩
  have := five_eighths_bound h₂ h₃ A h
  omega

theorem five_eighths_unique (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : 8 ∣ Fintype.card G) (A : Finset G) :
    (CubeFree A ∧ 8 * #A = 5 * Fintype.card G) ↔ A = extremal G := by
  constructor
  · rintro ⟨h, hd⟩
    have := (five_eighths_sharp h₂ h₈).2
    exact eq_of_subset_of_card_le (five_eighths_containment h₂ h₃ A h (by omega)).2 (by omega)
  · rintro rfl
    exact five_eighths_sharp h₂ h₈

theorem two_thirds_bound (h₂ : CyclicSylowTwo G) (A : Finset G) (h : CubeFree A) :
    3 * #A ≤ 2 * Fintype.card G := by
  apply (density_le (by decide : 0 < 3)).mp
  norm_num
  exact h.thirds h₂.small

theorem two_thirds_sharp (h₃ : 3 ∣ Fintype.card G) :
    ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ CubeFree (nonzero φ) ∧
      3 * #(nonzero φ) = 2 * Fintype.card G := by
  obtain ⟨φ, hf⟩ := prime_map (p := 3) (G := G) (by rwa [Nat.card_eq_fintype_card])
  exact ⟨φ, hf, thirds_card hf⟩

/-- The threshold 1997/3000 equals two thirds minus one thousandth. -/
theorem two_thirds_containment (h₂ : CyclicSylowTwo G) (A : Finset G) (h : CubeFree A)
    (hd : 1997 * Fintype.card G ≤ 3000 * #A) :
    ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ A ⊆ nonzero φ := by
  have he := (density_ge (m := 1997) (n := 3000) (by decide)).mpr hd
  norm_num at he
  exact thirds_stability h₂.small h he

theorem two_thirds_equality (h₂ : CyclicSylowTwo G) (A : Finset G) :
    (CubeFree A ∧ 3 * #A = 2 * Fintype.card G) ↔
      ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ A = nonzero φ := by
  constructor
  · rintro ⟨h, hd⟩
    obtain ⟨φ, hf, hs⟩ := two_thirds_containment h₂ A h (by omega)
    have := (thirds_card hf).2
    exact ⟨φ, hf, eq_of_subset_of_card_le hs (by omega)⟩
  · rintro ⟨φ, hf, rfl⟩
    exact thirds_card hf

theorem three_quarters_bound (A : Finset G) (h : CubeFree A) :
    4 * #A ≤ 3 * Fintype.card G := by
  apply (density_le (by decide : 0 < 4)).mp
  norm_num
  exact h.quarters

theorem three_quarters_sharp (h₂ : ¬ CyclicSylowTwo G) :
    ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ CubeFree (nonzero φ) ∧
      4 * #(nonzero φ) = 3 * Fintype.card G := by
  obtain ⟨φ, hf⟩ := plane_map h₂
  exact ⟨φ, hf, plane_card hf⟩

theorem three_quarters_containment (A : Finset G) (h : CubeFree A)
    (hd : 749 * Fintype.card G ≤ 1000 * #A) :
    ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ A ⊆ nonzero φ := by
  have he := (density_ge (m := 749) (n := 1000) (by decide)).mpr hd
  norm_num at he
  exact quarters_stability h he

theorem three_quarters_equality (A : Finset G) :
    (CubeFree A ∧ 4 * #A = 3 * Fintype.card G) ↔
      ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ A = nonzero φ := by
  constructor
  · rintro ⟨h, hd⟩
    obtain ⟨φ, hf, hs⟩ := three_quarters_containment A h (by omega)
    have := (plane_card hf).2
    exact ⟨φ, hf, eq_of_subset_of_card_le hs (by omega)⟩
  · rintro ⟨φ, hf, rfl⟩
    exact plane_card hf

end GroupCubes
