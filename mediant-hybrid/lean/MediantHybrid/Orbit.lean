module

public import MediantHybrid.Fibre
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set intervalIntegral
noncomputable section

def orbit (g : ℕ) (f : ℝ → ℝ) (s : ℝ) := (∑ j ∈ Finset.range g, f (s / g + j / g)) / g

def flag (E : Set ℝ) : ℝ → ℝ := E.indicator 1

lemma flag_nonneg (E : Set ℝ) (s : ℝ) : 0 ≤ flag E s :=
  Set.indicator_nonneg (fun _ _ => zero_le_one) _

lemma flag_int {E : Set ℝ} (he : MeasurableSet E) (a b : ℝ) :
    IntervalIntegrable (flag E) volume a b :=
  intervalIntegrable_iff.mpr (IntegrableOn.indicator (integrableOn_const (by finiteness)
    (C := (1 : ℝ))) he)

lemma flag_mass {E : Set ℝ} (he : MeasurableSet E) :
    (∫ x in (0 : ℝ)..1, flag E x) = mass E := by
  rw [integral_of_le zero_le_one, flag, setIntegral_indicator he]
  simp [mass]

lemma int_sum {ι : Type*} {s : Finset ι} {f : ι → ℝ → ℝ} {a b : ℝ}
    (h : ∀ i ∈ s, IntervalIntegrable (f i) volume a b) :
    IntervalIntegrable (fun x => ∑ i ∈ s, f i x) volume a b := by
  rw [show (fun x => ∑ i ∈ s, f i x) = ∑ i ∈ s, f i by ext; simp]
  exact IntervalIntegrable.sum s h

variable {N g r : ℕ} {f : ℝ → ℝ}

lemma orbit_term (hg : 0 < g) (hf : ∀ a b, IntervalIntegrable f volume a b)
    (a b : ℝ) (j : ℕ) :
    IntervalIntegrable (fun s => f (s / g + j / g)) volume a b := by
  have h := (IntervalIntegrable.comp_add_right_iff (f := f) (a := a / g) (b := b / g)
    (c := j / (g : ℝ))).mpr (hf ..)
  have he := h.comp_mul_right (c := (g : ℝ)⁻¹)
  simpa [div_eq_mul_inv, mul_assoc, hg.ne'] using he

lemma orbit_int (hg : 0 < g) (hf : ∀ a b, IntervalIntegrable f volume a b) (a b : ℝ) :
    IntervalIntegrable (orbit g f) volume a b :=
  (int_sum (s := Finset.range g) (fun j _ => orbit_term hg hf a b j)).div_const _

lemma orbit_mean (hg : 0 < g) (hf : ∀ a b, IntervalIntegrable f volume a b) :
    (∫ s in (0 : ℝ)..1, orbit g f s) = ∫ t in (0 : ℝ)..1, f t := by
  unfold orbit
  rw [intervalIntegral.integral_div, intervalIntegral.integral_finsetSum (fun j _ => orbit_term hg hf 0 1 j)]
  have e (j : ℕ) : (∫ s in (0 : ℝ)..1, f (s / g + j / g)) =
      g * ∫ t in (j : ℝ) / g..((j + 1 : ℕ) : ℝ) / g, f t := by
    rw [integral_comp_div_add f (by positivity), smul_eq_mul, zero_div, zero_add]
    push_cast
    rw [add_div, add_comm (1 / (g : ℝ))]
  simp_rw [e]
  rw [← Finset.mul_sum, sum_integral_adjacent_intervals (a := fun j : ℕ => (j : ℝ) / g)
    (fun _ _ => hf ..)]
  simp [hg.ne']

lemma hit_int (N r : ℕ) (a b : ℝ) : IntervalIntegrable (hit N r) volume a b :=
  flag_int (measurable_free ..).compl a b

lemma centered {x : ℝ} (h : x ∈ Icc (-(1 / 2 : ℝ)) (1 / 2)) : distToInt x = |x| := by
  rcases h.2.eq_or_lt with e|e
  · rw [e, distToInt, abs_sub_round_eq_min, Int.fract_eq_self.mpr (by norm_num)]
    norm_num
  · simp [distToInt, round_eq_zero_iff.mpr ⟨h.1, e⟩]

lemma one_mean (hn : 2 ≤ N) : (∫ x in (0 : ℝ)..1, hit N 1 x) = 2 / N := by
  have hp : Function.Periodic (hit N 1) 1 := by
    intro x
    simp only [hit_ite, Nat.cast_one, one_mul]
    rw [show distToInt (x + 1) = distToInt x by simpa using dist_shift x 1]
  have h : 1 / (N : ℝ) ≤ 1 / 2 := by gcongr; exact_mod_cast hn
  let E := Ioo (-(1 / (N : ℝ))) (1 / N)
  have sub : E ⊆ Ioc (-(1 / 2 : ℝ)) (1 / 2) := fun _ hx =>
    ⟨lt_of_le_of_lt (neg_le_neg h) hx.1, hx.2.le.trans h⟩
  have he : (∫ x in (-(1 / 2 : ℝ))..1 / 2, hit N 1 x) = ∫ x in (-(1 / 2 : ℝ))..1 / 2, flag E x := by
    apply integral_congr
    intro x hx
    rw [uIcc_of_le (by norm_num)] at hx
    classical
    simp [hit_ite, centered hx, flag, E, Set.indicator, abs_lt]
  have eq := hp.intervalIntegral_add_eq 0 (-(1 / 2))
  norm_num at eq
  rw [eq, he, integral_of_le (by norm_num), flag, setIntegral_indicator measurableSet_Ioo,
    inter_eq_self_of_subset_right sub]
  simp only [Pi.one_apply, setIntegral_const, smul_eq_mul, mul_one, E, Real.volume_real_Ioo,
    sub_neg_eq_add, max_eq_left (by positivity : (0 : ℝ) ≤ 1 / N + 1 / N)]
  ring

lemma hit_mean (hn : 2 ≤ N) (hr : 0 < r) :
    (∫ t in (0 : ℝ)..1, hit N r t) = 2 / N := by
  have hp : Function.Periodic (hit N 1) 1 := by
    intro x
    simp only [hit_ite, Nat.cast_one, one_mul]
    rw [show distToInt (x + 1) = distToInt x by simpa using dist_shift x 1]
  have e := hp.intervalIntegral_add_zsmul_eq (r : ℤ) 0 (hit_int N 1)
  rw [zero_add, zero_add, one_mean hn] at e
  simp only [zsmul_eq_mul, Int.cast_natCast, mul_one] at e
  rw [show hit N r = fun t => hit N 1 (t * r) by ext t; simp [hit_ite, mul_comm],
    integral_comp_mul_right _ (by positivity), zero_mul, one_mul, e, smul_eq_mul,
    inv_mul_cancel_left₀ (by positivity)]
