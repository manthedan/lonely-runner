module

public import CoprimeClearance.LayerArea
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Integrate the discrepancy between the number of active displacements and the section width.
The integration interval has length at most the smaller of a and b/p. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset
open scoped Classical

def remainder {ι : Type} (I : Finset ι) (d : ι → ℝ) (p a b P t : ℝ) : ℝ :=
  (∑ i ∈ I, (layer p a b (d i)).indicator (1 : ℝ → ℝ) t) - breadth p a b t * P

theorem remainder_eq {ι : Type} (I : Finset ι) (d : ι → ℝ) (p a b P : ℝ)
    {t : ℝ} (ht : t ∈ Set.Icc 0 (depth p a b)) :
    remainder I d p a b P t =
      ((I.filter fun i => d i ∈ Set.Icc (leftEnd p a b t) (rightEnd p a b t)).card : ℝ) -
        breadth p a b t * P := by
  simp only [remainder, Set.indicator, layer, Set.mem_inter_iff, ht, true_and,
    Set.mem_ofPred, Pi.one_apply, sum_boole, Set.mem_Icc]

theorem remainder_integral {ι : Type} (I : Finset ι) (d : ι → ℝ) (P : ℝ)
    {p a b : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    IntegrableOn (remainder I d p a b P) (Set.Icc 0 (depth p a b)) ∧
    (∫ t in Set.Icc 0 (depth p a b), remainder I d p a b P t) =
      (∑ i ∈ I, volume.real (slice p a b (d i))) - area (1 + p) a b * P := by
  let f i := (layer p a b (d i)).indicator (1 : ℝ → ℝ)
  have hf (i) (_ : i ∈ I) : IntegrableOn (f i) (Set.Icc 0 (depth p a b)) volume := by
    apply Integrable.indicator _ (layer_meas ..)
    exact integrableOn_const
  have hc : Continuous (breadth p a b) := by
    unfold breadth leftEnd rightEnd
    fun_prop
  have hg := (hc.integrableOn_Icc (a := 0) (b := depth p a b) (μ := volume)).mul_const P
  refine ⟨(integrable_finsetSum I hf).sub hg, ?_⟩
  unfold remainder
  rw [integral_sub (integrable_finsetSum I hf) hg, integral_finsetSum I hf,
    integral_mul_const, ← breadth_integral hp ha hb, intervalIntegral.integral_of_le
      (depth_pos hp ha hb).le, ← integral_Icc_eq_integral_Ioc]
  congr 1
  apply sum_congr rfl
  intro i _
  unfold f
  rw [integral_indicator_one (layer_meas ..), measureReal_restrict_apply (layer_meas ..),
    slice_layer hp ha, Set.inter_eq_self_of_subset_left
      (show layer p a b (d i) ⊆ Set.Icc 0 (depth p a b) from Set.inter_subset_left)]

/-- Translating both window endpoints preserves the breadth and the counting error. -/
theorem shifted_cost_sharp (r : ℝ) {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p a b : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    (∑ q ∈ centers v u, volume.real (slice p a b (gap v u q - r))) ≤
      area (1 + p) a b * (v * (u : ℝ)) + depth p a b * Nat.gcd v u := by
  obtain ⟨hi, he⟩ := remainder_integral (centers v u) (fun q => gap v u q - r) (v * (u : ℝ)) hp ha hb
  have h : (∫ t in Set.Icc 0 (depth p a b), remainder (centers v u) (fun q => gap v u q - r) p a b
      (v * (u : ℝ)) t) ≤ ∫ _ in Set.Icc 0 (depth p a b), (Nat.gcd v u : ℝ) := by
    apply setIntegral_mono_on hi integrableOn_const measurableSet_Icc
    intro t ht
    rw [remainder_eq _ _ _ _ _ _ ht, sub_le_iff_le_add', breadth]
    rw [show rightEnd p a b t - leftEnd p a b t =
      (rightEnd p a b t + r) - (leftEnd p a b t + r) by ring]
    apply count_window hv hu (filter_subset ..) (add_le_add_left (layer_bounds hp ha ht).2.1 r)
    intro q hq
    obtain ⟨hl, hr⟩ := (mem_filter.mp hq).2
    exact ⟨le_sub_iff_add_le.mp hl, sub_le_iff_le_add.mp hr⟩
  rw [he, setIntegral_const, smul_eq_mul, Real.volume_real_Icc_of_le
    (depth_pos hp ha hb).le, sub_zero] at h
  exact sub_le_iff_le_add'.mp h

theorem cost_sharp {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p a b : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    cost v u p a b ≤ area (1 + p) a b * (v * (u : ℝ)) + depth p a b * Nat.gcd v u := by
  simpa only [cost, sub_zero] using shifted_cost_sharp 0 hv hu hp ha hb

theorem grid_error {p a b y : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) (hy : 0 < y) :
    |gridSum p a b y - area (1 + p) a b * y| ≤ depth p a b := by
  let I := Finset.Icc (1 : ℤ) ⌊((a + b) / 2 + p * a) * y⌋
  let d (m : ℤ) := (m : ℝ) / y
  have h : ∀ t ∈ Set.Icc 0 (depth p a b), ‖remainder I d p a b y t‖ ≤ 1 := by
    intro t ht
    obtain ⟨hl, hm, hr⟩ := layer_bounds hp ha ht
    let l := leftEnd p a b t * y
    let r := rightEnd p a b t * y
    have he : (I.filter fun i => d i ∈ Set.Icc (leftEnd p a b t) (rightEnd p a b t)) =
        Finset.Icc ⌈l⌉ ⌊r⌋ := by
      ext i
      simp only [mem_filter, I, Finset.mem_Icc, d, Set.mem_Icc, le_div_iff₀ hy, div_le_iff₀ hy,
        Int.ceil_le, Int.le_floor]
      refine ⟨And.right, fun h₁ => ⟨⟨?_, ?_⟩, h₁⟩⟩
      · have h₂ : (0 : ℝ) < (i : ℝ) := lt_of_lt_of_le (mul_pos hl hy) h₁.1
        have : (0 : ℤ) < i := by exact_mod_cast h₂
        omega
      · exact h₁.2.trans (mul_le_mul_of_nonneg_right hr hy.le)
    rw [Real.norm_eq_abs, remainder_eq _ _ _ _ _ _ ht, he, breadth, sub_mul]
    have hu := int_window (show l ≤ r from mul_le_mul_of_nonneg_right hm hy.le)
    change |((Finset.Icc ⌈l⌉ ⌊r⌋).card : ℝ) - (r - l)| ≤ 1
    apply abs_le.mpr
    refine ⟨?_, by linarith⟩
    rw [Int.card_Icc, ← Int.cast_natCast]
    have hh := (Int.cast_le (R := ℝ)).mpr (Int.self_le_toNat (⌊r⌋ + 1 - ⌈l⌉))
    rw [Int.cast_sub, Int.cast_add, Int.cast_one] at hh
    linarith [Int.lt_floor_add_one r, Int.ceil_lt_add_one l]
  have h' := norm_setIntegral_le_of_norm_le_const (μ := volume) (by finiteness) h
  rw [(remainder_integral I d y hp ha hb).2, Real.norm_eq_abs,
    Real.volume_real_Icc_of_le (depth_pos hp ha hb).le, sub_zero, one_mul] at h'
  exact h'

end CoprimeClearance
