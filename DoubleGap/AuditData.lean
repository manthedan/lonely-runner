import DoubleGap.AuditMoments

/-! Reduction of the geometric inequalities to real scalars. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

structure Test (a J d b l T : ℝ) : Prop where
  row : (1-a)*(J-d) ≤ T+l*b
  spread : (1-a)*d ≤ l*J+1.5*T

structure Data (a k s J d b : ℝ) : Prop where
  a0 : 0 ≤ a+0.02
  atop : a < 0.057
  k0 : 0 ≤ k
  ktop : k ≤ 0.4
  s0 : 0 ≤ s
  tail : s ≤ Ttwo a k
  b0 : 0 ≤ b
  btop : b ≤ 1-a
  J0 : 0 ≤ J
  row : a*b+(1-a)/2*(J-d) ≤ a+s
  first : Test a J d b (threshold a (lOne k)) (Ttwo a k)
  second : Test a J d b (threshold a (lTwo k)) (5*Ttwo a k-4*s)

lemma test_of_prefix {n m a l T : ℝ} {S : Finset ℕ} (hn : 0 < n)
    (hs : S.Nonempty) (hp : posSpeeds S) (hm : 0 < m) (hme : m = avgSp S)
    (ha : a ≤ 1) (hcap : ∀ v ∈ S, (v:ℝ) ≤ 5*m/2)
    (ht : PrefixTest n S m a l T) :
    Test a (negJ n S m) (negJ n S m-posP n S m) (fracN n (high S m)) l T := by
  constructor
  · have h := ht (high S m) (Finset.Subset.refl _) (high_upper _ _)
    rw [pSum_high n hp] at h
    simpa only [sub_sub_cancel] using h
  · exact high_excess hn hs hp hm hme ha hcap ht

theorem geometric_data {n : ℝ} {V H S : Finset ℕ}
    (hn : 0 < n) (hc : fracN n V ≤ 1.02) (hp : posSpeeds V)
    (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001)
    (hrow : rowBound n V) (cut : Cut n V H S) :
    Data (alpha n S) (kappa (avgSp S) H) (2*excess n S)
      (negJ n S (avgSp S)) (negJ n S (avgSp S)-posP n S (avgSp S))
      (fracN n (high S (avgSp S))) := by
  have hsub : S ⊆ V := cut.union ▸ Finset.subset_union_right
  have hpS : posSpeeds S := fun v hv => hp v (hsub hv)
  have hm := mean_pos hpS cut.ne
  have hrow' := row_test hp hrow hsub cut.ne (rfl : avgSp S = avgSp S)
  unfold costC at hrow'
  obtain ⟨h1,h2⟩ := prefix_tests hn hc hp hb hsh hD cut.union cut.order cut.ne hm rfl cut.tail
  obtain ⟨hk,hk'⟩ := kappa_bounds hm cut.tail
  have htop : alpha n S ≤ 1 := by linarith [cut.small]
  refine ⟨?_,cut.small,hk,hk',?_,?_,fracN_nonneg hn _,?_,?_,?_,
    test_of_prefix hn cut.ne hpS hm rfl htop cut.cap h1,
    test_of_prefix hn cut.ne hpS hm rfl htop cut.cap h2⟩
  · linarith only [hc,fracN_partition (n:=n) cut.union cut.order,fracN_nonneg hn H]
  · linarith [excess_nonneg n S]
  · have h := tail_two hn hc hb hsh hD cut.union cut.order cut.ne hm rfl cut.tail
    have h' := lossSum_nonneg hpS cut.order (s:=2) (Or.inl rfl) hb
    linarith
  · rw [alpha,sub_sub_cancel,fracN,fracN]
    apply div_le_div_of_nonneg_right _ hn.le
    exact_mod_cast Finset.card_le_card (high_sub S (avgSp S))
  · rw [← jSum_high _ cut.ne hm rfl]
    exact jSum_nonneg hn hm (S:=S) (Finset.Subset.refl _)
  · simpa only [sub_sub_cancel] using hrow'

lemma Test.mono {a J d b l l' T T' : ℝ} (ht : Test a J d b l T)
    (hb : 0 ≤ b) (hJ : 0 ≤ J) (hl : l ≤ l') (hT : T ≤ T') :
    Test a J d b l' T' := by
  exact ⟨ht.row.trans (add_le_add hT (mul_le_mul_of_nonneg_right hl hb)),
    ht.spread.trans (add_le_add (mul_le_mul_of_nonneg_right hl hJ)
      (mul_le_mul_of_nonneg_left hT (by norm_num)))⟩

lemma Test.bound {a k s J d b l T x : ℝ} (h : Data a k s J d b)
    (ht : Test a J d b l T) (hl : 0 ≤ l) (hx : 0 ≤ x) (ha : x ≤ a) :
    (2*x+l)*(1-a-l)*J ≤ 2*l*(a+s)+(5*x+1.5*l)*T := by
  have hr : x*b+(1-a)/2*(J-d) ≤ a+s :=
    (add_le_add (mul_le_mul_of_nonneg_right ha h.b0) le_rfl).trans h.row
  nlinarith only [mul_le_mul_of_nonneg_left hr hl,mul_le_mul_of_nonneg_left ht.row hx,
    mul_le_mul_of_nonneg_left ht.spread (show 0 ≤ 2*x+l by linarith)]

/-- When the retained mass exceeds one, use the row count directly. -/
lemma small_alpha {a k s J d b : ℝ} (h : Data a k s J d b) (ha : a ≤ 0) :
    J < 0.15 := by
  have h0 := h.a0
  have hT : Ttwo a k ≤ 0.040004-0.52*(a+0.02) := by
    have hE : eTwo k ≤ 1 := by unfold eTwo; linarith [sq_nonneg (clip 0.172 (5*k/2))]
    have hk : (1-k)*(1-a) ≥ 0.6 := by
      nlinarith only [h.ktop,mul_nonneg (show 0 ≤ 1-k by linarith [h.ktop])
        (neg_nonneg.mpr ha)]
    unfold Ttwo
    nlinarith only [mul_le_mul_of_nonneg_right hE (sq_nonneg (a+0.02)),
      mul_le_mul_of_nonneg_right hk h0,mul_nonpos_of_nonneg_of_nonpos h0 ha]
  have hl : threshold a (lOne k) ≤ 0.04+5*(a+0.02) := by
    have hu : lOne k ≤ 5 := by
      apply (lOne_anti h.k0).trans
      norm_num [lOne,eMix]
    unfold threshold
    nlinarith only [mul_le_mul_of_nonneg_left hu h0]
  by_contra! hbad
  have hp : 0 ≤ 1-a-(0.04+5*(a+0.02)) := by linarith
  nlinarith only [h.first.spread,h.row,h.tail,hT,
    mul_le_mul_of_nonneg_right hl h.J0,
    mul_le_mul_of_nonneg_left hbad hp, mul_nonpos_of_nonneg_of_nonpos h0 ha,
    mul_le_mul_of_nonpos_left h.btop ha]

end LonelyRunner.DoubleGap.Audit
