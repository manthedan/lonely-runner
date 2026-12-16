import DoubleGap.DenseGrid
import DoubleGap.Saw

/-!
For two grids of centers, separate intersections at a common center.
Those from distinct centers cost at most the product of the arc lengths.
The selected common centers of one grid have measure linear in its radius.
-/
open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Rescale

variable {b u v g p : ℕ} {d : ℝ}

def slice (g b : ℕ) (d : ℝ) := badArc g (d / ((b/g:ℕ):ℝ))
def joint (b v : ℕ) (d : ℝ) := slice (b.gcd v) (max b v) d
def mask (b : ℕ) (E : Finset ℕ) (d : ℝ) := ⋃ v ∈ E, slice (b.gcd v) b d

theorem slice_inc (hg : 0 < g) (hb : 0 < b) (hgb : g ∣ b) (hgu : g ∣ u) (hub : u ≤ b)
    (_hd : 0 ≤ d) : slice g b d ⊆ badArc u d := by
  intro t ht
  have hb' : 0 < b/g := Nat.div_pos (Nat.le_of_dvd hb hgb) hg
  have h : ‖g • t‖ ≤ d / ((b/g:ℕ):ℝ) := ht
  have hu : ((u/g:ℕ):ℝ) ≤ ((b/g:ℕ):ℝ) := by exact_mod_cast Nat.div_le_div_right hub
  change ‖u • t‖ ≤ d
  rw [← Nat.div_mul_cancel hgu, mul_smul]
  refine norm_nsmul_le.trans ?_
  exact (mul_le_mul hu h (norm_nonneg _) (by positivity)).trans_eq (by field_simp)

theorem slice_sub (hg : 0 < g) (hb : 0 < b) (hd : 0 ≤ d) (hgb : g ∣ b) :
    slice g b d ⊆ badArc b d :=
  slice_inc hg hb hgb hgb le_rfl hd

theorem same_meas (b v : ℕ) (d : ℝ) : MeasurableSet (joint b v d) := measurableSet_badArc _ _

theorem mask_meas (b : ℕ) (E : Finset ℕ) (d : ℝ) : MeasurableSet (mask b E d) :=
  MeasurableSet.biUnion (Finset.countable_toSet E) (fun _ _ => measurableSet_badArc _ _)

theorem mask_sub (hb : 0 < b) (hd : 0 ≤ d) (E : Finset ℕ) :
    mask b E d ⊆ badArc b d := by
  apply iUnion₂_subset
  intro v _
  exact slice_sub (Nat.gcd_pos_of_pos_left _ hb) hb hd (Nat.gcd_dvd_left _ _)

