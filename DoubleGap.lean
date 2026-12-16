import DoubleGap.Small
import DoubleGap.Shift
import DoubleGap.DenseGeom
import DoubleGap.Audit
import DoubleGap.Common
import DoubleGap.DenseParity
import DoubleGap.AuditPrimes
import DoubleGap.ArithEuler
import DoubleGap.ArithTail
import DoubleGap.Large

/-!
# A two-percent improvement for Lonely Runner separation

For at least two distinct positive integer speeds the times when every
speed is strictly farther than 51/(100n) from an integer have measure
strictly greater than 1/1000000. Here n counts the speeds in the set,
excluding the stationary observer.
-/

open MeasureTheory
namespace LonelyRunner
open DoubleGap

/-- A forbidden interval for the measure of the uncovered times. -/
private theorem cannot_be_small {V : Finset ℕ} {n : ℝ} (hv : 2 ≤ V.card) (hp : posSpeeds V)
    (hc : 1 ≤ fracN n V) (hc' : fracN n V ≤ 1.02) (hn0 : 1.9 ≤ n)
    (hD : holes n V ≤ 0.000001) (hpos : 0 < holes n V) : False := by
  have hn := min_size hn0 hc' hv hp hD
  have hn' : 0 < n := by linarith
  obtain ⟨gain,rows,cost⟩ := geom hn hp hpos tentBound
  have shells := obtainShell hn hp gain
  obtain ⟨S,m,bulk⟩ := obtainBulk hn hc hc' hp hD (pairBounds hn') shells rows
  obtain ⟨G,hG⟩ := commonScale hn hc hc' hp hD bulk (shiftBound (by linarith))
  have hpair := cost S bulk.sub bulk.ne m bulk.mean
  obtain ⟨M,T,hT⟩ := obtainBudget hn' hc' hp bulk hpair hG
  rcases lt_or_ge (M/n) 2 with h₁|h₁
  · exact close_small hn hT h₁ primeSquares
  rcases lt_or_ge (M/n) 210 with h₂|h₂
  · exact close_middle hn' hT h₁ h₂ primeSquares
  · exact close_large hn' hT h₂ (eulerBound smallEulerBound tailBound)

