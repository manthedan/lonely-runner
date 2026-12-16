import DoubleGap.ArithMerge

/-! Simultaneous exceptional-set estimate, and construction by finite lcm. -/

open MeasureTheory
noncomputable section
namespace LonelyRunner.DoubleGap.CommonShift

theorem budget_small {n : ℝ} {V B : Finset ℕ}
    (hn : 1 ≤ n) (hc : fracN n V ≤ 1.02) (hv : posSpeeds V)
    (hD : holes n V ≤ 0.000001) (h : Budget n V V B) :
    fracN n V - fracN n B ≤ 0.042 := by
  obtain ⟨hs, F, _, horth, henergy, hcost⟩ := h
  have hzero := horth 1 (fun _ _ _ => rfl)
  rw [one_mul] at hzero
  have hy : av ((1 - cov n V) * F) ≤
      av ((1/400 : ℝ) • (F*F) + (100 : ℝ) • (1 - cov n V)) := by
    apply av_mono
    intro t
    simp only [SimpleFunc.mul_apply, SimpleFunc.add_apply, SimpleFunc.sub_apply,
      SimpleFunc.smul_apply, smul_eq_mul, one_sf]
    rcases cov_int n V t with h | h
    · rw [h]; nlinarith [sq_nonneg (F t - 200)]
    · rw [h]; nlinarith [sq_nonneg (F t)]
  rw [sub_mul, one_mul, map_sub, hzero, map_add, map_smul, map_smul, smul_eq_mul,
    smul_eq_mul, map_sub, av_one, av_cov hn hv] at hy
  have hsur : av (surplus n V * (cov n V - cov n B)) ≤ excess n V := by
    rw [← av_surplus n V]
    apply av_mono
    intro t
    rw [SimpleFunc.mul_apply]
    rcases diff_int n hs t with h | h
    · rw [h, mul_zero]; exact surplus_nn n V t
    · rw [h, mul_one]
  have hpB : posSpeeds B := fun v h => hv v (hs h)
  have hB : av (cov n B) ≤ fracN n B :=
    (av_mono (cov_le n B)).trans_eq (av_X hn hpB)
  rw [excess_formula hn hv] at hsur
  rw [map_sub, av_cov hn hv] at henergy hcost
  linarith

def keep (A Qs : Finset ℕ) := A.filter (fun v => ∀ Q ∈ Qs, Q ∣ v)

def eligible (n : ℝ) (V : Finset ℕ) (Q : ℕ) : Prop :=
  (∃ p h : ℕ, p.Prime ∧ 0 < h ∧ Q = p^h) ∧ fracN n (exc Q V) ≤ 0.021

theorem budget_keep {n : ℝ} {V Qs : Finset ℕ} (hn : 1 ≤ n)
    (hv : posSpeeds V) (hsh : ShiftBound n)
    (hel : ∀ Q ∈ Qs, eligible n V Q) {A : Finset ℕ} (ha : A ⊆ V) :
    Budget n V A (keep A Qs) := by
  induction Qs using Finset.induction_on generalizing A with
  | empty =>
    have hk : keep A ∅ = A := by ext; simp [keep]
    rw [hk]; exact budget_refl n V A
  | @insert Q Qs _ ih =>
    have hk : keep A (insert Q Qs) = keep (mult Q A) Qs := by
      ext; simp [keep, mult, and_assoc]
    rw [hk]
    obtain ⟨⟨p,h,hp,hh,rfl⟩, he⟩ := hel Q (Finset.mem_insert_self Q Qs)
    exact budget_trans (budget_step hn hv hsh hp hh ha he)
      (ih (fun q hq => hel q (Finset.mem_insert_of_mem hq))
        (fun _ hq => ha (Finset.mem_filter.mp hq).1))

private theorem large_exc {V : Finset ℕ} {n : ℝ} {Q : ℕ}
    (hp : posSpeeds V)
    (hQ : (∑ v ∈ V, v) < Q) : fracN n (exc Q V) = fracN n V := by
  have he : exc Q V = V := by
    apply Finset.filter_true_of_mem
    intro v hv hd
    exact (not_le.mpr hQ) ((Nat.le_of_dvd (hp v hv) hd).trans
      (Finset.single_le_sum (f := fun v => v) (fun _ _ => Nat.zero_le _) hv))
  rw [he]

