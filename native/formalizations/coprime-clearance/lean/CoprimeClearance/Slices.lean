module

public import CoprimeClearance.Area
public import CoprimeClearance.Counting

/-! Organize the measure charged to a pair and discard empty intersections. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

def cost (v u : ℕ) (p a b : ℝ) :=
  ∑ q ∈ centers v u, volume.real (slice p a b (gap v u q))

open scoped Classical

theorem sum_support {ι : Type} (S : Finset ι) (f : ι → Set ℝ) (M : ℝ)
    (h : ∀ i ∈ S, volume.real (f i) ≤ M) :
    ∑ i ∈ S, volume.real (f i) ≤
      ((S.filter fun i => (f i).Nonempty).card : ℝ) * M := by
  classical
  rw [← nsmul_eq_mul]
  refine le_trans ?_ (sum_le_card_nsmul _ (fun i => volume.real (f i)) M
    fun i hi => h i (mem_filter.mp hi).1)
  rw [sum_filter]
  apply sum_le_sum
  intro i _
  split
  · exact le_rfl
  · rename_i he
    simp [Set.not_nonempty_iff_eq_empty.mp he]

end CoprimeClearance
