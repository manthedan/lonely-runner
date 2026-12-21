module

public import MediantHybrid.Period
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N g r : ℕ} {G R W : Finset ℕ}

lemma lifted_point (hg : 0 < g) (hG : G ⊆ W.image (g * ·)) (R : Finset ℕ)
    {s : ℝ} (hs : s ∈ free N W) :
    1 - ∑ r ∈ R, orbit g (hit N r) s ≤ orbit g (flag (free N (G ∪ R))) s := by
  have h (j : ℕ) : s / g + j / g ∈ free N G := by
    intro v hv
    obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp (hG hv)
    rw [show ((g * w : ℕ) : ℝ) * (s / g + j / g) = w * s + ((w * j : ℕ) : ℤ) by push_cast; field_simp,
      dist_shift]
    exact hs w hw
  have he := Finset.sum_le_sum (s := Finset.range g) fun j _ => union_bound (h j) R
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one,
    Finset.sum_comm] at he
  unfold orbit
  rw [← Finset.sum_div]
  simpa only [sub_div, div_self (show (g : ℝ) ≠ 0 by positivity)] using
    div_le_div_of_nonneg_right he (show (0 : ℝ) ≤ g by positivity)

variable {ι : Type} {S : Finset ι} {a b : ι → ℝ} {p : ℝ}

lemma arc_loss (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r)
    (hab : ∀ i ∈ S, a i ≤ b i) (he : ∑ i ∈ S, (b i - a i) = p) (hp : 0 < p)
    {c : ℝ} (hc : min ((N : ℝ) * g.gcd r / (2 * g)) ((S.card : ℝ) * g.gcd r / (p * r)) ≤ c) :
    ∑ i ∈ S, (∫ x in a i..b i, orbit g (hit N r) x) ≤ p * (2 / N) * (1 + c) := by
  have h1 := Finset.sum_le_sum (s := S) fun i hi => (two_bounds hn hg hr (hab i hi)).1
  have h2 := Finset.sum_le_sum (s := S) fun i hi => (two_bounds hn hg hr (hab i hi)).2
  rw [← Finset.sum_mul, he] at h1
  rw [← Finset.mul_sum, Finset.sum_add_distrib, he, Finset.sum_const, nsmul_eq_mul] at h2
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (add_le_add_right hc 1) (by positivity))
  rcases le_total ((N : ℝ) * g.gcd r / (2 * g)) ((S.card : ℝ) * g.gcd r / (p * r)) with h|h
  · rw [min_eq_left h]
    exact h1.trans_eq (by field_simp)
  · rw [min_eq_right h]
    exact h2.trans_eq (by field_simp)

lemma lift_bound (hn : 2 ≤ N) (hg : 0 < g) (hG : G ⊆ W.image (g * ·))
    (hr : ∀ r ∈ R, 0 < r)
    (hab : ∀ i ∈ S, a i ≤ b i) (he : ∑ i ∈ S, (b i - a i) = p) (hp : 0 < p)
    (hd : (S : Set ι).PairwiseDisjoint (fun i => Ioc (a i) (b i)))
    (hs : ∀ i ∈ S, Ioc (a i) (b i) ⊆ Ioc 0 1 ∩ free N W)
    (c : ℕ → ℝ) (hc : ∀ r ∈ R,
      min ((N : ℝ) * g.gcd r / (2 * g)) ((S.card : ℝ) * g.gcd r / (p * r)) ≤ c r) :
    p * (1 - (2 / (N : ℝ))*∑ r ∈ R, (1 + c r)) ≤ miss N (G ∪ R) := by
  let F := orbit g (flag (free N (G ∪ R)))
  have hi := orbit_int hg (flag_int (measurable_free N (G ∪ R)))
  have hu : ∑ i ∈ S, (∫ x in a i..b i, F x) ≤ miss N (G ∪ R) := by
    have hsub : (⋃ i ∈ S, Ioc (a i) (b i)) ⊆ Ioc 0 1 :=
      iUnion₂_subset fun i h => (hs i h).trans inter_subset_left
    have h := setIntegral_mono_set (hi 0 1).1
      (Filter.Eventually.of_forall (orbit_pos _ _)) (Filter.Eventually.of_forall hsub)
    rw [integral_biUnion_finset S (fun i _ => measurableSet_Ioc) hd
      (fun _ _ => (hi ..).1), ← intervalIntegral.integral_of_le zero_le_one,
      orbit_mean hg (flag_int (measurable_free ..)), flag_mass (measurable_free ..)] at h
    refine le_trans (le_of_eq ?_) h
    exact Finset.sum_congr rfl fun i hi' => intervalIntegral.integral_of_le (hab i hi')
  have hpoint (i) (h : i ∈ S) :
      b i - a i - ∑ r ∈ R, (∫ x in a i..b i, orbit g (hit N r) x) ≤
        ∫ x in a i..b i, F x := by
    have hint (r) (_ : r ∈ R) := orbit_int hg (hit_int N r) (a i) (b i)
    have e := intervalIntegral.integral_mono_on_of_le_Ioo (hab i h)
      ((intervalIntegrable_const (c := (1 : ℝ))).sub (int_sum hint)) (hi ..)
      (fun x hx => lifted_point hg hG R (s := x) (hs i h ⟨hx.1, hx.2.le⟩).2)
    rw [intervalIntegral.integral_sub intervalIntegrable_const (int_sum hint),
      intervalIntegral.integral_const, smul_eq_mul, mul_one,
      intervalIntegral.integral_finsetSum hint] at e
    exact e
  have h := Finset.sum_le_sum hpoint
  rw [Finset.sum_sub_distrib, he, Finset.sum_comm] at h
  refine le_trans ?_ (h.trans hu)
  rw [mul_sub, mul_one, ← mul_assoc, Finset.mul_sum]
  exact sub_le_sub_left (Finset.sum_le_sum fun r h => arc_loss hn hg (hr r h) hab he hp (hc r h)) _