private theorem improve_positive {V : Finset ℕ} {a : ℝ} (hv : 2 ≤ V.card) (hp : posSpeeds V)
    (ha : 1 ≤ a) (hb : a ≤ 1.02) (hd : 0 < volume.real (uncovered V (a/(2*V.card)))) :
    0.000001 < volume.real (uncovered V (a/(2*V.card))) := by
  have hm : (2:ℝ) ≤ V.card := by exact_mod_cast hv
  have hm' : (0:ℝ) < V.card := by linarith
  have ha' : 0 < a := by linarith
  let n := (V.card:ℝ)/a
  have hn : 1.9 ≤ n := (le_div_iff₀ ha').mpr (by linarith)
  have he : fracN n V = a := by unfold fracN n; field_simp
  have hr : rad n = a/(2*V.card) := by unfold rad n; field_simp
  rw [← hr] at hd ⊢
  by_contra! h
  exact cannot_be_small hv hp (he ▸ ha : 1 ≤ fracN n V) (by rwa [he]) hn h hd

private theorem base_positive {V : Finset ℕ} (hv : 2 ≤ V.card) (hp : posSpeeds V) :
    0 < volume.real (uncovered V (1/(2*V.card))) := by
  let d : ℝ := 1/(2*V.card)
  have hm : (2:ℝ) ≤ V.card := by exact_mod_cast hv
  have hm' : (0:ℝ) < V.card := by linarith
  have hd : 0 < d := by unfold d; positivity
  have hh : d < 1/2 := by unfold d; field_simp; linarith
  have hV : V.Nonempty := Finset.card_pos.mp (by omega)
  have hvol := fourier_uncovered_bound hV hp hd.le hh
  rw [show 2*d*V.card = 1 by unfold d; field_simp] at hvol
  have hπ := Real.pi_pos
  have hsin := Real.sin_pos_of_pos_of_lt_pi (show 0 < 2*Real.pi*d by positivity)
    (show 2*Real.pi*d < Real.pi by nlinarith)
  change 0 < (volume (uncovered V d)).toReal
  linarith [div_pos hsin hπ]

/-- Widening the arcs by at most a millionth of their initial radius
preserves positivity. Iterating avoids a separate continuity argument. -/
private theorem widen {V : Finset ℕ} {a b : ℝ} (hv : 2 ≤ V.card) (hp : posSpeeds V)
    (ha : 1 ≤ a) (hab : a ≤ b) (hb : b ≤ 1.02) (hstep : b ≤ a + 0.000001)
    (hc : 0.000001 < volume.real (uncovered V (a/(2*V.card)))) :
    0 < volume.real (uncovered V (b/(2*V.card))) := by
  have hm : (2:ℝ) ≤ V.card := by exact_mod_cast hv
  have hm' : (0:ℝ) < V.card := by linarith
  have ha' : 0 < a := by linarith
  let s := b/a
  let d : ℝ := a/(2*V.card)
  have hd : 0 < d := by unfold d; positivity
  have hd' : d ≤ 1/2 := by unfold d; field_simp; linarith
  have hs : 1 ≤ s := (one_le_div ha').mpr hab
  have hs' : s ≤ 1.000001 := (div_le_iff₀ ha').mpr (by linarith)
  have hr : s*d = b/(2*V.card) := by unfold d s; field_simp
  have hsd : s*d ≤ 1/2 := by rw [hr]; field_simp; linarith
  have h := excessMass_dilation V hp 1 hd.le hs hsd
  rw [excessMass_one V hp hd.le hd',excessMass_one V hp (by nlinarith) hsd] at h
  rw [← hr]
  change 0.000001 < volume.real (uncovered V d) at hc
  linarith only [h,hs,hs',mul_lt_mul_of_pos_left hc (show 0 < s by linarith)]

theorem uncovered_gap_double {V : Finset ℕ} (hv : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    1/1000000 < volume.real (uncovered V (51/(100*V.card))) := by
  have h (k : ℕ) (hk : k ≤ 20000) :
      0.000001 < volume.real (uncovered V ((1+(k:ℝ)*0.000001)/(2*V.card))) := by
    induction k with
    | zero =>
      simp only [Nat.cast_zero,zero_mul,add_zero]
      exact improve_positive hv hp le_rfl (by norm_num) (base_positive hv hp)
    | succ k ih =>
      have hi := ih (by omega)
      have hb : (k:ℝ)+1 ≤ 20000 := by exact_mod_cast hk
      push_cast
      apply improve_positive hv hp (by linarith [Nat.cast_nonneg (α:=ℝ) k]) (by linarith)
      exact widen hv hp (by linarith [Nat.cast_nonneg (α:=ℝ) k]) (by linarith)
        (by linarith) (by linarith) hi
  have hc := h 20000 le_rfl
  rw [show (1+((20000:ℕ):ℝ)*0.000001)/(2*V.card) = 51/(100*V.card) by
    push_cast; ring] at hc
  exact (show (1:ℝ)/1000000 ≤ 0.000001 by norm_num).trans_lt hc

theorem universal_gap_double {V : Finset ℕ} (hv : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    ∃ t ∈ Set.Icc (0:ℝ) 1, ∀ v ∈ V, 51/(100*V.card) < distZ (v*t) := by
  have hvol := uncovered_gap_double hv hp
  obtain ⟨t,ht⟩ := MeasureTheory.nonempty_of_measure_ne_zero
    (show volume (uncovered V (51/(100*V.card))) ≠ 0 by
      intro hzero
      norm_num [Measure.real,hzero] at hvol)
  exact ⟨t,ht.1,ht.2⟩

end LonelyRunner
