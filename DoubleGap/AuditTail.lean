import DoubleGap.AuditScalar

/-! Bounds for an upper segment exceeding five halves times the retained mean. -/

noncomputable section
namespace LonelyRunner.DoubleGap.Audit

def numSum (n : ℝ) (m : ℝ) (U : Finset ℕ) : ℝ :=
  (∑ v ∈ U, (v:ℝ) / m) / n

def denSum (n : ℝ) (m : ℝ) (U : Finset ℕ) : ℝ :=
  (∑ v ∈ U, m / (v:ℝ)) / n

def lossSum (n : ℝ) (s : ℕ) (F U : Finset ℕ) : ℝ :=
  (∑ v ∈ F, ∑ u ∈ U, shellLoss n s v u) / (n:ℝ)^2

def epsSum (n : ℝ) (s : ℕ) (F U : Finset ℕ) : ℝ :=
  (∑ v ∈ F, ∑ u ∈ U, eps n s v u) / (n:ℝ)^2

def kappa (m : ℝ) (H : Finset ℕ) : ℝ := (∑ h ∈ H, m / (h:ℝ)) / H.card

def fast (m : ℝ) (H : Finset ℕ) : Prop := ∀ h ∈ H, 5*m/2 < (h:ℝ)

lemma upper_disj {F U : Finset ℕ} (hu : upper F U) : Disjoint F U := by
  exact Finset.disjoint_left.mpr fun v hv hv' => (lt_irrefl _) (hu v hv v hv')

lemma fracN_nonneg {n : ℝ} (hn : 0 < n) (F : Finset ℕ) : 0 ≤ fracN n F := by
  unfold fracN
  positivity

lemma fracN_add (n : ℝ) {F U : Finset ℕ} (hd : Disjoint F U) :
    fracN n (F ∪ U) = fracN n F + fracN n U := by
  rw [fracN, Finset.card_union_of_disjoint hd, Nat.cast_add, add_div]
  rfl

lemma fracN_partition {n : ℝ} {V F U : Finset ℕ}
    (he : F ∪ U = V) (hu : upper F U) :
    fracN n F + (1-alpha n U) = fracN n V := by
  rw [alpha, sub_sub_cancel, ← fracN_add n (upper_disj hu), he]

