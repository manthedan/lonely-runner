import DoubleGap.AuditQuad

/-! Check two quadratic upper bounds on each rectangle of removed mass
and reciprocal mean. All bounds are certified for the full real rectangle. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

structure Estimates (a J : ℝ) : Prop where
  boundJ : J < 0.15
  top : a + J < 0.158

namespace Strip

def boundCheck (R : Strip) (x y f h : ℚ) : Bool :=
  let l := coeff y R.L
  let m := coeff y R.N
  (R.test x l (5*x+7*l/2) f h).negOn x y ||
    (R.test x m (25*x+15*m/2) f h).negOn x y

def areaCheck (R : Strip) (x y : ℚ) : Bool :=
  R.tail.negOn x y ||
    (R.boundCheck x y (15/100) 0 && R.boundCheck x y (158/1000) 1)

def cover (R : Strip) : ℕ → ℚ → ℚ → Bool
  | 0, x, y => R.areaCheck x y
  | i+1,x,y =>
    R.areaCheck x y || (R.cover i x ((x+y)/2) && R.cover i ((x+y)/2) y)

structure RangeOK (R : Strip) (k : ℝ) : Prop where
  lo0 : 0 ≤ (R.lo:ℝ)
  loK : (R.lo:ℝ) ≤ k
  hiK : k ≤ (R.hi:ℝ)
  hi4 : (R.hi:ℝ) ≤ 0.4

