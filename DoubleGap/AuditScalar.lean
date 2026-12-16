import DoubleGap.Setup

/-! Scalar estimates for removing an upper segment of the speeds. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

def clip (d t : ℝ) : ℝ := max 0 ((t-d)/(1-d))

def eTwo (k : ℝ) : ℝ := 1 - (clip 0.172 (5*k/2))^2

def eMix (k : ℝ) : ℝ := 1 - 775/228 * max 0 (k - 0.172)

/-- Relax the removed mass to a + .02 when the retained mass is 1 - a. -/
def Ttwo (a k : ℝ) : ℝ :=
  0.040004 + 0.04*(a+0.02) + 2*eTwo k*(a+0.02)^2 - (1-k)*(a+0.02)*(1-a)

def threshold (a l : ℝ) : ℝ := 0.04 + (a+0.02)*l

def lOne (k : ℝ) : ℝ := 1-k+4*eMix k

def lTwo (k : ℝ) : ℝ := 1-k+4/3

lemma clip_nonneg (d t : ℝ) : 0 ≤ clip d t := le_max_left _ _

lemma clip_le_one {d t : ℝ} (hd : d < 1) (ht : t ≤ 1) : clip d t ≤ 1 := by
  exact max_le zero_le_one ((div_le_one (by linarith)).mpr (by linarith))

lemma clip_mono {d t u : ℝ} (hd : d < 1) (h : t ≤ u) : clip d t ≤ clip d u := by
  unfold clip
  exact max_le_max le_rfl (div_le_div_of_nonneg_right (by linarith) (by linarith))

