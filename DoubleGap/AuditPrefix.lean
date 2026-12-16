import DoubleGap.AuditCutoff

/-! The internal pair sum for a retained upper segment cancels its
quadratic term in the expansion bound. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

def pSum (n : ℝ) (m : ℝ) (B : Finset ℕ) := fracN n B - denSum n m B
def jSum (n : ℝ) (m : ℝ) (B : Finset ℕ) := numSum n m B - fracN n B

lemma pSum_eq (n : ℝ) (m : ℝ) (B : Finset ℕ) :
    pSum n m B = (∑ v ∈ B, (1 - m/v)) / n := by
  simp only [pSum, fracN, denSum, Finset.sum_sub_distrib, Finset.sum_const,
    nsmul_eq_mul, mul_one, sub_div]

lemma jSum_eq (n : ℝ) (m : ℝ) (B : Finset ℕ) :
    jSum n m B = (∑ v ∈ B, ((v:ℝ)/m-1)) / n := by
  simp only [jSum, fracN, numSum, Finset.sum_sub_distrib, Finset.sum_const,
    nsmul_eq_mul, mul_one, sub_div]

lemma numSum_add (n : ℝ) (m : ℝ) {F U : Finset ℕ} (hd : Disjoint F U) :
    numSum n m (F ∪ U) = numSum n m F + numSum n m U := by
  simp only [numSum, Finset.sum_union hd, add_div]

lemma denSum_add (n : ℝ) (m : ℝ) {F U : Finset ℕ} (hd : Disjoint F U) :
    denSum n m (F ∪ U) = denSum n m F + denSum n m U := by
  simp only [denSum, Finset.sum_union hd, add_div]

lemma epsSum_add {n : ℝ} {H B : Finset ℕ} (hb : PairBounds n)
    (hpH : posSpeeds H) (hpB : posSpeeds B) (hd : Disjoint H B) :
    epsSum n 2 (H ∪ B) (H ∪ B) =
      epsSum n 2 H H + 2 * epsSum n 2 H B + epsSum n 2 B B := by
  have he : ∑ v ∈ B, ∑ h ∈ H, eps n 2 v h = ∑ h ∈ H, ∑ v ∈ B, eps n 2 h v := by
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun h hh => Finset.sum_congr rfl fun v hv =>
      hb.eps_symm 2 v h (Or.inl rfl) (hpB _ hv) (hpH _ hh)
  simp only [epsSum, Finset.sum_union hd, Finset.sum_add_distrib, he]
  ring

lemma eps_internal {n : ℝ} {m : ℝ} {B : Finset ℕ} (hm : 0 < m)
    (hp : posSpeeds B) (hb : PairBounds n) :
    2 * epsSum n 2 B B ≤ numSum n m B * denSum n m B - (fracN n B)^2 := by
  have point (v : ℕ) (hv : v ∈ B) (u : ℕ) (hu : u ∈ B) :
      4 * eps n 2 v u ≤ (v/m)*(m/u) + (m/v)*(u/m) - 2 := by
    have h := (hb.eps_le 2 v u (Or.inl rfl) (hp v hv) (hp u hu)).trans (min_le_right _ _)
    have hv' : 0 < (v:ℝ) := by exact_mod_cast hp v hv
    have hu' : 0 < (u:ℝ) := by exact_mod_cast hp u hu
    apply le_trans (mul_le_mul_of_nonneg_left h (by norm_num : (0:ℝ) ≤ 4))
    apply le_of_eq
    unfold err
    field_simp
    ring
  have hsum := Finset.sum_le_sum (s:=B) fun v hv =>
    Finset.sum_le_sum (s:=B) (point v hv)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul,
    ← Finset.mul_sum, ← Finset.sum_mul] at hsum
  unfold epsSum numSum denSum fracN
  rw [div_mul_div_comm, ← sq, div_pow]
  rw [← sub_div, ← mul_div_assoc]
  apply div_le_div_of_nonneg_right _ (sq_nonneg _)
  nlinarith only [hsum]