lemma numSum_mean (n : ℝ) {m : ℝ} {U : Finset ℕ} (hm : 0 < m)
    (hme : m = avgSp U) (hne : U.Nonempty) : numSum n m U = fracN n U := by
  have hc : 0 < (U.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr hne
  rw [avgSp, eq_div_iff hc.ne'] at hme
  rw [numSum, ← Finset.sum_div, ← hme, fracN, mul_comm m, mul_div_cancel_right₀ _ hm.ne']

lemma sum_kappa (m : ℝ) (H : Finset ℕ) :
    ∑ h ∈ H, m / (h:ℝ) = H.card * kappa m H := by
  rcases H.eq_empty_or_nonempty with he | he
  · simp [he]
  have hc : 0 < (H.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr he
  rw [kappa, mul_div_cancel₀ _ hc.ne']

lemma denSum_kappa (n : ℝ) (m : ℝ) (H : Finset ℕ) :
    denSum n m H = fracN n H * kappa m H := by
  rw [denSum, sum_kappa, fracN]
  ring

lemma kappa_bounds {m : ℝ} {H : Finset ℕ} (hm : 0 < m) (hf : fast m H) :
    0 ≤ kappa m H ∧ kappa m H ≤ 0.4 := by
  constructor
  · unfold kappa
    positivity
  rcases H.eq_empty_or_nonempty with he | he
  · norm_num [he, kappa]
  have hc : 0 < (H.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr he
  rw [kappa, div_le_iff₀ hc, mul_comm]
  calc
    _ ≤ ∑ _h ∈ H, (0.4:ℝ) := by
      apply Finset.sum_le_sum
      intro h hh
      have hh' := hf h hh
      rw [div_le_iff₀ (show 0 < (h:ℝ) by linarith)]
      linarith
    _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]

lemma shell_terms {n m : ℝ} {V F U : Finset ℕ}
    (hm : 0 < m) (h : shellBound n V)
    (he : F ∪ U = V) (hu : upper F U) (hne : U.Nonempty) :
    fracN n F * fracN n U - denSum n m F * numSum n m U + lossSum n 2 F U ≤
      2*(fracN n V-1)*(1+fracN n F)+4*holes n V-2*excess n U +
      2*epsSum n 2 F F := by
  have hid : (∑ v ∈ F, ∑ u ∈ U, (1 - (u:ℝ)/v + shellLoss n 2 v u)) / (n:ℝ)^2 =
      fracN n F * fracN n U - denSum n m F * numSum n m U + lossSum n 2 F U := by
    have hprod : ∑ v ∈ F, ∑ u ∈ U, (u:ℝ)/v =
        (∑ v ∈ F, m/(v:ℝ)) * ∑ u ∈ U, (u:ℝ)/m := by
      rw [Finset.sum_mul_sum]
      apply Finset.sum_congr rfl
      intro v _
      apply Finset.sum_congr rfl
      intro u _
      rw [div_mul_div_comm, mul_comm (v:ℝ), mul_div_mul_left _ _ hm.ne']
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const,
      nsmul_eq_mul, mul_one, hprod, fracN, numSum, denSum, lossSum]
    ring
  have hh := h F U he hu hne
  rw [hid] at hh
  unfold epsSum
  simpa only [mul_div_assoc] using hh

lemma lossSum_nonneg {n : ℝ} {s : ℕ} {F U : Finset ℕ} (hp : posSpeeds U) (hu : upper F U)
    (hs : s = 2 ∨ s = 3) (hb : PairBounds n) : 0 ≤ lossSum n s F U := by
  apply div_nonneg _ (sq_nonneg _)
  exact Finset.sum_nonneg fun v hv => Finset.sum_nonneg fun u h =>
    hb.loss s v u hs (hp u h) (hu v hv u h)

private def mark (d m : ℝ) (v : ℕ) := clip d (5/2 * (m/(v:ℝ)))

private lemma mark_range {d m : ℝ} (hm : 0 < m) (hd : d < 1) {v : ℕ}
    (hv : 5*m/2 < (v:ℝ)) : 0 ≤ mark d m v ∧ mark d m v ≤ 1 := by
  refine ⟨clip_nonneg _ _, clip_le_one hd ?_⟩
  rw [← mul_div_assoc, div_le_one (show 0 < (v:ℝ) by linarith)]
  linarith

private lemma mark_eps {n : ℝ} {s : ℕ} {d m cap : ℝ} (hb : PairBounds n)
    (hs : s = 2 ∨ s = 3) (hm : 0 < m) (hd : d < 1) (hc : 0 ≤ cap)
    (hcap : cap = 1/((s:ℝ)-1)) (hcut : (1-d)^2 ≤ 4*cap*d)
    {v u : ℕ} (hv : 5*m/2 < (v:ℝ)) (hu : 5*m/2 < (u:ℝ)) (hle : u ≤ v) :
    eps n s v u ≤ cap*(1-mark d m v * mark d m u) := by
  have hvp : 0 < (v:ℝ) := by linarith
  have hup : 0 < (u:ℝ) := by linarith
  have hvn : 0 < v := by exact_mod_cast hvp
  have hun : 0 < u := by exact_mod_cast hup
  have h1 := hb.eps_le s v u hs hvn hun
  rw [← hcap, err_scale hvn hun] at h1
  have hz : (u:ℝ)/v ≤ 1 := (div_le_one hvp).mpr (by exact_mod_cast hle)
  apply (h1.trans (chord hd hc hcut (by positivity) hz)).trans
  apply mul_le_mul_of_nonneg_left _ hc
  apply sub_le_sub_left
  apply le_trans (mul_le_of_le_one_right (mark_range hm hd hv).1 (mark_range hm hd hu).2)
  apply clip_mono hd
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right (by linarith) hvp.le

private lemma mark_sum {m d : ℝ} (H : Finset ℕ) (_hd : d < 1) :
    H.card * clip d (5*kappa m H/2) ≤ ∑ v ∈ H, mark d m v := by
  rw [clip, mul_max_of_nonneg _ _ (Nat.cast_nonneg _), mul_zero]
  apply max_le (Finset.sum_nonneg fun v _ => clip_nonneg _ _)
  calc
    _ = ∑ v ∈ H, (5/2*(m/(v:ℝ))-d)/(1-d) := by
      rw [← Finset.sum_div, Finset.sum_sub_distrib, ← Finset.mul_sum, sum_kappa,
        Finset.sum_const, nsmul_eq_mul]
      ring
    _ ≤ _ := Finset.sum_le_sum fun v _ => le_max_right _ _

lemma eps_tail {n : ℝ} {s : ℕ} {d m cap : ℝ} {H : Finset ℕ} (hb : PairBounds n)
    (hs : s = 2 ∨ s = 3) (hm : 0 < m) (hf : fast m H)
    (hd : d < 1) (hc : 0 ≤ cap) (hcap : cap = 1/((s:ℝ)-1)) (hcut : (1-d)^2 ≤ 4*cap*d) :
    epsSum n s H H ≤ cap*(1-(clip d (5*kappa m H/2))^2)*(fracN n H)^2 := by
  have he : ∑ v ∈ H, ∑ u ∈ H, eps n s v u ≤
      ∑ v ∈ H, ∑ u ∈ H, cap*(1-mark d m v*mark d m u) := by
    apply Finset.sum_le_sum
    intro v hv
    apply Finset.sum_le_sum
    intro u hu
    rcases le_total u v with huv | hvu
    · exact mark_eps hb hs hm hd hc hcap hcut (hf _ hv) (hf _ hu) huv
    · have hvp : 0 < (v:ℝ) := by linarith [hf _ hv]
      have hup : 0 < (u:ℝ) := by linarith [hf _ hu]
      rw [hb.eps_symm s v u hs (by exact_mod_cast hvp) (by exact_mod_cast hup),
        mul_comm (mark d m v)]
      exact mark_eps hb hs hm hd hc hcap hcut (hf _ hu) (hf _ hv) hvu
  have hs' := pow_le_pow_left₀
    (mul_nonneg (Nat.cast_nonneg _) (clip_nonneg d (5*kappa m H/2))) (mark_sum H hd) 2
  have hre : ∑ v ∈ H, ∑ u ∈ H, cap*(1-mark d m v*mark d m u) =
      cap*((H.card:ℝ)^2-(∑ v ∈ H, mark d m v)^2) := by
    simp only [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul,
      mul_one, ← Finset.sum_mul]
    ring
  rw [hre] at he
  apply le_trans (div_le_div_of_nonneg_right
    (he.trans (mul_le_mul_of_nonneg_left (sub_le_sub_left hs' _) hc)) (sq_nonneg (n:ℝ)))
  unfold fracN
  rw [div_pow]
  exact le_of_eq (by ring)


lemma excess_nonneg (n : ℝ) (S : Finset ℕ) : 0 ≤ excess n S := by
  exact MeasureTheory.integral_nonneg fun _ => Nat.cast_nonneg _

lemma eps_tail_two {n : ℝ} {m : ℝ} {H : Finset ℕ} (hb : PairBounds n)
    (hm : 0 < m) (hf : fast m H) :
    epsSum n 2 H H ≤ eTwo (kappa m H) * (fracN n H)^2 := by
  have h := eps_tail (d:=0.172) (cap:=1) hb (s:=2) (Or.inl rfl) hm hf
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  simpa only [one_mul,eTwo] using h

lemma tail_two {n m : ℝ} {V H S : Finset ℕ} (hn : 0 < n) (hc : fracN n V ≤ 1.02)
    (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001)
    (he : H ∪ S = V) (hu : upper H S) (hs : S.Nonempty)
    (hm : 0 < m) (hme : m = avgSp S) (hf : fast m H) :
    2 * excess n S + lossSum n 2 H S ≤ Ttwo (alpha n S) (kappa m H) := by
  have h := shell_terms hm hsh he hu hs
  rw [numSum_mean n hm hme hs, denSum_kappa,
    show fracN n S = 1-alpha n S by simp [alpha]] at h
  obtain ⟨hk,hk'⟩ := kappa_bounds hm hf
  have hpad := padded (fracN_nonneg hn H) hc (fracN_partition he hu) hk hk' hD
  nlinarith only [h,hpad,eps_tail_two hb hm hf]

lemma tail_small {n m : ℝ} {V H S : Finset ℕ} (hn : 0 < n) (hc : fracN n V ≤ 1.02)
    (hp : posSpeeds V) (hb : PairBounds n) (hsh : shellBound n V) (hD : holes n V ≤ 0.000001)
    (he : H ∪ S = V) (hu : upper H S) (hs : S.Nonempty)
    (hm : 0 < m) (hme : m = avgSp S) (hf : fast m H) (ha : alpha n S ≤ 0.099) :
    alpha n S < 0.057 := by
  have hp' : posSpeeds S := fun v hv => hp _ (he ▸ Finset.mem_union_right H hv)
  have h := tail_two hn hc hb hsh hD he hu hs hm hme hf
  exact small_branch ha (kappa_bounds hm hf).1 (kappa_bounds hm hf).2
    ((add_nonneg (by linarith [excess_nonneg n S])
      (lossSum_nonneg hp' hu (Or.inl rfl) hb)).trans h)

lemma mixed_single {n : ℝ} {m : ℝ} {H : Finset ℕ} {v : ℕ}
    (hb : PairBounds n) (hm : 0 < m) (hf : fast m H)
    (hv : m ≤ v) (hu : ∀ h ∈ H, v < h) :
    ∑ h ∈ H, eps n 2 h v ≤ H.card * eMix (kappa m H) := by
  have hvn : 0 < v := by exact_mod_cast (lt_of_lt_of_le hm hv)
  have hbound (h : ℕ) (hh : h ∈ H) :
      eps n 2 h v ≤ min 1 ((1-(v:ℝ)/h)^2 / (4*((v:ℝ)/h))) := by
    have hhn := hvn.trans (hu _ hh)
    simpa only [Nat.cast_ofNat, show (1:ℝ)/(2-1) = 1 by norm_num, err_scale hhn hvn]
      using hb.eps_le 2 h v (Or.inl rfl) hhn hvn
  unfold eMix
  rcases le_total (kappa m H) 0.172 with hk | hk
  · rw [max_eq_left (by linarith : kappa m H - 0.172 ≤ 0), mul_zero, sub_zero]
    have h := Finset.sum_le_sum (s:=H) (g:=fun _ => (1:ℝ))
      (fun h hh => (hbound h hh).trans (min_le_left _ _))
    simpa using h
  rw [max_eq_right (by linarith : 0 ≤ kappa m H - 0.172)]
  calc
    _ ≤ ∑ h ∈ H, (1 - 775/228 * (m/h-0.172)) := by
      apply Finset.sum_le_sum
      intro h hh
      have hh' := hf _ hh
      have hhp : 0 < (h:ℝ) := by linarith
      apply (hbound h hh).trans
      apply thin_chord (by positivity)
      · rw [div_le_iff₀ hhp]
        linarith
      · exact div_le_div_of_nonneg_right hv hhp.le
      · rw [div_le_one hhp]
        exact_mod_cast (hu _ hh).le
    _ = _ := by
      simp only [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul,
        sum_kappa]
      ring

end LonelyRunner.DoubleGap.Audit