lemma clip_sq_diff {d k l : ℝ} (hd : d < 1) (hk : k ≤ l) (hl : l ≤ 0.4) :
    (1-d) * (clip d (5*l/2)^2 - clip d (5*k/2)^2) ≤ 5*(l-k) := by
  let x := clip d (5*k/2)
  let y := clip d (5*l/2)
  have hxy : x ≤ y := clip_mono hd (by linarith)
  have hy : y ≤ 1 := clip_le_one hd (by linarith)
  have hdiff : y - x ≤ (5*(l-k)/2)/(1-d) := by
    rw [sub_le_iff_le_add]
    unfold y clip
    apply max_le
    · exact add_nonneg (div_nonneg (by linarith) (by linarith)) (clip_nonneg _ _)
    · have hx : (5*k/2-d)/(1-d) ≤ x := le_max_right _ _
      rw [← sub_le_iff_le_add']
      apply le_trans _ hx
      rw [← sub_div]
      exact div_le_div_of_nonneg_right (by linarith) (by linarith)
  have h₁ := (le_div_iff₀ (by linarith : 0 < 1-d)).mp hdiff
  have h₂ : y^2 - x^2 ≤ 2*(y-x) := by
    nlinarith only [mul_nonneg (show 0 ≤ y-x by linarith) (show 0 ≤ 2-y-x by linarith)]
  change (1-d)*(y^2-x^2) ≤ _
  nlinarith only [h₁, mul_le_mul_of_nonneg_left h₂ (show 0 ≤ 1-d by linarith)]

lemma eTwo_nonneg {k : ℝ} (hk : k ≤ 0.4) : 0 ≤ eTwo k := by
  have h := clip_le_one (by norm_num : (0.172:ℝ) < 1) (show 5*k/2 ≤ 1 by linarith)
  unfold eTwo
  nlinarith only [h,clip_nonneg 0.172 (5*k/2)]

lemma eTwo_tangent {k t : ℝ} (ht : 0 ≤ t) :
    eTwo k ≤ 1 + t^2 - 2*t*((5*k/2-0.172)/(1-0.172)) := by
  have h : (5*k/2-0.172)/(1-0.172) ≤ clip 0.172 (5*k/2) := le_max_right _ _
  unfold eTwo
  nlinarith only [sq_nonneg (clip 0.172 (5*k/2)-t),mul_le_mul_of_nonneg_left h ht]

lemma Ttwo_mono {a k l : ℝ} (ha : 0 ≤ a+0.02) (ha' : a ≤ 0.057)
    (hk : k ≤ l) (hl : l ≤ 0.4) : Ttwo a k ≤ Ttwo a l := by
  have h := clip_sq_diff (show (0.172 : ℝ) < 1 by norm_num) hk hl
  have h' : 0 ≤ (l-k)*(a+0.02)*((1-0.172)*(1-a) - 10*(a+0.02)) :=
    mul_nonneg (mul_nonneg (by linarith) ha) (by linarith)
  unfold Ttwo eTwo
  nlinarith only [h', mul_le_mul_of_nonneg_right h (sq_nonneg (a+0.02))]

lemma padded {a h k μ D : ℝ} (hh : 0 ≤ h) (hμ : μ ≤ 1.02)
    (he : h+(1-a)=μ) (hk : 0 ≤ k) (hk' : k ≤ 0.4) (hD : D ≤ 0.000001) :
    2*(μ-1)*(1+h)+4*D+2*eTwo k*h^2-(1-k)*h*(1-a) ≤ Ttwo a k := by
  have hp : h ≤ a+0.02 := by linarith
  have hs : 0 ≤ (a+0.02)-h := sub_nonneg.mpr hp
  have ht : 0 ≤ 2*(1+h)+0.04-(1-k)*(1-a) := by
    have ha : 0 ≤ 1-a ∨ 1-a < 0 := le_or_gt _ _
    rcases ha with ha | ha
    · nlinarith only [hh,hp,mul_nonneg hk ha]
    · nlinarith only [hh,mul_nonpos_of_nonneg_of_nonpos
        (show 0 ≤ 1-k by linarith) ha.le]
  unfold Ttwo
  rw [← he]
  nlinarith only [hD,mul_nonneg hs ht,
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hh hp 2) (eTwo_nonneg hk')]

lemma small_branch {a k : ℝ} (ha' : a ≤ 0.099) (hk : 0 ≤ k) (hk' : k ≤ 0.4)
    (ht : 0 ≤ Ttwo a k) : a < 0.057 := by
  by_contra! ha
  have h := eTwo_tangent (k:=k) (by norm_num : (0:ℝ) ≤ 0.85)
  norm_num at h
  have left : Ttwo 0.057 k < 0 := by unfold Ttwo; linarith only [h,hk']
  have right : Ttwo 0.099 k < 0 := by unfold Ttwo; linarith only [h,hk]
  have hco : 0 ≤ 2*eTwo k + 1-k := by linarith [eTwo_nonneg hk']
  have hm := mul_nonneg (mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr ha')) hco
  have hsum : (0.099-a)*Ttwo 0.057 k + (a-0.057)*Ttwo 0.099 k < 0 := by
    rcases ha.eq_or_lt with h0|h0
    · rw [← h0]
      linarith
    exact add_neg_of_nonpos_of_neg
      (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr ha') left.le)
      (mul_neg_of_pos_of_neg (sub_pos.mpr h0) right)
  unfold Ttwo at ht hsum
  nlinarith only [ht,hsum,hm]

lemma lOne_anti {k l : ℝ} (h : k ≤ l) : lOne l ≤ lOne k := by
  have hx : max 0 (k-0.172) ≤ max 0 (l-0.172) := max_le_max le_rfl (by linarith)
  unfold lOne eMix
  linarith

lemma lOne_nonneg {k : ℝ} (h : k ≤ 0.4) : 0 ≤ lOne k := by
  apply le_trans _ (lOne_anti h)
  norm_num [lOne,eMix]

lemma lTwo_anti {k l : ℝ} (h : k ≤ l) : lTwo l ≤ lTwo k := by
  unfold lTwo
  linarith

lemma lTwo_nonneg {k : ℝ} (h : k ≤ 0.4) : 0 ≤ lTwo k := by
  unfold lTwo
  linarith

lemma err_scale {v u : ℕ} (hv : 0 < v) (hu : 0 < u) :
    err v u = (1 - (u:ℝ)/v)^2/(4*((u:ℝ)/v)) := by
  unfold err
  have hv' : 0 < (v:ℝ) := by exact_mod_cast hv
  have hu' : 0 < (u:ℝ) := by exact_mod_cast hu
  field_simp

lemma chord {d cap z : ℝ} (hd : d < 1) (hc : 0 ≤ cap)
    (hcut : (1-d)^2 ≤ 4*cap*d) (hz : 0 < z) (hz' : z ≤ 1) :
    min cap ((1-z)^2/(4*z)) ≤ cap*(1-clip d z) := by
  unfold clip
  by_cases h : z ≤ d
  · rw [max_eq_left (div_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)),
      sub_zero, mul_one]
    exact min_le_left _ _
  · have h' : d ≤ z := le_of_not_ge h
    rw [max_eq_right (div_nonneg (by linarith) (by linarith))]
    apply le_trans (min_le_right _ _)
    have hx : (1-z)*(1-d) ≤ 4*cap*z := by
      nlinarith only [hcut,mul_nonneg (show 0 ≤ z-d by linarith)
        (show 0 ≤ 1-d+4*cap by linarith)]
    have hpos : 0 < 1-d := by linarith
    have he : 1-(z-d)/(1-d) = (1-z)/(1-d) := by
      field_simp
      ring
    rw [he]
    field_simp
    nlinarith only [mul_le_mul_of_nonneg_right hx (show 0 ≤ 1-z by linarith)]

lemma thin_chord {z t : ℝ} (hz : 0 < z) (hz' : z ≤ 0.4)
    (ht : z ≤ t) (ht' : t ≤ 1) :
    min 1 ((1-t)^2/(4*t)) ≤ 1-775/228*(z-0.172) := by
  by_cases hs : z ≤ 0.172
  · exact (min_le_left _ _).trans (by linarith)
  apply le_trans (min_le_right _ _)
  have htp : 0 < t := lt_of_lt_of_le hz ht
  calc
    _ ≤ (1-z)^2/(4*z) := by
      apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
      have htz : z*t ≤ 1 := by nlinarith
      nlinarith only [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr htz)]
    _ ≤ _ := by
      rw [div_le_iff₀ (by positivity)]
      nlinarith only [mul_nonneg (show 0 ≤ z-0.172 by linarith)
        (show 0 ≤ 0.4-z by linarith), hz']

end LonelyRunner.DoubleGap.Audit
