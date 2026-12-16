import DoubleGap.DenseGrid

/-! The portion of an expanded wing missed by its reflection in the original
interval fits into one circle ball per signed distance index. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {n : ℝ} {s v u a b g : ℕ} {t : UnitAddCircle} {z y : ℝ}

/-- A right wing meeting an original slow interval, with the reflected
point beyond its left endpoint. Left wings are obtained by negation. -/
def wingPair (n : ℝ) (s v u : ℕ) : Set UnitAddCircle :=
  {t | ∃ z y : ℝ, (z : UnitAddCircle) = v • t ∧ (y : UnitAddCircle) = u • t ∧
    rad n < z ∧ z ≤ s*rad n ∧ -(rad n) ≤ y ∧ y ≤ rad n ∧
    ((s:ℝ)-1) * v * (y + rad n) < s * (u:ℝ) * (z - rad n)}

private theorem compat_index (hz : (z : UnitAddCircle) = b • t)
    (hy : (y : UnitAddCircle) = a • t) :
    ∃ j : ℤ, (j : ℝ) = a*z - b*y := by
  have h : (((a:ℝ)*z - b*y : ℝ) : UnitAddCircle) = 0 := by
    rw [AddCircle.coe_sub, ← nsmul_eq_mul, ← nsmul_eq_mul, AddCircle.coe_nsmul,
      AddCircle.coe_nsmul, hz, hy, smul_comm a b, sub_self]
  obtain ⟨j,hj⟩ := (AddCircle.coe_eq_zero_iff 1).mp h
  exact ⟨j, by simpa only [zsmul_eq_mul, mul_one] using hj⟩

private theorem recover_position (hb : 0 < b) (hc : b.Coprime a)
    (hz : (z : UnitAddCircle) = b • t) (hy : (y : UnitAddCircle) = a • t)
    {j : ℕ} (hj : (j : ℝ) = a*z - b*y) :
    t = (((z - (b.gcdB a : ℝ)*j) / b : ℝ) : UnitAddCircle) := by
  have he := Nat.gcd_eq_gcd_ab b a
  rw [hc.gcd_eq_one, Nat.cast_one] at he
  have hr : (1:ℝ) = b*(b.gcdA a : ℝ) + a*(b.gcdB a : ℝ) := by exact_mod_cast he
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have hpos : (z - (b.gcdB a : ℝ)*j) / b = (b.gcdA a : ℝ)*z + (b.gcdB a : ℝ)*y := by
    rw [hj, div_eq_iff hb'.ne']
    linear_combination z * hr
  rw [hpos, AddCircle.coe_add, ← zsmul_eq_mul, ← zsmul_eq_mul, AddCircle.coe_zsmul,
    AddCircle.coe_zsmul, hz, hy, smul_comm (b.gcdA a) b, smul_comm (b.gcdB a) a,
    ← natCast_zsmul, ← natCast_zsmul, ← mul_smul, ← mul_smul, ← add_smul, ← he, one_smul]

