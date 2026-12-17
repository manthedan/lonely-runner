import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Truncated factorial moments for the conditioning step in the polynomial height argument.

All probabilities and all third moments in this file are unnormalized.
The tests use a degree-three polynomial nonnegative on the indicated
integer support. The analytic sources of the moment constraints are separate.
-/

noncomputable section
namespace Endpoint

/-- Positivity of a vector of four factorial moments on cubics nonnegative
on the integers at or above the support threshold. -/
def Moments (lo : ℕ) (mass first second third : ℝ) : Prop :=
  ∀ a b c d : ℝ,
    (∀ k : ℕ, lo ≤ k →
      0 ≤ a + b*k + c*k*(k-1) + d*k*(k-1)*(k-2)) →
    0 ≤ a*mass + b*first + c*second + d*third

/-- Integrating (k-1)(k-r)^2 on the covering event. -/
theorem square_lb {p u t : ℝ} (M : Moments 1 p (p*u) (p*u^2) t) (r : ℝ) :
    0 ≤ t + (2-2*r)*p*u^2 + r^2*p*(u-1) := by
  have ht := M (-r^2) (r^2) (2-2*r) 1 (by
    intro k hk
    have h : (1 : ℝ) ≤ k := by exact_mod_cast hk
    linarith only [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg ((k : ℝ)-r))])
  linarith only [ht]

/-- Integrating k(k-2)(k-3) on the complement. This uses integrality. -/
theorem off_lb {p m y : ℝ} (M : Moments 0 (1-p) ((1-p)*m) ((1-p)*m^2) y) :
    (1-p)*(2*m^2-2*m) ≤ y := by
  have ht := M 0 2 (-2) 1 (by
    intro k _
    have hk : 0 ≤ ((k : ℝ)-2)*(k-3) := by
      by_cases h : k ≤ 2
      · have h' : (k : ℝ) ≤ 2 := by exact_mod_cast h
        exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
      · have h' : (3 : ℝ) ≤ k := by exact_mod_cast (show 3 ≤ k by omega)
        exact mul_nonneg (by linarith) (by linarith)
    linarith only [mul_nonneg (Nat.cast_nonneg (α := ℝ) k) hk])
  linarith only [ht]

def cost (m : ℝ) : ℝ := m^3 - 2*m^2 + 2*m

lemma cost_mono {m u : ℝ} (hle : m ≤ u) : cost m ≤ cost u := by
  have h : 0 ≤ 3*(u+m-4/3)^2 + (u-m)^2 + 8/3 := by positivity
  unfold cost
  linarith only [mul_nonneg (sub_nonneg.mpr hle) h]

lemma mean_gt_one {p u t : ℝ} (hp : 0 < p)
    (M : Moments 1 p (p*u) (p*u^2) t) : 1 < u := by
  have hu : 1 ≤ u := by
    have h := M (-1) 1 0 0 (by
      intro k hk
      have h : (1 : ℝ) ≤ k := by exact_mod_cast hk
      linarith)
    apply le_of_mul_le_mul_left _ hp
    linarith
  refine lt_of_le_of_ne hu ?_
  intro he
  subst u
  let r := (t+2*p+1)/(2*p)
  have h : r*(2*p) = t+2*p+1 := div_mul_cancel₀ _ (by positivity)
  linarith only [square_lb M r,h]

/-- Eliminating the free center r in the square test without any estimate
on a third moment conditioned on the covering event alone. -/
lemma on_lb {p u t : ℝ} (hu : 1 < u)
    (M : Moments 1 p (p*u) (p*u^2) t) :
    p*(2-u)*u^2 ≤ (u-1)*(t-p*u^3) := by
  have h := mul_nonneg (sub_nonneg.mpr hu.le) (square_lb M (u^2/(u-1)))
  have h' : u-1 ≠ 0 := by linarith
  have hs : (u-1)*(t+(2-2*(u^2/(u-1)))*p*u^2+(u^2/(u-1))^2*p*(u-1)) =
      (u-1)*(t-p*u^3)-p*(2-u)*u^2 := by field_simp; ring
  exact sub_nonneg.mp (hs ▸ h)


/-- Let p be the probability of the covering event F, u the aggregate mean
on F, and m the external mean. The third moments t and y are respectively
the aggregate third moment on F and the external one off F, each multiplied
by the mass of its event. The last inequality combines the mixed upper
bounds on F with the global external upper bound. -/
theorem conditioning {p m u t y : ℝ}
    (hp : 0 < p) (hp1 : p ≤ 1) (hu2 : u ≤ 2) (hmu : m ≤ u)
    (hbudget : u-1 ≤ p)
    (onF : Moments 1 p (p*u) (p*u^2) t)
    (offF : Moments 0 (1-p) ((1-p)*m) ((1-p)*m^2) y)
    (glob : t+y ≤ m^3+p*(u^3-m^3)) :
    u = 2 ∧ p = 1 ∧ t = 8 ∧ y = 0 := by
  have hu := mean_gt_one hp onF
  have hlo := on_lb hu onF
  have hcost : 0 ≤ cost u := by
    simpa [cost] using cost_mono (m := 0) (u := u) (by linarith)
  have hhi : t-p*u^3 ≤ (1-p)*cost u := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (cost_mono hmu) (by linarith : 0 ≤ 1-p))
    unfold cost
    linarith only [glob,off_lb offF]
  have hbudget' : (u-1)*(1-p) ≤ p*(2-u) := by linarith
  have hfinal : p*(2-u)*u^2 ≤ p*(2-u)*cost u := calc
    _ ≤ (u-1)*(t-p*u^3) := hlo
    _ ≤ (u-1)*((1-p)*cost u) := mul_le_mul_of_nonneg_left hhi (by linarith)
    _ = (u-1)*(1-p)*cost u := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right hbudget' hcost
  have hu' : u = 2 := by
    by_contra hne
    have hut := lt_of_le_of_ne hu2 hne
    have ht : 0 < u*(u-1)*(2-u) := by
      exact mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)
    have hlt : cost u < u^2 := by unfold cost; linarith only [ht]
    have hpos : 0 < p*(2-u) := mul_pos hp (by linarith)
    exact (not_lt_of_ge hfinal) (mul_lt_mul_of_pos_left hlt hpos)
  have hp' : p = 1 := by linarith
  subst u p
  have hy := off_lb offF
  have ht : t = 8 := by linarith only [hlo,glob,hy]
  exact ⟨rfl,rfl,ht,by linarith only [ht,glob,hy]⟩

/-- At the endpoint the positive test has integral zero. On the allowed
integer support its zero set consists of exactly one and four. -/
theorem endpoint_support (k : ℕ) (hk : 1 ≤ k) :
    0 ≤ ((k : ℝ)-1)*(k-4)^2 ∧
       ((((k : ℝ)-1)*(k-4)^2 = 0) ↔ k = 1 ∨ k = 4) := by
  have h : (1 : ℝ) ≤ k := by exact_mod_cast hk
  refine ⟨mul_nonneg (sub_nonneg.mpr h) (sq_nonneg _), ?_⟩
  rw [mul_eq_zero, sq_eq_zero_iff, sub_eq_zero, sub_eq_zero]
  norm_cast

end Endpoint


#print axioms Endpoint.conditioning
#print axioms Endpoint.endpoint_support