lemma mixed_first {n : ℝ} {m : ℝ} {H B : Finset ℕ} (hb : PairBounds n)
    (hm : 0 < m) (hf : fast m H) (hv : ∀ v ∈ B, m ≤ v) (hu : upper H B) :
    epsSum n 2 H B ≤ fracN n H * fracN n B * eMix (kappa m H) := by
  unfold epsSum
  rw [Finset.sum_comm]
  apply le_trans (div_le_div_of_nonneg_right
    (Finset.sum_le_sum (s:=B) fun v hv' => mixed_single hb hm hf (hv v hv')
      (fun h hh => hu h hh v hv')) (sq_nonneg _))
  rw [Finset.sum_const, nsmul_eq_mul, fracN, fracN]
  exact le_of_eq (by ring)

lemma mixed_second {n : ℝ} {H B S : Finset ℕ} (hp : posSpeeds S) (hb : PairBounds n)
    (hsub : B ⊆ S) (hu : upper H S) :
    epsSum n 2 H B ≤ fracN n H * fracN n B * (1/3) + lossSum n 2 H S := by
  have hh : ∑ h ∈ H, ∑ v ∈ B, eps n 2 h v ≤
      ∑ h ∈ H, ((∑ _v ∈ B, (1/3:ℝ)) + ∑ v ∈ S, shellLoss n 2 h v) := by
    apply Finset.sum_le_sum
    intro h h'
    apply le_trans (Finset.sum_le_sum (s:=B) fun v hv =>
      hb.mixed h v (hp _ (hsub hv)) (hu _ h' _ (hsub hv)))
    rw [Finset.sum_add_distrib]
    exact add_le_add le_rfl (Finset.sum_le_sum_of_subset_of_nonneg hsub
      (fun v hv _ => hb.loss 2 _ _ (Or.inl rfl) (hp _ hv) (hu _ h' _ hv)))
  apply le_trans (div_le_div_of_nonneg_right hh (sq_nonneg (n:ℝ)))
  simp only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, fracN, lossSum]
  exact le_of_eq (by ring)

lemma prefix_cancel {n : ℝ} {m c t : ℝ} {V H S B U : Finset ℕ}
    (hn : 0 < n) (hc : fracN n V ≤ 1.02) (hp : posSpeeds V)
    (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001)
    (he : H ∪ S = V) (hu : upper H S) (hs : S.Nonempty)
    (hm : 0 < m) (hme : m = avgSp S) (hf : fast m H)
    (hbU : B ∪ U = S) (hbu : upper B U) (hne : U.Nonempty)
    (hl : 0 ≤ 1-kappa m H+4*c)
    (hmix : epsSum n 2 H B ≤ fracN n H * fracN n B * c + t) :
    (1-alpha n S) * pSum n m B + fracN n H * kappa m H * jSum n m B ≤
      Ttwo (alpha n S) (kappa m H) +
      threshold (alpha n S) (1-kappa m H+4*c)*fracN n B + 4*t := by
  have subB : B ⊆ S := hbU ▸ Finset.subset_union_left
  have subU : U ⊆ S := hbU ▸ Finset.subset_union_right
  have hpH : posSpeeds H := fun v hv => hp _ (he ▸ Finset.mem_union_left _ hv)
  have hpS : posSpeeds S := fun v hv => hp _ (he ▸ Finset.mem_union_right _ hv)
  have hpB : posSpeeds B := fun v hv => hpS _ (subB hv)
  have hpU : posSpeeds U := fun v hv => hpS _ (subU hv)
  have hup : upper (H ∪ B) U := by
    intro v hv u hu'
    exact (Finset.mem_union.mp hv).elim (fun h => hu _ h _ (subU hu')) (fun h => hbu _ h _ hu')
  have he' : (H ∪ B) ∪ U = V := by rw [Finset.union_assoc, hbU, he]
  have hdis : Disjoint H B := (upper_disj hu).mono_right subB
  have hsum : fracN n S = 1-alpha n S := by simp [alpha]
  have fU : fracN n U = 1-alpha n S-fracN n B := by
    have h' := fracN_add n (upper_disj hbu)
    rw [hbU] at h'
    linarith
  have nU : numSum n m U = 1-alpha n S-numSum n m B := by
    have h' := (numSum_mean n hm hme hs).trans hsum
    have hx := numSum_add n m (upper_disj hbu)
    rw [hbU] at hx
    linarith
  have sh := shell_terms hm hsh he' hup hne
  have hnon := lossSum_nonneg hpU hup (s:=2) (Or.inl rfl) hb
  rw [epsSum_add hb hpH hpB hdis, fracN_add _ hdis, denSum_add _ _ hdis, denSum_kappa,
    fU, nU] at sh
  obtain ⟨hk,hk'⟩ := kappa_bounds hm hf
  have heq := fracN_partition (n:=n) he hu
  have hpad := padded (fracN_nonneg hn H) hc heq hk hk' hD
  have hcoef : 2*(fracN n V-1)+(1-kappa m H+4*c)*fracN n H ≤
      threshold (alpha n S) (1-kappa m H+4*c) := by
    unfold threshold
    have hmass : fracN n H ≤ alpha n S+0.02 := by linarith only [heq,hc]
    nlinarith only [hc,mul_le_mul_of_nonneg_left hmass hl]
  unfold pSum jSum
  nlinarith only [sh,hnon,excess_nonneg n U,hpad,hmix,eps_tail_two hb hm hf,
    eps_internal hm hpB hb,mul_le_mul_of_nonneg_right hcoef (fracN_nonneg hn B)]

end LonelyRunner.DoubleGap.Audit
