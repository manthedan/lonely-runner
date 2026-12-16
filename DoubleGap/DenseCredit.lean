import DoubleGap.DenseIndex

/-! A common endpoint inequality for both widths of the symmetric tent. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {n : ℝ} {v u : ℕ} {S : Finset ℕ} {k T : ℝ} {w : ℕ → ℝ}

def endpointMass (n : ℝ) (w : ℕ → ℝ) (i : Label) : ℝ :=
  w i.1 * radius (rad n) i

def credit (n : ℝ) (k : ℝ) (w : ℕ → ℝ) (i j : Label) : ℝ :=
  (endpointMass n w i + endpointMass n w j) *
    tent k (parA n i.1 j.1) (indexN i j)

def allowance (n : ℝ) (k : ℝ) (w : ℕ → ℝ) (v u : ℕ) : ℝ :=
  w v * (1 + (u:ℝ)/v) * discount k (parA n v u) / (2*(n:ℝ)^2)

private theorem tent_edge {x r e k : ℝ} (hr : 0 < r) (hk : 0 ≤ k)
    (he : 0 ≤ e) (he' : e ≤ r) :
    e ≤ k * |x - r| + e * max 0 (1 - k * |x/r - 1|) := by
  have h := mul_le_mul_of_nonneg_left (le_max_right (0:ℝ) (1 - k * |x/r - 1|)) he
  have hh : r * (k * |x/r - 1|) = k * |x-r| := by
    rw [show x/r - 1 = (x-r)/r by field_simp, abs_div, abs_of_pos hr]
    field_simp
  have hem := mul_le_mul_of_nonneg_right he' (show 0 ≤ k * |x/r - 1| by positivity)
  linarith only [h,hh,hem]

private theorem mass_range (hn : 24 ≤ n) (hp : posSpeeds S)
    (hw : ∀ v ∈ S, 0 ≤ w v ∧ w v ≤ 1) {i : Label} (hi : i ∈ labels T S) :
    0 ≤ endpointMass n w i ∧ endpointMass n w i ≤ radius (rad n) i := by
  have hr := radius_pos hp (rad_pos hn) hi
  have h := hw i.1 (mem_labels.mp hi).1
  exact ⟨mul_nonneg h.1 hr.le, mul_le_of_le_one_left hr.le h.2⟩

private theorem credit_edge (hn : 24 ≤ n) (hp : posSpeeds S)
    (hw : ∀ v ∈ S, 0 ≤ w v ∧ w v ≤ 1) (hk : 0 ≤ k) {i j : Label}
    (hi : i ∈ labels T S) (hj : j ∈ labels T S) :
    endpointMass n w i + endpointMass n w j ≤
      k * |stepDist i j - (radius (rad n) i + radius (rad n) j)| + credit n k w i j := by
  have hr := add_pos (radius_pos hp (rad_pos hn) hi) (radius_pos hp (rad_pos hn) hj)
  have hi' := mass_range hn hp hw hi
  have hj' := mass_range hn hp hw hj
  unfold credit tent
  rw [step_ratio hn (hp _ (mem_labels.mp hi).1) (hp _ (mem_labels.mp hj).1)
    (center_mem hp hi) (center_mem hp hj)]
  exact tent_edge hr hk (add_nonneg hi'.1 hj'.1) (add_le_add hi'.2 hj'.2)

private theorem credits_total (T : ℝ) (hn : 24 ≤ n) (hp : posSpeeds S)
    (hne : S.Nonempty) (hT : (T : UnitAddCircle) ∈ safeCircle S (rad n))
    (hw : ∀ v ∈ S, 0 ≤ w v ∧ w v ≤ 1) (hk : 1 ≤ k) :
    2 * (∑ i ∈ labels T S, endpointMass n w i) ≤
      k * (1 + (∑ i ∈ labels T S, (rightEnd (rad n) i - leftEnd (rad n) i)) -
        2 * volume.real (segs (labels T S) (leftEnd (rad n)) (rightEnd (rad n)))) +
      ∑ i ∈ labels T S, ∑ j ∈ labels T S, credit n k w i j := by
  have hn' : 0 ≤ k := by linarith
  apply endpoint_bound _ (labels_ne T hp hne) hk
  · intro i hi
    unfold leftEnd rightEnd
    linarith only [radius_pos hp (rad_pos hn) hi]
  · intro i hi
    unfold leftEnd rightEnd
    linarith only [(mass_range hn hp hw hi).2]
  · intro i hi j hj
    exact mul_nonneg (add_nonneg (mass_range hn hp hw hi).1 (mass_range hn hp hw hj).1)
      (le_max_left _ _)
  · intro i hi j hj hl hr
    have hlt : center i < center j := by
      unfold leftEnd at hl
      unfold rightEnd at hr
      linarith only [hl,hr]
    have h := credit_edge hn hp hw hn' hi hj
    rw [step_of_lt hlt] at h
    rw [show leftEnd (rad n) j - rightEnd (rad n) i =
        center j - center i - (radius (rad n) i + radius (rad n) j) by
      unfold leftEnd rightEnd; ring]
    exact h
  · intro i hi j hj hl hr
    have hle : center j ≤ center i := by
      unfold leftEnd at hl
      unfold rightEnd at hr
      linarith only [hl,hr]
    have h := credit_edge hn hp hw hn' hi hj
    rw [step_of_le (hp _ (mem_labels.mp hj).1) hle] at h
    have hnonneg : 0 ≤ leftEnd (rad n) j + 1 - rightEnd (rad n) i := by
      linarith only [(grid_inside hp (rad_pos hn) hT hi).2,(grid_inside hp (rad_pos hn) hT hj).1]
    rw [show center j + 1 - center i - (radius (rad n) i + radius (rad n) j) =
        leftEnd (rad n) j + 1 - rightEnd (rad n) i by unfold leftEnd rightEnd; ring,
      abs_of_nonneg hnonneg] at h
    exact h

theorem parA_symm (n : ℝ) (v u : ℕ) : parA n v u = parA n u v := by
  unfold parA parX parY
  rw [Nat.gcd_comm u v, add_comm]

theorem allowance_eq (hn : 24 ≤ n) (hv : 0 < v) (hu : 0 < u) (k : ℝ) (w : ℕ → ℝ) :
    (w v * (rad n/v) + w u * (rad n/u)) *
      ((v.gcd u : ℝ) * (parA n v u * discount k (parA n v u))) =
      (allowance n k w v u + allowance n k w u v)/2 := by
  have hg : 0 < v.gcd u := Nat.gcd_pos_of_pos_left _ hv
  have hn' : 0 < n := by linarith
  unfold allowance
  rw [parA_symm n u v]
  generalize discount k (parA n v u) = Δ
  unfold parA parX parY rad
  field_simp
  ring

private theorem credits_pair (T : ℝ) (hn : 24 ≤ n) (hv : 0 < v) (hu : 0 < u)
    (ht : TentBound) (hk : k = 1 ∨ k = 2) (hwv : 0 ≤ w v) (hwu : 0 ≤ w u) :
    (∑ x ∈ marks T v, ∑ y ∈ marks T u, credit n k w ⟨v,x⟩ ⟨u,y⟩) ≤
      (allowance n k w v u + allowance n k w u v)/2 := by
  have hd := rad_pos hn
  rw [← allowance_eq hn hv hu]
  dsimp only [credit,endpointMass,radius]
  simp_rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left (grid_tent T hn hv hu ht hk) (by positivity)

private theorem credits_upper (T : ℝ) (hn : 24 ≤ n) (hp : posSpeeds S)
    (ht : TentBound) (hk : k = 1 ∨ k = 2) (hw : ∀ v ∈ S, 0 ≤ w v ∧ w v ≤ 1) :
    (∑ i ∈ labels T S, ∑ j ∈ labels T S, credit n k w i j) ≤
      ∑ v ∈ S, ∑ u ∈ S, allowance n k w v u := by
  calc
    _ ≤ ∑ v ∈ S, ∑ u ∈ S, (allowance n k w v u + allowance n k w u v)/2 := by
      unfold labels
      rw [Finset.sum_sigma]
      apply Finset.sum_le_sum
      intro v hv
      simp_rw [Finset.sum_sigma]
      rw [Finset.sum_comm]
      exact Finset.sum_le_sum fun u hu =>
        credits_pair T hn (hp v hv) (hp u hu) ht hk (hw v hv).1 (hw u hu).1
    _ = _ := by
      simp_rw [← Finset.sum_div,Finset.sum_add_distrib]
      rw [Finset.sum_comm (s := S) (t := S) (f := fun v u => allowance n k w u v)]
      ring

private theorem mass_total (T : ℝ) (hn : 24 ≤ n) (hp : posSpeeds S) (w : ℕ → ℝ) :
    2 * (∑ i ∈ labels T S, endpointMass n w i) = ∑ v ∈ S, w v/n := by
  unfold labels
  rw [Finset.sum_sigma, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro v hv
  have hv' := hp v hv
  have hn' : 0 < n := by linarith
  dsimp only [endpointMass,radius,rad]
  rw [Finset.sum_const, marks_card,nsmul_eq_mul]
  field_simp

private theorem length_total (T : ℝ) (hn : 24 ≤ n) (hp : posSpeeds S) :
    (∑ i ∈ labels T S, (rightEnd (rad n) i - leftEnd (rad n) i)) = fracN n S := by
  calc
    _ = 2 * (∑ i ∈ labels T S, endpointMass n (fun _ => 1) i) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      unfold rightEnd leftEnd endpointMass
      ring
    _ = _ := by rw [mass_total T hn hp, ← Finset.sum_div]; simp [fracN]

/-- The same inequality can be used with either the broad or narrow tent. -/
theorem weighted_credit (hn : 24 ≤ n) (hp : posSpeeds S)
    (he : S.Nonempty) (hT : (T : UnitAddCircle) ∈ safeCircle S (rad n))
    (ht : TentBound) (hk : k = 1 ∨ k = 2) (hw : ∀ v ∈ S, 0 ≤ w v ∧ w v ≤ 1) :
    (∑ v ∈ S, w v/n) ≤ k * costC n S +
      ∑ v ∈ S, ∑ u ∈ S, allowance n k w v u := by
  have h := credits_total T hn hp he hT hw (show 1 ≤ k by rcases hk with rfl|rfl <;> norm_num)
  rw [mass_total T hn hp, length_total T hn hp, vol_segs hp (rad_pos hn) hT,
    vol_covered_rad hn hp] at h
  have hh := credits_upper T hn hp ht hk hw
  unfold costC alpha
  linear_combination h + hh

end LonelyRunner.DoubleGap.Dense
