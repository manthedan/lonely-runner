import DoubleGap.Scale
import DoubleGap.Tents

/-! Restrict to multiples of the common divisor, and divide it out. -/

noncomputable section
namespace LonelyRunner.DoubleGap

theorem weight_nonneg {m : ℝ} (hm : 0 < m) (x : ℕ) : 0 ≤ wt m x :=
  le_min zero_le_one (div_nonneg (by positivity) hm.le)

theorem weight_le_one (m : ℝ) (x : ℕ) : wt m x ≤ 1 := min_le_left _ _

theorem weight_split (m : ℝ) (x : ℕ) : wt m x = 1-max (1-(x:ℝ)/m) 0 := by
  unfold wt
  rcases le_total ((x:ℝ)/m) 1 with h|h
  · rw [min_eq_right h, max_eq_left (by linarith)]; ring
  · rw [min_eq_left h, max_eq_right (by linarith), sub_zero]

theorem weight_sum (m : ℝ) (S : Finset ℕ) :
    (∑ v ∈ S, wt m v) = S.card - (∑ v ∈ S, max (1-(v:ℝ)/m) 0) := by
  simp_rw [weight_split]
  rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one]

theorem mass_cap {n : ℝ} {M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T) :
    mass n M T ≤ 1.02 := by
  unfold mass
  rw [div_le_iff₀ (by positivity : (0:ℝ) < n)]
  refine le_trans (Finset.sum_le_sum fun x (_ : x ∈ T) => weight_le_one M x) ?_
  rw [Finset.sum_const, nsmul_eq_mul, mul_one]
  exact_mod_cast hb.card

theorem cost_sub {n : ℝ} {m : ℝ} (hm : 0 < m) {S W : Finset ℕ} (hs : W ⊆ S) :
    pairCost n W m ≤ pairCost n S m := by
  unfold pairCost
  apply div_le_div_of_nonneg_right _ (sq_nonneg _)
  have hpos (x y : ℕ) := mul_nonneg (mul_nonneg (weight_nonneg hm x) (weight_nonneg hm y))
    (gap_nonneg (parA n x y))
  exact le_trans (Finset.sum_le_sum fun x _ =>
    Finset.sum_le_sum_of_subset_of_nonneg hs fun y _ _ => hpos x y)
    (Finset.sum_le_sum_of_subset_of_nonneg hs fun x _ _ => Finset.sum_nonneg fun y _ => hpos x y)

theorem parA_div {n : ℝ} {g v u : ℕ} (hg : 0 < g) (hv : g ∣ v) (hu : g ∣ u) :
    parA n (v/g) (u/g) = parA n v u := by
  obtain ⟨x,rfl⟩ := hv
  obtain ⟨y,rfl⟩ := hu
  rw [Nat.mul_div_cancel_left _ hg, Nat.mul_div_cancel_left _ hg]
  unfold parA parX parY
  rw [Nat.gcd_mul_left]
  push_cast
  rw [mul_div_mul_left _ _ (show (g:ℝ) ≠ 0 by positivity), mul_div_mul_left _ _ (show (g:ℝ) ≠ 0 by positivity)]

