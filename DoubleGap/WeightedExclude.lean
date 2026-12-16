import DoubleGap.WeightedSum
import DoubleGap.ArithDivisor

/-! The high branch for the proportion of even speeds is impossible. -/
noncomputable section
namespace LonelyRunner.DoubleGap.CommonShift

variable {n m : ℝ} {V S : Finset ℕ} {p h : ℕ}

private theorem weighted_scalar {a t l r : ℝ}
    (ha : 0.45 ≤ a) (ha' : a ≤ 0.625)
    (ht : 0 ≤ t) (ht' : t ≤ a) (htl : a-t+l ≤ 0.178)
    (hl : 0 ≤ l) (hl' : l ≤ 0.15) (hr : r ≤ 0.15) :
    (t-l)*(2*a-t+1.48*l) + 0.30*r*t + 0.21*l*r + 0.020002 < t-l := by
  have hcoeff : 1-2*a+t-1.48*l ≥ 0.75-a := by linarith
  have hprod : (a-0.178)*(0.75-a) ≤ (t-l)*(1-2*a+t-1.48*l) :=
    mul_le_mul (by linarith) hcoeff (by linarith) (by linarith)
  have hr' := mul_le_mul_of_nonneg_right hr ht
  have hrl := mul_le_mul_of_nonneg_left hr hl
  nlinarith only [ha,ha',ht',hl',hprod,hr',hrl,mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr ha')]

private theorem bulk_bounds (hn : 0 < n) (hc : fracN n V ≤ 1.02)
    (hb : Bulk n V S m) {W : Finset ℕ} (hw : W ⊆ V) :
    let U := W ∩ S
    0 ≤ fracN n U ∧ fracN n U ≤ fracN n W ∧
      fracN n W - fracN n U + loSum n m U ≤ 0.178 ∧
      0 ≤ loSum n m U ∧ loSum n m U ≤ 0.15 ∧ hiSum n m U ≤ 0.15 := by
  let U := W ∩ S
  have hsub : U ⊆ S := Finset.inter_subset_right
  have hwu : U ⊆ W := Finset.inter_subset_left
  have h0 : 0 ≤ fracN n U := by unfold fracN; positivity
  have h1 : fracN n U ≤ fracN n W :=
    div_le_div_of_nonneg_right (Nat.cast_le.mpr (Finset.card_le_card hwu)) hn.le
  have h2 : fracN n W + fracN n S ≤ fracN n V + fracN n U := by
    have hle := Finset.card_le_card (Finset.union_subset hw hb.sub)
    have hh : W.card + S.card ≤ V.card + U.card := by
      rw [← Finset.card_union_add_card_inter]
      exact Nat.add_le_add_right hle _
    unfold fracN
    rw [← add_div,← add_div]
    exact div_le_div_of_nonneg_right (by exact_mod_cast hh) hn.le
  have h3 : loSum n m U ≤ negJ n S m :=
    div_le_div_of_nonneg_right (Finset.sum_le_sum_of_subset_of_nonneg hsub
      (fun _ _ _ => le_max_right _ _)) hn.le
  have h4 : hiSum n m U ≤ hiSum n m S :=
    div_le_div_of_nonneg_right (Finset.sum_le_sum_of_subset_of_nonneg hsub
      (fun _ _ _ => le_max_right _ _)) hn.le
  rw [high_eq hn hb.pos hb.ne hb.mean] at h4
  have ht := hb.total
  unfold alpha at ht
  refine ⟨h0,h1,?_,?_,h3.trans hb.j.le,h4.trans hb.j.le⟩
  · change fracN n W - fracN n U + loSum n m U ≤ _
    linarith only [h2,h3,ht,hc]
  · exact div_nonneg (Finset.sum_nonneg fun _ _ => le_max_right _ _) hn.le

theorem exclude_middle (hn : 1 ≤ n) (hc : fracN n V ≤ 1.02)
    (hv : posSpeeds V) (hb : Bulk n V S m) (hD : holes n V ≤ 0.000001)
    (hsh : ShiftBound n) (hp : p.Prime) (hh : 0 < h)
    (ha : 0.45 ≤ fracN n (exc (p^h) V)) (ha' : fracN n (exc (p^h) V) ≤ 0.625) :
    False := by
  let W := exc (p^h) V
  let U := W ∩ S
  have h0 : 0 < n := by linarith
  have hm := hb.pos
  have hwu : U ⊆ W := Finset.inter_subset_left
  have hvs : W ⊆ V := Finset.filter_subset _ _
  have hps : posSpeeds U := fun x h => hv x (hvs (hwu h))
  have hw (x) (_ : x ∈ U) : 0 ≤ wt m x ∧ wt m x ≤ 1 :=
    ⟨le_min zero_le_one (by positivity),min_le_left _ _⟩
  have hc' (x) (hx : x ∈ U) := hb.cap x (Finset.mem_inter.mp hx).2
  have hp2 : (2:ℝ) ≤ p := by exact_mod_cast hp.two_le
  have hr : 1/((p:ℝ)-1) ≤ 1 := by rw [div_le_iff₀ (by linarith)]; linarith
  obtain ⟨z,hz,hup⟩ := choose_shift (V:=U) (W:=W) (f:=wt m) (g:=fun _ => 1) hsh hp hh
    (fun x hx => ⟨hps x hx, (Finset.mem_filter.mp (hwu hx)).2, (hw x hx).1⟩)
    (fun x hx => ⟨hv x (hvs hx),(Finset.mem_filter.mp hx).2,zero_le_one⟩)
    (fun x y => min 1 (err x y)) (fun _ _ => min_le_min_right _ hr)
  rw [WX_one] at hup
  have hlo := lower_shift hn hv hwu hw hz
  rw [excess_formula hn hv,mass_lo] at hlo
  have hbds := hup.trans (upper_cost h0 hm hwu hps hc')
  rw [mass_lo] at hbds
  obtain ⟨ht,ht',htl,hl,hl',hr'⟩ := bulk_bounds h0 hc hb hvs
  have bad := weighted_scalar ha ha' ht ht' htl hl hl' hr'
  unfold U W at *
  linarith only [hc,hD,hlo,hbds,bad]

end LonelyRunner.DoubleGap.CommonShift
