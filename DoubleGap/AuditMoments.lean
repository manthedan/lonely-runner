import DoubleGap.AuditPrefix

/-! Two scalar moment tests. Multiplying the excess prefix test by
`v/m - 1` will suffice, avoiding optimization over measures. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

def high (S : Finset ℕ) (m : ℝ) := S.filter fun v : ℕ => m < (v:ℝ)

def PrefixTest (n : ℝ) (S : Finset ℕ) (m a l T : ℝ) : Prop :=
  ∀ B ⊆ high S m, upper B (S \ B) →
    (1-a) * pSum n m B ≤ T + l*fracN n B

lemma high_sub (S : Finset ℕ) (m : ℝ) : high S m ⊆ S := Finset.filter_subset _ _

lemma high_gt {S : Finset ℕ} {m : ℝ} {v : ℕ} (hv : v ∈ high S m) : m < (v:ℝ) :=
  (Finset.mem_filter.mp hv).2

lemma high_upper (S : Finset ℕ) (m : ℝ) : upper (high S m) (S \ high S m) := by
  intro v hv u hu
  have hu' := Finset.mem_sdiff.mp hu
  have hu0 : (u:ℝ) ≤ m := le_of_not_gt fun h =>
    hu'.2 (Finset.mem_filter.mpr ⟨hu'.1,h⟩)
  exact_mod_cast (hu0.trans_lt (high_gt hv))