private theorem slice_cell (hg : 0 < g) (hb : 0 < b) (hgb : g ∣ b) (hd' : d < 1/2)
    (j : ℕ) {z : ℝ} (hz : |z| ≤ d) :
    ((((j:ℝ)+z)/b : ℝ) : UnitAddCircle) ∈ slice g b d ↔
      ∃ k : ℤ, (j:ℤ) = k*(b/g:ℕ) := by
  let l := b/g
  have hl : 0 < l := Nat.div_pos (Nat.le_of_dvd hb hgb) hg
  have hl' : (0:ℝ) < l := by positivity
  have hgl : (l:ℝ)*g = b := by exact_mod_cast Nat.div_mul_cancel hgb
  change ‖g • ((((j:ℝ)+z)/b : ℝ) : UnitAddCircle)‖ ≤ d/(l:ℝ) ↔ _
  rw [← AddCircle.coe_nsmul, nsmul_eq_mul,
    show (g:ℝ) * (((j:ℝ)+z)/b) = (j+z)/l by rw [← hgl]; field_simp,
    ← distZ_eq_norm]
  have eq (k : ℤ) : |((j:ℝ)+z)/l - k| = |(j:ℝ)+z-k*l|/l := by
    rw [div_sub' hl'.ne', abs_div, abs_of_pos hl']
    congr 2
    ring
  constructor
  · intro h
    let k := round (((j:ℝ)+z)/l)
    have hk : |((j:ℝ)+z)/l - k| ≤ d/l := h
    rw [eq,div_le_div_iff_of_pos_right hl',abs_le] at hk
    have he : |(j:ℝ)-k*l| < 1 := abs_lt.mpr ⟨by linarith [(abs_le.mp hz).2],
      by linarith [(abs_le.mp hz).1]⟩
    have hi : |(j:ℤ)-k*l| < 1 := by exact_mod_cast he
    obtain ⟨h₁,h₂⟩ := abs_lt.mp hi
    exact ⟨k,by change (j:ℤ) = k*l; omega⟩
  · rintro ⟨k,hk⟩
    have h : (j:ℝ) = k*l := by exact_mod_cast hk
    apply le_trans (round_le _ k)
    rw [eq,show (j:ℝ)+z-k*l=z by linarith]
    exact div_le_div_of_nonneg_right hz hl'.le

def picked (b : ℕ) (E : Finset ℕ) (j : ℕ) : Prop :=
  ∃ v ∈ E, ∃ k : ℤ, (j:ℤ) = k * ((b/b.gcd v:ℕ):ℤ)

private theorem mask_cell (hb : 0 < b) (E : Finset ℕ) (hd' : d < 1/2)
    (j : ℕ) {z : ℝ} (hz : |z| ≤ d) :
    ((((j:ℝ)+z)/b : ℝ) : UnitAddCircle) ∈ mask b E d ↔ picked b E j := by
  simp only [mask,picked,mem_iUnion]
  exact exists_congr fun v => by
    simp only [exists_prop]
    exact and_congr_right fun _ =>
      slice_cell (Nat.gcd_pos_of_pos_left v hb) hb (Nat.gcd_dvd_left b v) hd' j hz

open scoped Classical in
theorem mask_vol (hb : 0 < b) (E : Finset ℕ) (hd : 0 ≤ d) (hd' : d < 1/2) :
    volume.real (mask b E d) =
      (b:ℝ)⁻¹ * (∑ j ∈ Finset.range b, if picked b E j then (1:ℝ) else 0) * (2*d) := by
  have h := integral_badArc_cells hb hd hd'.le (mask b E d) (mask_meas _ _ _)
  rw [inter_eq_self_of_subset_right (mask_sub hb hd E)] at h
  rw [h,mul_assoc,Finset.sum_mul]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  calc
    _ = ∫ _z in -d..d, (if picked b E j then (1:ℝ) else 0) := by
      refine intervalIntegral.integral_congr fun z hz => ?_
      rw [uIcc_of_le (by linarith : -d ≤ d)] at hz
      simp only [Set.indicator,mask_cell hb E hd' j (abs_le.mpr hz)]
    _ = _ := by rw [intervalIntegral.integral_const,smul_eq_mul]; ring

theorem mask_scale (hb : 0 < b) (E : Finset ℕ) (hd : 0 ≤ d) (hd' : d < 1/2)
    (hp : (1:ℝ) ≤ p) : volume.real (mask b E d) = p * volume.real (mask b E (d/p)) := by
  have hp' : (0:ℝ) < p := by linarith
  rw [mask_vol hb E hd hd',mask_vol hb E (by positivity : (0:ℝ) ≤ d/p)
    (lt_of_le_of_lt (div_le_self hd hp) hd')]
  field_simp

theorem noncentral_ordered (hu : 0 < u) (huv : u ≤ v) (hd : 0 ≤ d) (hd' : d < 1/2) :
    volume.real ((badArc v d ∩ badArc u d) \ joint v u d) ≤ 4*d^2 := by
  let g := u.gcd v
  let a := u/g
  let b := v/g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hu
  have ha : 0 < a := Nat.div_pos (Nat.le_of_dvd hu (Nat.gcd_dvd_left _ _)) hg
  have hab : a ≤ b := Nat.div_le_div_right huv
  have hb : 0 < b := ha.trans_le hab
  have hv := hu.trans_le huv
  have hsub : joint v u d ⊆ badArc v d ∩ badArc u d := by
    rw [joint,Nat.gcd_comm v u,max_eq_left huv]
    exact subset_inter (slice_sub hg hv hd (Nat.gcd_dvd_right _ _))
      (slice_inc hg hv (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_left _ _) huv hd)
  have hb' : (1:ℝ) ≤ b := by exact_mod_cast hb
  have hvol : volume.real (joint v u d) = 2*(d/b) := by
    rw [joint,Nat.gcd_comm v u,max_eq_left huv,slice,Measure.real,volume_badArc hg]
    rw [min_eq_right (by linarith [div_le_self hd hb'] : 2*(d/b) ≤ 1),
      ENNReal.toReal_ofReal (by positivity)]
  rw [measureReal_sdiff hsub (same_meas v u d) (measure_ne_top _ _),
    pair_overlap hu huv hd hd',hvol]
  have he := variance_lip (((b:ℝ)+a)*d) (((b:ℝ)-a)*d)
  rw [show ((b:ℝ)+a)*d-((b:ℝ)-a)*d = 2*a*d by ring,
    abs_of_nonneg (by positivity : 0 ≤ 2*(a:ℝ)*d)] at he
  change 4*d^2 + (sawtoothVariance (((b:ℝ)+a)*d) - sawtoothVariance (((b:ℝ)-a)*d)) /
    (a*b) - 2*(d/b) ≤ _
  rw [sub_le_iff_le_add', add_comm, add_le_add_iff_right]
  refine (div_le_div_of_nonneg_right he (by positivity)).trans_eq ?_
  field_simp
  try ring

theorem noncentral (hb : 0 < b) (hv : 0 < v) (hd : 0 ≤ d) (hd' : d < 1/2) :
    volume.real ((badArc b d ∩ badArc v d) \ joint b v d) ≤ 4*d^2 := by
  rcases le_total v b with h|h
  · exact noncentral_ordered hv h hd hd'
  rw [inter_comm, show joint b v d = joint v b d by rw [joint,joint,Nat.gcd_comm,max_comm]]
  exact noncentral_ordered hb h hd hd'

end LonelyRunner.DoubleGap.Rescale
