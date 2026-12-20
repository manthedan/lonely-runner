module

public import MediantHybrid.Orbit
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N g r : ℕ} {G R : Finset ℕ} {E : Set ℝ}

lemma union_bound {t : ℝ} (h : t ∈ free N G) (R : Finset ℕ) :
    1 - ∑ r ∈ R, hit N r t ≤ flag (free N (G ∪ R)) t := by
  have pos (r : ℕ) (_ : r ∈ R) : 0 ≤ hit N r t := flag_nonneg _ _
  by_cases he : t ∈ free N (G ∪ R)
  · rw [flag, indicator_of_mem he, Pi.one_apply]
    exact sub_le_self _ (Finset.sum_nonneg pos)
  have hh : ∃ r ∈ R, distToInt (r * t) < 1 / (N : ℝ) := by
    by_contra! hu
    exact he fun v hv => (Finset.mem_union.mp hv).elim (h v) (hu v)
  obtain ⟨r, hr, he'⟩ := hh
  have e := Finset.single_le_sum pos hr
  rw [hit_ite, ite_eq_left he'] at e
  exact (sub_nonpos.mpr e).trans (flag_nonneg _ _)

lemma periodic_free (N : ℕ) (G : Finset ℕ) (hg : 0 < g) (hd : ∀ v ∈ G, g ∣ v) :
    Function.Periodic (fun t => t ∈ free N G) (1 / (g : ℝ)) := by
  intro t
  have eq (v) (hv : v ∈ G) : distToInt (v * (t + 1 / g)) = distToInt (v * t) := by
    obtain ⟨k, rfl⟩ := hd v hv
    rw [show ((g * k : ℕ) : ℝ) * (t + 1 / g) = ((g * k : ℕ) : ℝ) * t + (k : ℤ) by push_cast; field_simp,
      dist_shift]
  exact propext ⟨fun h v hv => (eq v hv) ▸ h v hv, fun h v hv => (eq v hv).symm ▸ h v hv⟩

lemma shift_int {f : ℝ → ℝ} (hf : ∀ a b, IntervalIntegrable f volume a b) (c a b : ℝ) :
    IntervalIntegrable (fun t => f (t + c)) volume a b :=
  (IntervalIntegrable.comp_add_right_iff (f := f)).mpr (hf ..)

lemma weighted (N r : ℕ) (hg : 0 < g) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume 0 1) (hp : Function.Periodic f (1 / (g : ℝ))) :
    (∫ t in (0 : ℝ)..1, f t * hit N r t) = ∫ t in (0 : ℝ)..1, f t * fibre N g r t := by
  let F := fun t => f t * hit N r t
  have hi : IntervalIntegrable F volume 0 1 := by
    have e : F = (free N {r})ᶜ.indicator f := by
      ext t
      classical
      simp [F, hit, indicator]
    rw [e, intervalIntegrable_iff]
    exact (intervalIntegrable_iff.mp hf).indicator (measurable_free ..).compl
  have per : Function.Periodic F 1 := by
    have h1 : Function.Periodic f 1 := by simpa [hg.ne'] using hp.nat_mul g
    have h2 := periodic_free N {r} (g := 1) (by decide) (by simp)
    norm_num at h2
    intro x
    classical
    simp [F, h1 x, hit, indicator, h2 x]
  have shift (j : ℕ) (x : ℝ) : f (x + j / g) = f x := by
    simpa only [mul_one_div] using hp.nat_mul j x
  have eq : (fun t => f t * fibre N g r t) =
      fun t => (∑ j ∈ Finset.range g, F (t + j / g)) / g := by
    ext t
    simp [F, fibre, shift, ← Finset.mul_sum, mul_div_assoc]
  have e (j : ℕ) : (∫ x in (0 : ℝ)..1, F (x + j / g)) = ∫ x in (0 : ℝ)..1, F x := by
    rw [intervalIntegral.integral_comp_add_right, zero_add, add_comm (1 : ℝ),
      per.intervalIntegral_add_eq _ 0, zero_add]
  rw [eq, intervalIntegral.integral_div, intervalIntegral.integral_finsetSum (s := Finset.range g)
    (fun j _ => shift_int (per.intervalIntegrable₀ one_ne_zero hi) (j / (g : ℝ)) 0 1)]
  simp_rw [e]
  simp [hg.ne', F]

lemma average_eq (hg : 0 < g) (he : MeasurableSet E)
    (hp : Function.Periodic (fun t => t ∈ E) (1 / (g : ℝ))) (N r : ℕ) :
    (∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t) = mass (E ∩ (free N {r})ᶜ) := by
  have h : Function.Periodic (flag E) (1 / (g : ℝ)) := by
    intro x
    classical
    simp only [flag, indicator, Pi.one_apply, Iff.of_eq (hp x)]
  have eq := weighted N r hg (flag_int he 0 1) h
  have h1 : (fun t => flag E t * hit N r t) = flag (E ∩ (free N {r})ᶜ) := by
    ext t
    classical
    by_cases ht : t ∈ E <;> simp [flag, hit, indicator, ht]
  have h2 : (fun t => flag E t * fibre N g r t) = E.indicator (fibre N g r) := by
    ext t
    classical
    simp [flag, indicator]
  rw [h1, flag_mass (he.inter (measurable_free ..).compl), h2,
    intervalIntegral.integral_of_le zero_le_one, setIntegral_indicator he] at eq
  exact eq.symm

lemma losses (he : MeasurableSet E) (hs : E ⊆ free N G) (R : Finset ℕ) :
    mass E - ∑ r ∈ R, mass (E ∩ (free N {r})ᶜ) ≤ miss N (G ∪ R) := by
  have hi (r) (_ : r ∈ R) := flag_int (he.inter (measurable_free N {r}).compl) 0 1
  have e := intervalIntegral.integral_mono_on zero_le_one
    ((flag_int he 0 1).sub (int_sum hi)) (flag_int (measurable_free N (G ∪ R)) 0 1)
  rw [intervalIntegral.integral_sub (flag_int he 0 1) (int_sum hi),
    intervalIntegral.integral_finsetSum hi, flag_mass he, flag_mass (measurable_free ..)] at e
  simp_rw [flag_mass (he.inter (measurable_free ..).compl)] at e
  apply e
  intro x _
  classical
  by_cases hx : x ∈ E
  · simpa [flag, hit, indicator, hx] using union_bound (hs hx) R
  · simpa [flag, indicator, hx] using flag_nonneg (free N (G ∪ R)) x

lemma general_bound (hn : 2 ≤ N) (hg : 0 < g) (hr : ∀ r ∈ R, 0 < r)
    (he : MeasurableSet E) (hs : E ⊆ free N G)
    (hp : Function.Periodic (fun t => t ∈ E) (1 / (g : ℝ))) :
    mass E * (1 - ∑ r ∈ R, (2 / (N : ℝ) + (g.gcd r : ℝ) / g)) ≤
      mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ∧
    mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ≤ miss N (G ∪ R) := by
  constructor
  · rw [mul_sub, mul_one, Finset.mul_sum]
    apply sub_le_sub_left
    apply Finset.sum_le_sum
    intro r h
    have hi : IntervalIntegrable (fibre N g r) volume 0 1 :=
      (int_sum (s := Finset.range g) (fun j _ =>
        shift_int (hit_int N r) (j / (g : ℝ)) 0 1)).div_const _
    rw [mass, ← smul_eq_mul, ← setIntegral_const]
    exact setIntegral_mono (hi.1.mono_set inter_subset_left) (integrableOn_const (by finiteness))
      fun x => sub_le_iff_le_add'.mp (abs_le.mp (fibre_error hn hg (hr r h) x)).2
  · simp_rw [average_eq hg he hp]
    exact losses he hs R
