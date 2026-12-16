import DoubleGap.AuditData

/-! A rational sign test for quadratics on a real interval. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

structure Quad where
  c : ℚ
  b : ℚ
  t : ℚ

namespace Quad

def val (p : Quad) (x : ℝ) : ℝ := p.c + p.b*x + p.t*x^2

def atQ (p : Quad) (x : ℚ) : ℚ := p.c + p.b*x + p.t*x^2

def scale (p : Quad) (q : ℚ) : Quad := ⟨q*p.c,q*p.b,q*p.t⟩

def add (p r : Quad) : Quad := ⟨p.c+r.c,p.b+r.b,p.t+r.t⟩

lemma val_scale (p : Quad) (q : ℚ) (x : ℝ) :
    (p.scale q).val x = (q:ℝ)*p.val x := by
  simp only [scale, val, Rat.cast_mul]
  ring

lemma val_add (p r : Quad) (x : ℝ) : (p.add r).val x = p.val x + r.val x := by
  simp only [add, val, Rat.cast_add]
  ring

lemma cast_at (p : Quad) (x : ℚ) : (p.atQ x : ℝ) = p.val x := by
  unfold atQ val
  push_cast
  rfl

/-- The three Bernstein coefficients have strictly negative sign. -/
def negOn (p : Quad) (x y : ℚ) : Bool :=
  decide (p.atQ x < 0) && decide (p.atQ y < 0) &&
    decide (4*p.atQ ((x+y)/2) < p.atQ x + p.atQ y)

lemma negOn_sound {p : Quad} {x y : ℚ} {a : ℝ} (hc : p.negOn x y = true)
    (hx : (x:ℝ) ≤ a) (hy : a ≤ (y:ℝ)) : p.val a < 0 := by
  simp only [negOn, Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨h1,h2⟩,h3⟩ := hc
  have hX : p.val x < 0 := by rw [← cast_at]; exact_mod_cast h1
  have hY : p.val y < 0 := by rw [← cast_at]; exact_mod_cast h2
  have hM : 4*(p.atQ ((x+y)/2) : ℝ) < (p.atQ x : ℝ) + (p.atQ y : ℝ) := by
    exact_mod_cast h3
  rw [cast_at, cast_at, cast_at] at hM
  push_cast at hM
  rcases hx.eq_or_lt with he | hx'
  · exact he ▸ hX
  have hid : ((y:ℝ)-x)^2 * p.val a =
      ((y:ℝ)-a)^2 * p.val x + (a-x)^2 * p.val y +
      (a-x)*((y:ℝ)-a) * (4*p.val (((x:ℝ)+y)/2) - (p.val x + p.val y)) := by
    unfold val
    ring
  have hterm1 := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg ((y:ℝ)-a)) hX.le
  have hterm2 := mul_neg_of_pos_of_neg (sq_pos_of_pos (sub_pos.mpr hx')) hY
  have hterm3 := mul_nonpos_of_nonneg_of_nonpos
    (mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)) (sub_nonpos.mpr hM.le)
  by_contra! hbad
  have hz := mul_nonneg (sq_nonneg ((y:ℝ)-x)) hbad
  rw [hid] at hz
  exact (not_lt.mpr hz) (add_neg_of_neg_of_nonpos (add_neg_of_nonpos_of_neg hterm1 hterm2) hterm3)

end Quad

/-- The two endpoint parameters of a strip in the reciprocal-mean variable. -/
structure Strip where
  lo : ℚ
  hi : ℚ

namespace Strip

def markQ (R : Strip) (d : ℚ) := max 0 ((5*R.hi/2-d)/(1-d))

def u (R : Strip) := 1-R.hi + 2*(1-(R.markQ (172/1000))^2)
def L (R : Strip) := 1-R.lo+4*(1-775/228*max 0 (R.lo-172/1000))
def N (R : Strip) := 1-R.lo+4/3

lemma cast_mark (R : Strip) (d : ℚ) :
    (R.markQ d : ℝ) = clip d (5*(R.hi:ℝ)/2) := by
  unfold markQ clip
  push_cast
  rfl

lemma cast_L (R : Strip) : (R.L : ℝ) = lOne R.lo := by
  unfold L lOne eMix
  push_cast
  norm_num

lemma cast_N (R : Strip) : (R.N : ℝ) = lTwo R.lo := by
  unfold N lTwo
  push_cast
  rfl

lemma cast_u (R : Strip) : (R.u : ℝ) = 1 - R.hi + 2*eTwo R.hi := by
  unfold u eTwo
  push_cast
  rw [cast_mark]
  norm_num

def tail (R : Strip) : Quad :=
  let b := (102*R.hi-98)/100
  ⟨40004/1000000+b/50+R.u/2500,b+R.u/25,R.u⟩

lemma tail_val (R : Strip) (a : ℝ) : R.tail.val a = Ttwo a R.hi := by
  unfold tail Quad.val Ttwo
  push_cast
  rw [cast_u]
  ring

def coeff (y l : ℚ) := 4/100 + (y+2/100)*l

lemma cast_coeff (y l : ℚ) : (coeff y l : ℝ) = threshold y l := by
  unfold coeff threshold
  push_cast
  ring

def test (R : Strip) (x l D f h : ℚ) : Quad :=
  (R.tail.scale D).add
    ⟨-(2*x+l)*(1-l)*f,2*l+(2*x+l)*(f+(1-l)*h),-(2*x+l)*h⟩

lemma test_val (R : Strip) (x l D f h : ℚ) (a : ℝ) :
    (R.test x l D f h).val a = 2*(l:ℝ)*a +
      D*Ttwo a R.hi - (2*(x:ℝ)+l)*(1-a-l)*(f-h*a) := by
  rw [test,Quad.val_add,Quad.val_scale,tail_val]
  unfold Quad.val
  push_cast
  ring

end Strip

end LonelyRunner.DoubleGap.Audit
