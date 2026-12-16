import DoubleGap.AuditCell

/-! Bisect the reciprocal mean five times, then bisect the retained
mass as needed. The rational checks run in the Lean kernel. -/

namespace LonelyRunner.DoubleGap.Audit

set_option maxRecDepth 10000 in
set_option maxHeartbeats 20000000 in
lemma cert : coverStrips 5 0 (2/5) = true := by decide +kernel

lemma estimates {a k s J d b : ℝ} (h : Data a k s J d b) : Estimates a J := by
  rcases le_total a 0 with ha|ha
  · have hj := small_alpha h ha
    exact ⟨hj,by linarith⟩
  apply coverStrips_sound cert h ha
  · norm_num
  · simpa using h.k0
  · push_cast; linarith [h.ktop]
  · norm_num

end LonelyRunner.DoubleGap.Audit
