module

public import GroupCubes.Quarters
public import GroupCubes.Thirds

/-! Convert the rational density statements to integer cardinalities. -/
public section
namespace GroupCubes
open Finset
variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G} {m n : ℕ}

lemma density_ge (hn : 0 < n) :
    (m : ℚ) / n ≤ dens A ↔ m * Fintype.card G ≤ n * #A := by
  rw [dens_eq, div_le_div_iff₀ (by positivity) (by positivity), mul_comm (#A : ℚ)]
  norm_cast

lemma density_le (hn : 0 < n) :
    dens A ≤ (m : ℚ) / n ↔ n * #A ≤ m * Fintype.card G := by
  rw [dens_eq, div_le_div_iff₀ (by positivity) (by positivity), mul_comm (#A : ℚ)]
  norm_cast

lemma density_eq (hn : 0 < n) :
    dens A = (m : ℚ) / n ↔ n * #A = m * Fintype.card G := by
  rw [le_antisymm_iff, density_le hn, density_ge hn, le_antisymm_iff]

lemma thirds_card {φ : G →+ ZMod 3} (hf : Function.Surjective φ) :
    CubeFree (nonzero φ) ∧ 3 * #(nonzero φ) = 2 * Fintype.card G := by
  obtain ⟨h, he⟩ := thirds_model hf
  exact ⟨h, (density_eq (by decide : 0 < 3)).mp (by norm_num; exact he)⟩

lemma plane_card {φ : G →+ Plane} (hf : Function.Surjective φ) :
    CubeFree (nonzero φ) ∧ 4 * #(nonzero φ) = 3 * Fintype.card G := by
  obtain ⟨h, he⟩ := plane_model hf
  exact ⟨h, (density_eq (by decide : 0 < 4)).mp (by norm_num; exact he)⟩

end GroupCubes