lemma high_compl {S B : Finset ℕ} {m : ℝ} (hs : S.Nonempty) (hme : m = avgSp S)
    (hb : B ⊆ high S m) : (S \ B).Nonempty := by
  have hc : (0:ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr hs
  rw [avgSp, eq_div_iff hc.ne'] at hme
  by_contra! h
  have hsub : S ⊆ B := Finset.sdiff_eq_empty_iff_subset.mp h
  have hlt : ∑ _u ∈ S, m < ∑ u ∈ S, (u:ℝ) :=
    Finset.sum_lt_sum_of_nonempty hs (fun _ hu => high_gt (hb (hsub hu)))
  rw [Finset.sum_const, nsmul_eq_mul] at hlt
  nlinarith only [hme,hlt]

lemma pSum_high (n : ℝ) {m : ℝ} {S : Finset ℕ} (hp : posSpeeds S) :
    pSum n m (high S m) = posP n S m := by
  rw [pSum_eq, posP]
  congr 1
  unfold high
  rw [Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro v hv
  have hv' : (0:ℝ) < v := by exact_mod_cast hp v hv
  split_ifs with h
  · exact (max_eq_left (sub_nonneg.mpr ((div_le_one hv').mpr h.le))).symm
  · exact (max_eq_right (sub_nonpos.mpr ((one_le_div hv').mpr (le_of_not_gt h)))).symm

lemma jSum_high (n : ℝ) {m : ℝ} {S : Finset ℕ} (hs : S.Nonempty) (hm : 0 < m)
    (hme : m = avgSp S) : jSum n m (high S m) = negJ n S m := by
  have hc : (0:ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr hs
  rw [avgSp, eq_div_iff hc.ne'] at hme
  have hzero : ∑ v ∈ S, ((v:ℝ)/m-1) = 0 := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, nsmul_eq_mul,
      ← hme, mul_comm m, mul_div_cancel_right₀ _ hm.ne']
    ring
  rw [jSum_eq, negJ]
  congr 1
  conv_rhs =>
    rw [← add_zero (∑ v ∈ S, max (1-(v:ℝ)/m) 0)]
    rhs
    rw [← hzero]
  rw [← Finset.sum_add_distrib]
  unfold high
  rw [Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro v _
  split_ifs with h
  · rw [max_eq_right (sub_nonpos.mpr ((one_le_div hm).mpr h.le)), zero_add]
  · rw [max_eq_left (sub_nonneg.mpr ((div_le_one hm).mpr (le_of_not_gt h)))]
    ring

lemma jSum_nonneg {n : ℝ} (hn : 0 < n) {S B : Finset ℕ} {m : ℝ} (hm : 0 < m) (hb : B ⊆ high S m) :
    0 ≤ jSum n m B := by
  rw [jSum_eq]
  apply div_nonneg _ hn.le
  exact Finset.sum_nonneg fun v hv =>
    sub_nonneg.mpr ((one_le_div hm).mpr (high_gt (hb hv)).le)

lemma prefix_tests {n m : ℝ} {V H S : Finset ℕ}
    (hn : 0 < n) (hc : fracN n V ≤ 1.02) (hp : posSpeeds V)
    (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001)
    (he : H ∪ S = V) (hu : upper H S) (hs : S.Nonempty)
    (hm : 0 < m) (hme : m = avgSp S) (hf : fast m H) :
    PrefixTest n S m (alpha n S)
      (threshold (alpha n S) (lOne (kappa m H))) (Ttwo (alpha n S) (kappa m H)) ∧
    PrefixTest n S m (alpha n S)
      (threshold (alpha n S) (lTwo (kappa m H)))
      (5*Ttwo (alpha n S) (kappa m H)-4*(2*excess n S)) := by
  have hpS : posSpeeds S := fun u hv => hp _ (he ▸ Finset.mem_union_right H hv)
  obtain ⟨hk,hk'⟩ := kappa_bounds hm hf
  have ha := fracN_nonneg hn H
  have ht := tail_two hn hc hb hsh hD he hu hs hm hme hf
  have hpre (B : Finset ℕ) (hB : B ⊆ high S m) (hup : upper B (S \ B))
      (c t : ℝ) (hl : 0 ≤ 1-kappa m H+4*c)
      (hmix : epsSum n 2 H B ≤ fracN n H * fracN n B * c + t) :
      (1-alpha n S) * pSum n m B ≤ Ttwo (alpha n S) (kappa m H)
       + threshold (alpha n S) (1-kappa m H+4*c)*fracN n B + 4*t := by
    have hsub := hB.trans (high_sub S m)
    have he' : B ∪ (S \ B) = S := Finset.union_sdiff_of_subset hsub
    have hne := high_compl hs hme hB
    exact (le_add_of_nonneg_right (mul_nonneg (mul_nonneg ha hk) (jSum_nonneg hn hm hB))).trans
      (prefix_cancel hn hc hp hb hsh hD he hu hs hm hme hf he' hup hne hl hmix)
  constructor
  · intro B hB hup
    have h' := mixed_first hb hm hf (B:=B) (fun v hv => (high_gt (hB hv)).le)
      (fun h hh v hv => hu h hh v (high_sub _ _ (hB hv)))
    simpa [lOne] using hpre B hB hup (eMix (kappa m H)) 0 (lOne_nonneg hk') (by simpa using h')
  · intro B hB hup
    have h' := mixed_second hpS hb (hB.trans (high_sub _ _)) hu
    have hh := hpre B hB hup (1/3) (Ttwo (alpha n S) (kappa m H) - 2*excess n S)
      (by linarith) (h'.trans (add_le_add le_rfl (by linarith only [ht])))
    have heq : 1-kappa m H+4*(1/3) = lTwo (kappa m H) := by unfold lTwo; ring
    rw [heq] at hh
    linarith only [hh]

lemma row_test {n : ℝ} {m : ℝ} {V S : Finset ℕ}
    (hp : posSpeeds V) (hr : rowBound n V) (hsub : S ⊆ V)
    (hs : S.Nonempty) (hme : m = avgSp S) :
    alpha n S * fracN n (high S m) + (1-alpha n S)/2 * posP n S m ≤ costC n S := by
  have hp' : posSpeeds S := fun v hv => hp _ (hsub hv)
  have h := hr S hsub hs m hme
  rw [← pSum_high n hp', pSum_eq, fracN]
  rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum] at h
  unfold high
  exact le_trans (le_of_eq (by ring)) h

/-- The part of the heaviest prefix that exceeds the threshold. -/
def active (S : Finset ℕ) (m a l : ℝ) :=
  (high S m).filter fun v : ℕ => l < (1-a)*(1-m/v)

lemma active_sub (S : Finset ℕ) (m a l : ℝ) : active S m a l ⊆ high S m :=
  Finset.filter_subset _ _

lemma active_upper {S : Finset ℕ} {m a l : ℝ} (hm : 0 < m) (ha : a ≤ 1) :
    upper (active S m a l) (S \ active S m a l) := by
  intro v hv u hu
  have hv' := Finset.mem_filter.mp hv
  have hu' := Finset.mem_sdiff.mp hu
  by_contra! h
  have h' : (v:ℝ) ≤ u := by exact_mod_cast h
  have hvp := high_gt hv'.1
  have hup : u ∈ high S m := Finset.mem_filter.mpr ⟨hu'.1,hvp.trans_le h'⟩
  have hl : m/u ≤ m/v := div_le_div_of_nonneg_left hm.le (hm.trans hvp) h'
  exact hu'.2 (Finset.mem_filter.mpr ⟨hup, hv'.2.trans_le
    (mul_le_mul_of_nonneg_left (sub_le_sub_left hl _) (sub_nonneg.mpr ha))⟩)

lemma high_excess {n : ℝ} {S : Finset ℕ} {m a l T : ℝ}
    (hn : 0 < n) (hs : S.Nonempty) (hp : posSpeeds S) (hm : 0 < m) (hme : m = avgSp S)
    (ha : a ≤ 1) (hcap : ∀ v ∈ S, (v:ℝ) ≤ 5*m/2)
    (ht : PrefixTest n S m a l T) :
    (1-a)*(negJ n S m - posP n S m) ≤ l*negJ n S m + 1.5*T := by
  let I := high S m
  let B := active S m a l
  have hh := ht B (active_sub _ _ _ _) (active_upper hm ha)
  have calcSum : ∑ v ∈ I, ((1-a)*(((v:ℝ)/m - 1) - (1-m/v) )-l*((v:ℝ)/m-1))
      ≤ 1.5 * ∑ v ∈ B, ((1-a)*(1-m/v)-l) := by
    unfold B active I
    rw [Finset.sum_filter, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro v hv
    have hv' := high_gt hv
    have hvpos : 0 < (v:ℝ) := by linarith
    have hj : 0 ≤ (v:ℝ)/m - 1 := sub_nonneg.mpr ((one_le_div hm).mpr hv'.le)
    have hj' : (v:ℝ)/m - 1 ≤ 1.5 := by
      rw [sub_le_iff_le_add, div_le_iff₀ hm]
      linarith only [hcap _ (high_sub _ _ hv)]
    have he : (v:ℝ)/m-1-(1-m/v) = (1-m/v)*((v:ℝ)/m-1) := by
      field_simp
    rw [he, ← mul_assoc, ← sub_mul]
    split_ifs with h
    · exact (mul_le_mul_of_nonneg_left hj' (sub_nonneg.mpr h.le)).trans_eq (mul_comm _ _)
    · rw [mul_zero]
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (le_of_not_gt h)) hj
  have hsum := div_le_div_of_nonneg_right calcSum hn.le
  simp only [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul] at hsum
  rw [← jSum_high n hs hm hme, ← pSum_high n hp, jSum_eq, pSum_eq]
  rw [pSum_eq, fracN] at hh
  unfold I B at *
  simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one,
    div_eq_mul_inv] at hsum hh ⊢
  nlinarith only [hsum,hh]

end LonelyRunner.DoubleGap.Audit