theorem obtainBudget {n : ℝ} {G : ℕ} {m : ℝ} {V S : Finset ℕ} (hn : 0 < n) (hc : fracN n V ≤ 1.02)
    (hp : posSpeeds V) (hb : Bulk n V S m) (hpair : pairCost n S m ≤ costK n S m)
    (hG : Common n V G) : ∃ (M : ℝ) (T : Finset ℕ), Budget n M T := by
  let W := S.filter (fun v => G ∣ v)
  let T := W.image (fun v => v/G)
  let M := m / G
  have hg := hG.pos
  have hm := hb.pos
  have hG' : (0:ℝ) < G := by exact_mod_cast hg
  have hW : W ⊆ S := Finset.filter_subset _ _
  have hd : ∀ v ∈ W, G ∣ v := fun _ h => (Finset.mem_filter.mp h).2
  have hV : W ⊆ V := hW.trans hb.sub
  have hInj : Set.InjOn (fun v => v/G) W := by
    intro x hx y hy he
    exact (Nat.div_mul_cancel (hd x hx)).symm.trans
      ((congrArg (· * G) he).trans (Nat.div_mul_cancel (hd y hy)))
  have hDiv (v : ℕ) (hv : v ∈ W) : (((v/G:ℕ):ℝ) / M) = (v:ℝ) / m := by
    rw [Nat.cast_div (hd v hv) hG'.ne']
    unfold M; field_simp
  have hwt (v : ℕ) (hv : v ∈ W) : wt M (v/G) = wt m v := by unfold wt; rw [hDiv v hv]
  refine ⟨M,T,by unfold M; positivity, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨v,hv,rfl⟩ := Finset.mem_image.mp hx
    exact Nat.div_pos (Nat.le_of_dvd (hp v (hV hv)) (hd v hv)) hg
  · exact le_trans (Nat.cast_le.mpr (Finset.card_image_le.trans (Finset.card_le_card hV)))
      ((div_le_iff₀ hn).mp hc)
  · intro x hx
    obtain ⟨v,hv,rfl⟩ := Finset.mem_image.mp hx
    rw [Nat.cast_div (hd v hv) hG'.ne']
    unfold M; field_simp
    linarith [hb.cap v (hW hv)]
  · unfold mass T
    rw [Finset.sum_image hInj, Finset.sum_congr rfl hwt]
    have hsum : (∑ v ∈ S \ W, wt m v) ≤ 0.042*(n:ℝ) := by
      refine le_trans (Finset.sum_le_sum fun v (_ : v ∈ S \ W) => weight_le_one m v) ?_
      rw [Finset.sum_const, nsmul_eq_mul, mul_one]
      apply le_trans _ hG.few
      apply Nat.cast_le.mpr
      apply Finset.card_le_card
      intro v hv
      obtain ⟨hs,hw⟩ := Finset.mem_sdiff.mp hv
      exact Finset.mem_filter.mpr ⟨hb.sub hs, fun h => hw (Finset.mem_filter.mpr ⟨hs,h⟩)⟩
    have hall := Finset.sum_sdiff (f := wt m) hW
    rw [weight_sum m S] at hall
    have htot := hb.total
    unfold alpha fracN negJ at htot
    field_simp at htot ⊢
    simp_rw [show ∀ v : ℕ, (m - (v:ℝ))/m = 1-v/m by intro v; field_simp] at htot
    change (n:ℝ)*0.8 ≤ ∑ x ∈ W, wt m x
    linarith
  · refine le_trans ?_ ((cost_sub (n := n) hm hW).trans (hpair.trans hb.cost.le))
    unfold pairCost T
    rw [Finset.sum_image hInj]
    apply le_of_eq
    congr 1
    refine Finset.sum_congr rfl fun v hv => ?_
    rw [Finset.sum_image hInj]
    refine Finset.sum_congr rfl fun u hu => ?_
    rw [hwt v hv, hwt u hu, parA_div hg (hd v hv) (hd u hu)]
  · refine le_trans ?_ hb.j.le
    unfold negJ T
    rw [Finset.sum_image hInj]
    apply div_le_div_of_nonneg_right _ (by positivity)
    apply le_trans _ (Finset.sum_le_sum_of_subset_of_nonneg hW fun v _ _ => le_max_right _ _)
    apply Finset.sum_le_sum
    intro v hv; rw [hDiv v hv]
  · intro p hp
    refine le_trans ?_ (hG.sparse p hp)
    apply Nat.cast_le.mpr
    apply le_trans _ (Finset.card_image_le (f := fun v => v/G))
    apply Finset.card_le_card
    intro x hx
    obtain ⟨hx,hp⟩ := Finset.mem_filter.mp hx
    obtain ⟨v,hv,rfl⟩ := Finset.mem_image.mp hx
    refine Finset.mem_image.mpr ⟨v, Finset.mem_filter.mpr ⟨hV hv, ?_⟩, rfl⟩
    rw [mul_comm]
    exact (Nat.dvd_div_iff_mul_dvd (hd v hv)).mp hp

end LonelyRunner.DoubleGap