/-- It suffices to cap multiples of the first power with many exceptions. -/
theorem common_of_cap {V : Finset ℕ} {n : ℝ} (hmin : 1 ≤ fracN n V)
    (hn : 1 ≤ n) (hc : fracN n V ≤ 1.02) (hv : posSpeeds V)
    (hD : holes n V ≤ 0.000001) (hsh : ShiftBound n)
    (hcap : ∀ p h : ℕ, p.Prime → 0 < h → 0.021 < fracN n (exc (p^h) V) →
      fracN n (mult (p^h) V) ≤ primeCap p) : ∃ G : ℕ, Common n V G := by
  classical
  let M := ∑ v ∈ V, v
  let Qs := (Finset.range (M+1)).filter (eligible n V)
  let G := Qs.lcm id
  have hn' : (0:ℝ) < n := by linarith
  have hq (Q) (h : Q ∈ Qs) : eligible n V Q := (Finset.mem_filter.mp h).2
  refine ⟨G, ?_, ?_, ?_⟩
  · apply Nat.pos_of_ne_zero
    refine Finset.lcm_ne_zero_iff.mpr ?_
    intro Q hQ
    obtain ⟨p,h,hp,_,rfl⟩ := (hq Q hQ).1
    exact pow_ne_zero h hp.ne_zero
  · have he : keep V Qs = mult G V := by
      ext v; simp [keep, mult, G, Finset.lcm_dvd_iff]
    have hb := budget_small hn hc hv hD (budget_keep hn hv hsh hq (Finset.Subset.refl V))
    rw [he] at hb
    have hs := split_frac n G V
    have hsmall : fracN n (exc G V) ≤ 0.042 := by linarith
    exact (div_le_iff₀ hn').mp hsmall
  · intro p hp
    let T := fun h : ℕ => fracN n (exc (p^h) V) ≤ 0.021
    let k := Nat.findGreatest T M
    have h0 : T 0 := by
      have hz : exc (p^0) V = ∅ := by ext; simp [exc]
      unfold T; rw [hz]; norm_num [fracN]
    have hk : T k := Nat.findGreatest_spec (Nat.zero_le M) h0
    have hkM : p^k ≤ M := by
      by_contra! h
      have hf := large_exc (n:=n) hv h
      unfold T at hk
      rw [hf] at hk
      linarith only [hk,hmin]
    have hkg : p^k ∣ G := by
      by_cases h : k = 0
      · simp [h]
      have he : eligible n V (p^k) := ⟨⟨p,k,hp,Nat.pos_of_ne_zero h,rfl⟩,hk⟩
      have hm : p^k ∈ Qs := Finset.mem_filter.mpr
        ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le hkM), he⟩
      exact Finset.dvd_lcm (f := id) hm
    have hnext : ¬ T (k+1) := by
      by_cases h : k+1 ≤ M
      · exact Nat.findGreatest_is_greatest (show k < k+1 from Nat.lt_succ_self _) h
      have hm : M < p^(k+1) := (lt_of_not_ge h).trans (Nat.lt_pow_self hp.one_lt)
      unfold T
      rw [large_exc (n:=n) hv hm]
      linarith only [hmin]
    have hnext' := hcap p (k+1) hp (Nat.succ_pos _) (lt_of_not_ge hnext)
    have hsub : (V.filter fun v => p*G ∣ v) ⊆ mult (p^(k+1)) V := by
      intro v hv
      obtain ⟨ha,hd⟩ := Finset.mem_filter.mp hv
      exact Finset.mem_filter.mpr ⟨ha, dvd_trans
        (by rw [pow_succ', mul_dvd_mul_iff_left hp.ne_zero]; exact hkg : p^(k+1) ∣ p*G) hd⟩
    refine le_trans ?_ ((div_le_iff₀ hn').mp hnext')
    exact_mod_cast Finset.card_le_card hsub

end LonelyRunner.DoubleGap.CommonShift
