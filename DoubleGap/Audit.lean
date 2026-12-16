import DoubleGap.AuditCert

/-! Closing the weighted endpoint cost and constructing the retained set. -/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace Audit

lemma cost_coefficient {k : ℝ} (hk : k ≤ 0.4) :
    1.22 + 0.075*lOne k - 2.805*(1-k) +
    0.08*(1+5.5*eTwo k+2.75*(1-k)) ≤ 0 := by
  have h := eTwo_tangent (k:=k) (by norm_num : (0:ℝ) ≤ 0.56)
  norm_num at h
  unfold lOne eMix
  linarith only [h,hk,le_max_right (0:ℝ) (k-0.172)]

lemma cost_scalar {a k s J d b : ℝ} (h : Data a k s J d b) (e : Estimates a J) :
    2*(a+s)+(1-a)/2*d-a*(1-a-J) < 0.094 := by
  have hA := h.a0
  have hB : 0 ≤ 0.08-(a+0.02) := by linarith [h.atop]
  have hC : 0 ≤ 1+5.5*eTwo k+2.75*(1-k) := by
    linarith only [h.ktop,eTwo_nonneg h.ktop]
  have hL : 0 ≤ a+threshold a (lOne k)/2 := by
    unfold threshold
    nlinarith only [hA,mul_nonneg hA (lOne_nonneg h.ktop)]
  have hcost : 2*(a+s)+(1-a)/2*d-a*(1-a-J) ≤
      a+a^2+0.15*(a+threshold a (lOne k)/2)+2.75*Ttwo a k := by
    nlinarith only [h.tail,h.first.spread,mul_le_mul_of_nonneg_left e.boundJ.le hL]
  apply hcost.trans_lt
  unfold threshold Ttwo
  nlinarith only [mul_le_mul_of_nonneg_left (cost_coefficient h.ktop) hA,
    mul_nonneg (mul_nonneg hA hB) hC]

end Audit

open Audit

theorem obtainBulk {V : Finset ℕ} {n : ℝ} (hn : 24 ≤ n)
    (hc : 1 ≤ fracN n V) (hc' : fracN n V ≤ 1.02)
    (hp : posSpeeds V) (hD : holes n V ≤ 0.000001) (hpairs : PairBounds n)
    (hsh : shellBound n V) (hrows : rowBound n V) :
    ∃ (S : Finset ℕ) (m : ℝ), Bulk n V S m := by
  obtain ⟨H,S,cut⟩ := cutoff hn hc hc' hp hpairs hsh hD
  have hsub : S ⊆ V := cut.union ▸ Finset.subset_union_right
  have hm := mean_pos (S:=S) (fun v hv => hp _ (hsub hv)) cut.ne
  have h := geometric_data (by linarith : 0 < n) hc' hp hpairs hsh hD hrows cut
  have e := estimates h
  exact ⟨S,avgSp S,hsub,cut.ne,rfl,hm,cut.cap,e.top,cost_scalar h e,e.boundJ,
    by linarith [h.atop]⟩

end LonelyRunner.DoubleGap
