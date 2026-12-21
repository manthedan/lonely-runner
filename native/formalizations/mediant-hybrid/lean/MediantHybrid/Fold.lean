module

public import MediantHybrid.Polynomial
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid

lemma swap₁ (x y z : ℝ) : numerator x y z = numerator y x z := by
  unfold numerator
  rw [add_comm x y, show x - y + z = -y + x + z by ring, show -x + y + z = y - x + z by ring]
  ring

lemma swap₂ (x y z : ℝ) : numerator x y z = numerator x z y := by
  unfold numerator
  rw [show x + y - z = x - z + y by ring, show x - y + z = x + z - y by ring,
      show -x + y + z = -x + z + y by ring, show x + y + z = x + z + y by ring]
  ring

lemma sign_div {x d : ℝ} (hd : 0 < d) : Real.sign (x / d) = Real.sign x := by
  rcases lt_trichotomy x 0 with h|h|h
  · rw [Real.sign_of_neg (div_neg_of_neg_of_pos h hd), Real.sign_of_neg h]
  · simp [h]
  · rw [Real.sign_of_pos (div_pos h hd), Real.sign_of_pos h]

lemma sorted_pos {x y z : ℝ} (hx : 0 < x) (hxy : x ≤ y) (hyz : y ≤ z)
    (hz : 2 * z < 1) : Real.sign (numerator x y z) = 1 := by
  rcases le_or_gt (x + y + z) 1 with hs|hs
  · have hy : 0 < y := by linarith
    have hz' : 0 < z := by linarith
    have e := lobe_sign hx hxy hyz hs
    simpa only [K₃, div_one, sign_div (show 0 < 3 * x * y * z by positivity),
      Real.sign_of_pos (show 0 < 1 - 2 * z by linarith)] using e
  · have eq : B (x + y + z) = B (x + y + z - 1) := by simp [B]
    unfold numerator
    rw [eq, unit_cubic (x := x + y + z - 1) (by linarith) (by linarith),
      unit_cubic (x := x + y - z) (by linarith) (by linarith),
      unit_cubic (x := x - y + z) (by linarith) (by linarith),
      unit_cubic (x := -x + y + z) (by linarith) (by linarith)]
    apply Real.sign_of_pos
    unfold cubic
    convert mul_pos (mul_pos (mul_pos (show (0 : ℝ) < 3 by norm_num)
      (show 0 < 1 - 2 * x by linarith)) (show 0 < 1 - 2 * y by linarith))
      (show 0 < 1 - 2 * z by linarith) using 1
    ring

def low (x : ℝ) : Prop := 0 < x ∧ 2 * x < 1

lemma low_pos {x y z : ℝ} (hx : low x) (hy : low y) (hz : low z) :
    Real.sign (numerator x y z) = 1 := by
  have aux {a b c : ℝ} (ha : low a) (hb : low b) (hc : low c) (h : a ≤ b) :
      Real.sign (numerator a b c) = 1 := by
    rcases le_total b c with h'|h'
    · exact sorted_pos ha.1 h h' hc.2
    rw [swap₂]
    rcases le_total a c with e|e
    · exact sorted_pos ha.1 e h' hb.2
    rw [swap₁]
    exact sorted_pos hc.1 e h hb.2
  rcases le_total x y with h|h
  · exact aux hx hy hz h
  rw [swap₁]
  exact aux hy hx hz h

lemma B_neg (x : ℝ) : B (-x) = -B x := by
  by_cases h : Int.fract x = 0
  · simp [B, Int.fract_neg_eq_zero.mpr h, h, cubic]
  rw [B, B, Int.fract_neg h]
  unfold cubic
  ring

lemma num_neg (x y z : ℝ) : numerator (-x) y z = -numerator x y z := by
  unfold numerator
  rw [neg_neg, show -x + y - z = -(x - y + z) by ring, show -x - y + z = -(x + y - z) by ring,
      B_neg, B_neg]
  ring

lemma num_fract (x y z : ℝ) : numerator (Int.fract x) y z = numerator x y z := by
  generalize he : Int.fract x = u
  have e : x = u + (⌊x⌋ : ℤ) := by rw [← he, Int.fract_add_floor]
  conv => rhs; rw [e]
  unfold numerator B
  rw [show u + ⌊x⌋ + y - z = u + y - z + ⌊x⌋ by ring, show u + ⌊x⌋ - y + z = u - y + z + ⌊x⌋ by ring,
    show -(u + ⌊x⌋) + y + z = -u + y + z - ⌊x⌋ by ring, show u + ⌊x⌋ + y + z = u + y + z + ⌊x⌋ by ring]
  simp

lemma extend (y z d : ℝ) (h : ∀ x, low x → Real.sign (numerator x y z) = d)
    (x : ℝ) : Real.sign (numerator x y z) = orientation x * d := by
  rw [← num_fract x, orientation]
  have refl (u : ℝ) : numerator (1 - u) y z = -numerator u y z := by
    rw [← num_fract, show 1 - u = -u + 1 by ring, Int.fract_add_one, num_fract, num_neg]
  split
  next e =>
    rw [e, zero_mul, Real.sign_eq_zero_iff]
    have h0 := num_neg 0 y z
    rw [neg_zero] at h0
    linarith
  next e =>
    rcases lt_trichotomy (2 * Int.fract x) 1 with t|t|t
    · rw [Real.sign_of_pos (show 0 < 1 - 2 * Int.fract x by linarith), one_mul]
      exact h _ ⟨lt_of_le_of_ne (Int.fract_nonneg x) (Ne.symm e), t⟩
    · rw [show 1 - 2 * Int.fract x = 0 by linarith, Real.sign_zero, zero_mul,
        Real.sign_eq_zero_iff]
      have u := refl (Int.fract x)
      rw [show 1 - Int.fract x = Int.fract x by linarith] at u
      linarith
    · have u := h (1 - Int.fract x) ⟨by linarith [Int.fract_lt_one x], by linarith⟩
      rw [refl, Real.sign_neg] at u
      rw [Real.sign_of_neg (show 1 - 2 * Int.fract x < 0 by linarith), ← u]
      ring

lemma folded (x y z : ℝ) :
    Real.sign (numerator x y z) = orientation x * orientation y * orientation z := by
  rw [mul_assoc]
  apply extend
  intro a ha
  rw [swap₁]
  apply extend
  intro b hb
  rw [swap₂, swap₁, ← mul_one (orientation z)]
  exact extend _ _ _ (fun c hc => low_pos hc hb ha) _