private theorem position_ball (hb : 0 < b) {l r : ℝ} (hz : z ∈ Icc l r) (k : ℝ) :
    (((z-k)/b : ℝ) : UnitAddCircle) ∈
      Metric.closedBall ((((l+r)/2-k)/b : ℝ) : UnitAddCircle) ((r-l)/b/2) := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  rw [Metric.mem_closedBall, dist_eq_norm, ← AddCircle.coe_sub, ← distZ_eq_norm]
  apply le_trans (round_le _ 0)
  rw [Int.cast_zero, sub_zero, ← sub_div, abs_div, abs_of_pos hb',
    div_right_comm (r-l) (b:ℝ) 2, div_le_div_iff_of_pos_right hb', abs_le]
  constructor <;> linarith [hz.1, hz.2]

theorem q_pos (hs : s = 2 ∨ s = 3) : 0 < (s:ℝ)-1 := by
  rcases hs with rfl|rfl <;> norm_num

/-- Real-variable part of the wing estimate, in reduced coordinates. -/
private theorem reflected_width {d j : ℝ} (hs : s = 2 ∨ s = 3)
    (ha : 0 < a) (hb : 0 < b) (hd : 0 < d)
    (hz : z ≤ s*d) (hy : -d ≤ y)
    (hmiss : ((s:ℝ)-1)*b*(y+d) < s*(a:ℝ)*(z-d)) (hj : j = a*z-b*y) :
    0 < j ∧ j ≤ (s*(a:ℝ)+b)*d ∧
    s*d - ((s:ℝ)-1)*d*bump s (a*d) (j-(a*d+b*d)) ≤ z := by
  have hq := q_pos hs
  have ha' : (0:ℝ) < a := by exact_mod_cast ha
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have hl : ((s:ℝ)-1) * ((a*d+b*d)-j) < (a:ℝ)*(z-d) := by
    rw [hj]
    linarith only [hmiss]
  have hu : j - (a*d+b*d) ≤ (a:ℝ)*(z-d) := by
    rw [hj]
    linarith only [mul_le_mul_of_nonneg_left hy hb'.le]
  have hpos : 0 < j := by
    apply pos_of_mul_pos_right _ hq.le
    linarith only [hl,mul_le_mul_of_nonneg_left hz ha'.le,mul_pos hq (mul_pos hb' hd)]
  refine ⟨hpos,?_,?_⟩
  · linarith only [hu, mul_le_mul_of_nonneg_left hz ha'.le]
  have hw : (0:ℝ) < (s-1:ℝ)*d := mul_pos hq hd
  have h1 : (s*d-z)/(((s:ℝ)-1)*d) ≤ 1+(j-(a*d+b*d))/(a*d) := by
    rw [div_le_iff₀ hw]
    have he : (1+(j-(a*d+b*d))/(a*d))*(((s:ℝ)-1)*d) =
        (((s:ℝ)-1)*a*d + ((s:ℝ)-1)*(j-(a*d+b*d)))/a := by
      field_simp
    rw [he,le_div_iff₀ ha']
    linarith only [hl]
  have h2 : (s*d-z)/(((s:ℝ)-1)*d) ≤ 1-(j-(a*d+b*d))/(((s:ℝ)-1)*(a*d)) := by
    rw [div_le_iff₀ hw]
    have he : (1-(j-(a*d+b*d))/(((s:ℝ)-1)*(a*d)))*(((s:ℝ)-1)*d) =
        (((s:ℝ)-1)*a*d - (j-(a*d+b*d)))/a := by
      field_simp
    rw [he,le_div_iff₀ ha']
    linarith only [hu]
  have hh := (div_le_iff₀ hw).mp
    ((le_min h1 h2).trans (le_max_right (0:ℝ) _))
  unfold bump
  linarith only [hh]

private theorem wing_indices (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3)
    (hg : 0 < g) (ha : 0 < a) (hb : 0 < b) (hbv : b*g = v) (hau : a*g = u)
    (ht : t ∈ wingPair n s v u) :
    ∃ j ∈ Finset.range (4*v+4*u+1), ∃ z y : ℝ,
      (z : UnitAddCircle) = b • (g • t) ∧ (y : UnitAddCircle) = a • (g • t) ∧
      (j:ℝ) = a*z-b*y ∧ z ∈ Icc
        (s*rad n - ((s:ℝ)-1)*rad n*bump s (a*rad n) (j-(a*rad n+b*rad n))) (s*rad n) := by
  obtain ⟨z,y,hz,hy,_,hz',hy',_,hmiss⟩ := ht
  rw [← hbv,mul_smul] at hz
  rw [← hau,mul_smul] at hy
  rw [← hbv,← hau,Nat.cast_mul,Nat.cast_mul] at hmiss
  have hmis : ((s:ℝ)-1)*b*(y+rad n) < s*(a:ℝ)*(z-rad n) := by
    apply lt_of_mul_lt_mul_right _ (Nat.cast_nonneg g : (0:ℝ) ≤ g)
    linarith only [hmiss]
  obtain ⟨j,hj⟩ := compat_index hz hy
  obtain ⟨hjpos,hjle,hw⟩ := reflected_width hs ha hb (rad_pos hn) hz' hy' hmis hj
  have hjz : (0:ℤ) < j := by exact_mod_cast hjpos
  have hej : (j.toNat:ℝ) = j := by exact_mod_cast Int.toNat_of_nonneg hjz.le
  have hac : a ≤ u := hau ▸ Nat.le_mul_of_pos_right a hg
  have hbc : b ≤ v := hbv ▸ Nat.le_mul_of_pos_right b hg
  have hjmax : j.toNat ≤ 4*v+4*u := by
    have hr : rad n ≤ 1 := by linarith [rad_small hn]
    have hmul := mul_le_mul_of_nonneg_left hr (show (0:ℝ) ≤ s*(a:ℝ)+b by positivity)
    have h₁ : (a:ℝ) ≤ u := by exact_mod_cast hac
    have h₂ : (b:ℝ) ≤ v := by exact_mod_cast hbc
    have hjmax' : (j.toNat:ℝ) ≤ 4*v+4*u := by
      rcases hs with rfl|rfl <;> push_cast at * <;> linarith
    exact_mod_cast hjmax'
  refine ⟨j.toNat,Finset.mem_range.mpr (by omega),z,y,hz,hy,hej.trans hj,?_,hz'⟩
  simpa only [hej] using hw


private theorem wing_bound_reduced (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3)
    (hg : 0 < g) (ha : 0 < a) (hb : 0 < b) (hc : b.Coprime a)
    (hbv : b*g = v) (hau : a*g = u) :
    volume.real (wingPair n s v u) ≤ ((s:ℝ)-1)*rad n/b *
      ∑ j ∈ Finset.range (4*v+4*u+1), bump s (a*rad n) (j-(a*rad n+b*rad n)) := by
  let J := Finset.range (4*v+4*u+1)
  let D := fun j : ℕ => bump s (a*rad n) (j-(a*rad n+b*rad n))
  let R := (s:ℝ)*rad n
  let L := fun j : ℕ => R - ((s:ℝ)-1)*rad n*D j
  let B := fun j : ℕ => Metric.closedBall
      ((((L j+R)/2 - (b.gcdB a : ℝ)*j)/b : ℝ) : UnitAddCircle) ((R-L j)/b/2)
  let C := fun j : ℕ => (fun t : UnitAddCircle => g • t) ⁻¹' B j
  have hcover : wingPair n s v u ⊆ ⋃ j ∈ J, C j := by
    intro t ht
    obtain ⟨j,hj,z,y,hz,hy,he,h⟩ := wing_indices hn hs hg ha hb hbv hau ht
    apply mem_iUnion₂.mpr ⟨j,hj,?_⟩
    change g • t ∈ B j
    rw [recover_position hb hc hz hy he]
    exact position_ball hb h _
  have hvol (j) (_ : j ∈ J) :
      volume.real (C j) ≤ ((s:ℝ)-1)*rad n/b * D j := by
    have hB : MeasurableSet (B j) := Metric.isClosed_closedBall.measurableSet
    have hd := rad_pos hn
    have hq := q_pos hs
    have hD : 0 ≤ D j := le_max_left _ _
    have hr : 0 ≤ R-L j := by dsimp [L]; linarith [mul_nonneg (mul_nonneg hq.le hd.le) hD]
    unfold C
    rw [(preserving_mul hg).measureReal_preimage hB.nullMeasurableSet, Measure.real]
    dsimp only [B]
    rw [AddCircle.volume_closedBall, ENNReal.toReal_ofReal (by positivity)]
    exact (min_le_right _ _).trans_eq (by dsimp [L]; ring)
  refine (measureReal_mono hcover (measure_ne_top _ _)).trans ((measureReal_biUnion_finset_le J C).trans ?_)
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum hvol

theorem wing_pair_bound (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (hv : 0 < v) (hu : 0 < u) :
    2 * volume.real (wingPair n s v u) ≤
      ((s:ℝ)-1) * ((1+(u:ℝ)/v - shellLoss n s v u)/(2*(n:ℝ)^2)) := by
  let g := v.gcd u
  let a := u/g
  let b := v/g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hv
  have ha : 0 < a := Nat.div_pos (Nat.le_of_dvd hu (Nat.gcd_dvd_right _ _)) hg
  have hb : 0 < b := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left _ _)) hg
  have hc : b.Coprime a := Nat.coprime_div_gcd_div_gcd hg
  have hbv : b*g = v := Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)
  have hau : a*g = u := Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)
  have hs' := wing_bound_reduced hn hs hg ha hb hc hbv hau
  have ha' : (a:ℝ) = (u:ℝ)/g := Nat.cast_div_charZero (Nat.gcd_dvd_right _ _)
  have hb' : (b:ℝ) = (v:ℝ)/g := Nat.cast_div_charZero (Nat.gcd_dvd_left _ _)
  have hx : (a:ℝ)*rad n = parX n v u := by rw [ha']; rfl
  have hy : (b:ℝ)*rad n = parY n v u := by rw [hb']; rfl
  simp_rw [hx,hy] at hs'
  change volume.real _ ≤ ((s:ℝ)-1)*rad n/b * shellSum n s v u at hs'
  rw [hb'] at hs'
  apply le_trans (mul_le_mul_of_nonneg_left hs' (by norm_num : (0:ℝ) ≤ 2))
  apply le_of_eq
  unfold shellLoss parA parX parY rad
  have hn' : 0 < n := by linarith
  unfold g at *
  field_simp
  ring

end LonelyRunner.DoubleGap.Dense