lemma thresholds {x a y l m : ℝ} (hx0 : 0 ≤ x) (hx : x ≤ a)
    (hy : a ≤ y) (hy' : y ≤ 0.057) (hl : 0 ≤ l) (hlm : l ≤ m) (hm : m ≤ 5) :
    0 ≤ threshold y m ∧ threshold a l ≤ threshold y m ∧
      0 ≤ (2*x+threshold y m)*(1-a-threshold y m) := by
  have hm0 := hl.trans hlm
  have hy0 : 0 ≤ y+0.02 := by linarith
  have h1 : 0 ≤ threshold y m := by
    unfold threshold
    exact add_nonneg (by norm_num) (mul_nonneg hy0 hm0)
  refine ⟨h1,?_,mul_nonneg (by linarith) ?_⟩
  · unfold threshold
    exact add_le_add le_rfl (mul_le_mul (by linarith) hlm hl hy0)
  · unfold threshold
    nlinarith only [hy,hy',mul_le_mul_of_nonneg_left hm hy0]

lemma boundCheck_sound {R : Strip} {x y f h : ℚ} {a k s J d b : ℝ}
    (hr : R.RangeOK k) (hc : R.boundCheck x y f h = true)
    (hx0 : 0 ≤ (x:ℝ)) (hx : (x:ℝ) ≤ a) (hy : a ≤ (y:ℝ)) (hy' : (y:ℝ) ≤ 0.057)
    (ht : Data a k s J d b) : J < (f:ℝ)-h*a := by
  by_contra! hbad
  have hT := Ttwo_mono ht.a0 ht.atop.le hr.hiK hr.hi4
  simp only [boundCheck,Bool.or_eq_true] at hc
  rcases hc with h1|h2
  · have hu := Quad.negOn_sound h1 hx hy
    rw [test_val] at hu
    push_cast at hu
    rw [cast_coeff,cast_L] at hu
    obtain ⟨hl,hl',hf⟩ := thresholds hx0 hx hy hy' (lOne_nonneg ht.ktop)
      (lOne_anti hr.loK) ((lOne_anti hr.lo0).trans (by norm_num [lOne,eMix]))
    have hh := Test.bound ht (ht.first.mono ht.b0 ht.J0 hl' hT) hl hx0 hx
    have hm := mul_le_mul_of_nonneg_left hbad hf
    nlinarith only [hu,hh,hm,mul_le_mul_of_nonneg_left (ht.tail.trans hT) hl]
  · have hu := Quad.negOn_sound h2 hx hy
    rw [test_val] at hu
    push_cast at hu
    rw [cast_coeff,cast_N] at hu
    obtain ⟨hl,hl',hf⟩ := thresholds hx0 hx hy hy' (lTwo_nonneg ht.ktop)
      (lTwo_anti hr.loK) ((lTwo_anti hr.lo0).trans (by norm_num [lTwo]))
    have hT' : 5*Ttwo a k-4*s ≤ 5*Ttwo a R.hi-4*s := by linarith
    have hh := Test.bound ht (ht.second.mono ht.b0 ht.J0 hl' hT') hl hx0 hx
    have hm := mul_le_mul_of_nonneg_left hbad hf
    nlinarith only [hu,hh,hm,mul_nonneg hx0 ht.s0,mul_nonneg hl ht.s0]

lemma areaCheck_sound {R : Strip} {x y : ℚ} {a k s J d b : ℝ}
    (hr : R.RangeOK k) (hc : R.areaCheck x y = true)
    (hx0 : 0 ≤ (x:ℝ)) (hx : (x:ℝ) ≤ a) (hy : a ≤ (y:ℝ)) (hy' : (y:ℝ) ≤ 0.057)
    (ht : Data a k s J d b) : Estimates a J := by
  simp only [areaCheck,Bool.or_eq_true,Bool.and_eq_true] at hc
  rcases hc with h | ⟨h1,h2⟩
  · have hu := Quad.negOn_sound h hx hy
    rw [tail_val] at hu
    have hT := Ttwo_mono ht.a0 ht.atop.le hr.hiK hr.hi4
    exact False.elim ((not_lt.mpr ((ht.s0.trans ht.tail).trans hT)) hu)
  have j1 := boundCheck_sound hr h1 hx0 hx hy hy' ht
  have j2 := boundCheck_sound hr h2 hx0 hx hy hy' ht
  push_cast at j1 j2
  exact ⟨by linarith,by linarith⟩

lemma cover_sound {R : Strip} {x y : ℚ} {a k s J d b : ℝ} {i : ℕ}
    (hr : R.RangeOK k) (hc : R.cover i x y = true)
    (hx0 : 0 ≤ (x:ℝ)) (hx : (x:ℝ) ≤ a) (hy : a ≤ (y:ℝ)) (hy' : (y:ℝ) ≤ 0.057)
    (ht : Data a k s J d b) : Estimates a J := by
  induction i generalizing x y with
  | zero => exact areaCheck_sound hr hc hx0 hx hy hy' ht
  | succ i ih =>
    simp only [cover,Bool.or_eq_true,Bool.and_eq_true] at hc
    rcases hc with h | ⟨h1,h2⟩
    · exact areaCheck_sound hr h hx0 hx hy hy' ht
    rcases le_total a (((x+y)/2:ℚ):ℝ) with hl | hu
    · apply ih h1 hx0 hx hl
      push_cast
      linarith
    · apply ih h2 _ hu hy hy'
      push_cast
      linarith

end Strip

def coverStrips : ℕ → ℚ → ℚ → Bool
  | 0, k, K => (Strip.mk k K).cover 7 0 (57/1000)
  | i+1,k,K => coverStrips i k ((k+K)/2) && coverStrips i ((k+K)/2) K

lemma coverStrips_sound {k K : ℚ} {a u s J d b : ℝ} {i : ℕ}
    (hcheck : coverStrips i k K = true) (h : Data a u s J d b) (ha : 0 ≤ a)
    (h0 : 0 ≤ (k:ℝ)) (h1 : (k:ℝ) ≤ u) (h2 : u ≤ (K:ℝ)) (h3 : (K:ℝ) ≤ 0.4) :
    Estimates a J := by
  induction i generalizing k K with
  | zero =>
    have hr : (Strip.mk k K).RangeOK u := ⟨h0,h1,h2,h3⟩
    apply Strip.cover_sound hr (i:=7) (x:=0) (y:=57/1000) hcheck _ _ _ _ h
    · norm_num
    · simpa using ha
    · push_cast; linarith [h.atop]
    · norm_num
  | succ i ih =>
    rw [coverStrips, Bool.and_eq_true] at hcheck
    rcases le_total u (((k+K)/2:ℚ):ℝ) with hl | hu
    · apply ih hcheck.1 h0 h1 hl
      push_cast
      linarith
    · apply ih hcheck.2 _ hu h2 h3
      push_cast
      linarith

end LonelyRunner.DoubleGap.Audit
