module

public import MediantHybrid.Average
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N g r m : ℕ} {a b : ℝ}

lemma window_add (N L : ℕ) (x : ℝ) :
    (window N L (x + 1)).card = (window N L x).card := by
  unfold window
  rw [show x + 1 - L / (N : ℝ) = x - L / N + 1 by ring, show x + 1 + L / (N : ℝ) = x + L / N + 1 by ring,
    Int.floor_add_one, Int.ceil_add_one, Int.card_Ioo, Int.card_Ioo]
  omega

lemma short_period (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) :
    Function.Periodic (orbit g (hit N r)) (1 / ((r / g.gcd r : ℕ) : ℝ)) := by
  intro x
  obtain ⟨hd, hl, hu, eg, er⟩ := factors hg hr
  have e1 : (g.gcd r : ℝ) * ((g / g.gcd r : ℕ) : ℝ) = g := by exact_mod_cast eg
  have e2 : (g.gcd r : ℝ) * ((r / g.gcd r : ℕ) : ℝ) = r := by exact_mod_cast er
  have e : ((g / g.gcd r : ℕ) : ℝ) * (r * ((x + 1 / ((r / g.gcd r : ℕ) : ℝ)) / g)) =
      ((g / g.gcd r : ℕ) : ℝ) * (r * (x / g)) + 1 := by
    have h : ((g / g.gcd r : ℕ) : ℝ) * r = g * ((r / g.gcd r : ℕ) : ℝ) := by
      rw [← e2, ← e1]
      ring
    field_simp
    nlinarith
  change fibre N g r _ = fibre N g r _
  rw [exact_fibre hn hg hr, exact_fibre hn hg hr, e, window_add]

lemma period_bound {f : ℝ → ℝ} {u : ℕ} (hu : 0 < u) (h : Function.Periodic f (1 / (u : ℝ)))
    (hi : ∀ x y, IntervalIntegrable f volume x y) (hp : ∀ x, 0 ≤ f x)
    (he : (∫ x in (0 : ℝ)..1, f x) = 2 / N) (hab : a ≤ b) :
    (∫ x in a..b, f x) ≤ (2 / (N : ℝ)) * (b - a + 1 / u) := by
  have e := h.intervalIntegral_add_zsmul_eq (u : ℤ) 0 hi
  simp only [zsmul_eq_mul, Int.cast_natCast, zero_add, mul_one_div,
    div_self (show (u : ℝ) ≠ 0 by positivity), he] at e
  have hu' : (0 : ℝ) < u := by positivity
  let n := ⌈(b - a) * u⌉₊
  have h1 : (b - a) * u ≤ (n : ℝ) := Nat.le_ceil _
  have h2 : (n : ℝ) < (b - a) * u + 1 := Nat.ceil_lt_add_one (mul_nonneg (by linarith) hu'.le)
  have h3 : b ≤ a + (n : ℤ) • (1 / (u : ℝ)) := by
    rw [zsmul_eq_mul, Int.cast_natCast, mul_one_div, ← sub_le_iff_le_add', le_div_iff₀ hu']
    exact h1
  refine (intervalIntegral.integral_mono_interval le_rfl hab h3
    (Filter.Eventually.of_forall hp) (hi ..)).trans ?_
  rw [h.intervalIntegral_add_zsmul_eq _ _ hi, h.intervalIntegral_add_eq a 0, zero_add,
    zsmul_eq_mul, Int.cast_natCast, eq_div_iff_mul_eq (by positivity : (u : ℝ) ≠ 0) |>.mpr
      (show (∫ x in (0 : ℝ)..1 / u, f x) * u = 2 / N by rw [mul_comm, ← e])]
  rw [show (n : ℝ) * (2 / N / u) = 2 / N * (n / u) by ring]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [div_le_iff₀ hu', add_mul, div_mul_cancel₀ _ hu'.ne']
  exact h2.le

lemma orbit_pos (g : ℕ) (E : Set ℝ) (s : ℝ) : 0 ≤ orbit g (flag E) s :=
  div_nonneg (Finset.sum_nonneg fun _ _ => flag_nonneg ..) (by positivity)

lemma two_bounds (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) (hab : a ≤ b) :
    (∫ x in a..b, orbit g (hit N r) x) ≤ (b - a) * (2 / (N : ℝ) + g.gcd r / (g : ℝ)) ∧
    (∫ x in a..b, orbit g (hit N r) x) ≤ (2 / (N : ℝ)) * (b - a + g.gcd r / (r : ℝ)) := by
  have hi := orbit_int hg (hit_int N r)
  constructor
  · rw [← smul_eq_mul, ← intervalIntegral.integral_const]
    apply intervalIntegral.integral_mono_on hab (hi ..) intervalIntegrable_const
    intro x _
    exact sub_le_iff_le_add'.mp (abs_le.mp (fibre_error hn hg hr (x / g))).2
  · obtain ⟨_, _, hu, _, er⟩ := factors hg hr
    have e : (g.gcd r : ℝ) * ((r / g.gcd r : ℕ) : ℝ) = r := by exact_mod_cast er
    rw [show (g.gcd r : ℝ) / r = 1 / ((r / g.gcd r : ℕ) : ℝ) by
      rw [div_eq_div_iff (by positivity) (by positivity), e, one_mul]]
    exact period_bound hu (short_period hn hg hr) hi (orbit_pos _ _)
      ((orbit_mean hg (hit_int N r)).trans (hit_mean hn hr)) hab
