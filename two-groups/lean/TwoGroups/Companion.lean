module

public import TwoGroups.Enumeration
public import TwoGroups.Compute

/-! The d = 4 example from ProbXiv comment 1 (17 August 2026), credited
there to GPT-5.5. No asymptotic assertion is used. -/
public section
open Finset
namespace TwoGroups

private theorem ord16 (x : ZMod 16) : addOrderOf x = 16 / Nat.gcd 16 x.val := by
  simpa using ZMod.addOrderOf_coe x.val (by decide : 16 ≠ 0)

theorem centered_cases (A : Finset (ZMod 16)) :
    (A.card = 13 ∧ Centered (n := 4) A) ↔ A = centeredFour ∨ A = centeredTwelve := by
  have four : centeredFour.card = 13 := by decide +kernel
  have twelve : centeredTwelve.card = 13 := by decide +kernel
  change (A.card = 13 ∧ ∀ x ∈ A, ∀ y : ZMod 16, addOrderOf x < addOrderOf y → y ∈ A) ↔ _
  simp_rw [ord16]
  constructor
  · rintro ⟨size,h⟩
    by_cases sub : centeredFour ⊆ A
    · exact Or.inl (eq_of_subset_of_card_le sub (by omega)).symm
    obtain ⟨y,hy,miss⟩ := not_subset.mp sub
    have gap : ∀ b ∈ centeredFour, ∀ x : ZMod 16,
        16 / Nat.gcd 16 b.val ≤ 16 / Nat.gcd 16 x.val → x ≠ b → x ∈ centeredTwelve ∨ b ≠ 12 := by
      decide +kernel
    have strict : ∀ b ∈ centeredFour, b ≠ 12 → ∀ x : ZMod 16,
        16 / Nat.gcd 16 b.val ≤ 16 / Nat.gcd 16 x.val → x ∈ centeredFour := by
      decide +kernel
    have ge (x : ZMod 16) (hx : x ∈ A) := le_of_not_gt (mt (h x hx y) miss)
    by_cases eq : y = 12
    · right
      exact eq_of_subset_of_card_le (fun x hx =>
        (gap y hy x (ge x hx) (by rintro rfl; contradiction)).resolve_right (not_not.mpr eq))
        (by omega)
    · left
      exact eq_of_subset_of_card_le (fun x hx => strict y hy eq x (ge x hx)) (by omega)
  · rintro (rfl | rfl) <;> decide +kernel

theorem example_result : orderedCount exampleSet = 500 ∧ distinctCount exampleSet = 46 := by
  have e : exampleSet = (Mask.readSet 16389)ᶜ := by decide +kernel
  rw [e]
  obtain ⟨a,b⟩ := Mask.counts (d := 16389) (by decide)
  exact ⟨a.trans Mask.example_counts.1,b.trans Mask.example_counts.2⟩

theorem four_result : orderedCount centeredFour = 960 ∧ distinctCount centeredFour = 83 := by
  have e : centeredFour = (Mask.readSet 273)ᶜ := by decide +kernel
  rw [e]
  obtain ⟨a,b⟩ := Mask.counts (d := 273) (by decide)
  exact ⟨a.trans Mask.four_counts.1,b.trans Mask.four_counts.2⟩

theorem twelve_result : orderedCount centeredTwelve = 960 ∧ distinctCount centeredTwelve = 83 := by
  have e : centeredTwelve = (Mask.readSet 4353)ᶜ := by decide +kernel
  rw [e]
  obtain ⟨a,b⟩ := Mask.counts (d := 4353) (by decide)
  exact ⟨a.trans Mask.twelve_counts.1,b.trans Mask.twelve_counts.2⟩

end TwoGroups
