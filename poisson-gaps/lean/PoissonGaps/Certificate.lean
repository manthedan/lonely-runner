module

public import PoissonGaps.Knots

@[expose] public section
namespace PoissonGaps
noncomputable section

theorem peak_pos : 0 < peak := by norm_num [peak]
theorem delta_pos : 0 < delta := by norm_num [delta]
theorem delta_le : delta ≤ 21/10 := by norm_num [delta]
theorem single_limit : peak + 2*delta ≤ 34 := by norm_num [peak, delta]
theorem double_limit : 3*peak + 2*delta ≤ 94 := by norm_num [peak, delta]
theorem triple_limit : peak ≤ 30 := by norm_num [peak]

theorem inner_knot {j : ℕ} (hj : j ≤ 47) :
    (j : ℝ) - 47 ≤ value j ∧ -(423/20) ≤ value j := by
  have h : ∀ i : Fin 48, ((i.val : ℤ)-47)*denom ≤ knot i ∧
      -423*denom ≤ 20*knot i := by decide +kernel
  have e : ((j : ℝ)-47)*denom ≤ knot j ∧ -423*(denom : ℝ) ≤ 20*knot j := by
    exact_mod_cast h ⟨j,by omega⟩
  rw [value, le_div_iff₀ denom_pos, le_div_iff₀ denom_pos]
  exact ⟨e.1, by linarith [e.2]⟩

theorem outer_knot {j : ℕ} (hj : 47 ≤ j) (hu : j ≤ 189) :
    value j ≤ (j : ℝ)-47 ∧ (125 ≤ j → value j ≤ 0) := by
  have h : ∀ i : Fin 190, 47 ≤ i.val → knot i ≤ ((i.val : ℤ)-47)*denom ∧
      (125 ≤ i.val → knot i ≤ 0) := by decide +kernel
  have e : (knot j : ℝ) ≤ ((j : ℝ)-47)*denom ∧ (125 ≤ j → (knot j : ℝ) ≤ 0) := by
    exact_mod_cast h ⟨j,by omega⟩ hj
  rw [value, div_le_iff₀ denom_pos]
  exact ⟨e.1, fun hj ↦ div_nonpos_of_nonpos_of_nonneg (e.2 hj) denom_pos.le⟩

/- At the cutoff use the smaller, right-hand value of the test. -/
set_option maxHeartbeats 4000000 in
theorem spare_knot {j l : ℕ} (ha : 47 ≤ j) (hb : j ≤ 125) (hc : j ≤ l) (hd : l ≤ j+47) :
    value j / 2 + value l ≤ delta + max (13 + (j : ℝ) - l) 0 / 2 +
      (if l < 125 then (l : ℝ)-47 else 0) := by
  have h : ∀ u : Fin 79, ∀ v : Fin 48,
      let x := 47+u.val
      let y := x+v.val
      knot x + 2*knot y ≤ 134840607979423859574421362310791910933653922 +
        max (13+(x : ℤ)-y) 0 * denom + 2*(if y < 125 then (y : ℤ)-47 else 0)*denom := by
    decide +kernel
  have a := h ⟨j-47,by omega⟩ ⟨l-j,by omega⟩
  dsimp only at a
  rw [show 47+(j-47) = j by omega, show j+(l-j) = l by omega] at a
  have e : (knot j : ℝ) + 2*knot l ≤ 134840607979423859574421362310791910933653922 +
      max (13+(j : ℝ)-l) 0 * denom + 2*(if l < 125 then (l : ℝ)-47 else 0)*denom := by
    split <;> rename_i he <;> simp only [he, ↓reduceIte] at a <;> exact_mod_cast a
  unfold value delta
  norm_num only [denom, Int.cast_ofNat] at *
  linarith only [e]

end
end PoissonGaps
