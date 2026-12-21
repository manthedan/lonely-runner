module

public import CoprimeOdd.WaveSmallTriangle
public import CoprimeOdd.WaveAwayKneser
public import CoprimeOdd.SevenBudget

/-! A mixed triple in the center. Translate in the second prime
coordinate and pay for the center by Kneser's inequality on pairs
of columns in every nonzero row. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five SmallCycle
open scoped Pointwise

variable {n p q l : ℕ} [NeZero n] [NeZero p] [NeZero q] {A : Finset (ZMod n)}

omit [NeZero n] in
private lemma sum_column (hqd : q ∣ n) (B : Finset (ZMod n)) :
    ∑ j, #(row hqd B j) = #B := by
  simpa only [row,filter_true_of_mem (fun _ _ => mem_univ _)] using
    sum_card_fiberwise_eq_card_filter B univ (ZMod.castHom hqd (ZMod q))

private lemma mixed_kneser (hp : p.Prime) (hd : p ∣ n) (hq : q.Prime)
    (hqd : q ∣ n) (hne : q ≠ p) (hl : 0 < l)
    (hmod : ∀ d : ℕ, d ∣ n → d % 3 = 1 ∨ l ≤ d)
    (hpr : TwoBlocks A p q) (i : ZMod p) (hi : i ≠ 0)
    (j k : ZMod q) (hjk : j ≠ 0 ∨ k ≠ 0) :
    3 * #(row hqd (row hd A 0) (j-k)) ≤ n/p/q +
      4 * (n/p/q - 3 * #(row hqd (row hd A i) j)) +
      2 * (n/p/q - 3 * #(row hqd (row hd A i) k)) + 3*(n/p/q/l) := by
  let T := fun a => row hqd (row hd univ 0) a
  have hqd' : q ∣ n/p := (Nat.dvd_div_iff_mul_dvd hd).mpr
    (((Nat.coprime_primes hp hq).mpr hne.symm).mul_dvd_of_dvd_of_dvd hd hqd)
  have hc : #(T (j-k)) = n/p/q := by
    have he : ∑ a, #(T a) = ∑ _a : ZMod q, n/p/q := by
      unfold T
      rw [sum_column,sum_const,card_univ,ZMod.card,smul_eq_mul,Nat.mul_div_cancel' hqd']
      exact card_cast_fiber hd 0
    exact (sum_eq_sum_iff_of_le (fun a _ => double_row_card hp hd hq hqd hne 0 a)).mp he
      (j-k) (mem_univ _)
  rw [← hc]
  apply deficit_kneser_slack
  · intro x hx y hy z hz
    obtain ⟨hx,hx'⟩ := mem_filter.mp hx
    obtain ⟨hy,hy'⟩ := mem_filter.mp hy
    obtain ⟨hz,hz'⟩ := mem_filter.mp hz
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,map_sub,(mem_filter.mp hx).2,(mem_filter.mp hy).2,
        (mem_filter.mp hz).2,sub_self,zero_add]⟩,by
      rw [map_add,map_sub,hx',hy',hz',sub_self,zero_add]⟩
  · intro r d h
    rw [hc] at h
    have hd' : d ∣ n/p/q := by rw [h]; exact dvd_mul_left ..
    refine (hmod d ((hd'.trans (Nat.div_dvd_of_dvd hqd')).trans
      (Nat.div_dvd_of_dvd hd))).imp_right fun he => ?_
    rw [hc]
    exact (Nat.le_div_iff_mul_le hl).mpr ((Nat.mul_le_mul_left r he).trans_eq h.symm)
  · exact filter_subset_filter _ (filter_subset_filter _ (subset_univ _))
  · intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    obtain ⟨hu,hu'⟩ := mem_filter.mp hu
    obtain ⟨hv,hv'⟩ := mem_filter.mp hv
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩,by rw [map_sub,hu',hv']⟩
  · refine disjoint_left.mpr fun z hz hz' => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz'
    obtain ⟨hu,hu'⟩ := mem_filter.mp hu
    obtain ⟨hv,hv'⟩ := mem_filter.mp hv
    obtain ⟨h₁,h₂⟩ := obstruction hd hqd hpr hi hv
      (mem_filter.mp (mem_filter.mp hz).1).1 (by rw [add_sub_cancel]; exact (mem_filter.mp hu).1)
    rw [map_sub,hu',hv'] at h₂
    rw [hv'] at h₁
    exact hjk.elim (fun h => h ((sub_eq_zero.mp h₂).trans h₁)) (fun h => h h₁)

omit [NeZero q] in
theorem mixed_budget (hp : p.Prime) (hd : p ∣ n) (hq : q.Prime)
    (hqd : q ∣ n) (hq7 : 7 ≤ q) (hne : q ≠ p) (hl : 0 < l)
    (hmod : ∀ d : ℕ, d ∣ n → d % 3 = 1 ∨ l ≤ d)
    (hs : Symmetric A) (hpr : TwoBlocks A p q)
    {x y : ZMod n} (hx : x ∈ row hd A 0) (hy : y ∈ row hd A 0)
    (hz : x+y ∈ row hd A 0) (hqx : ¬ q ∣ x.val) (hqy : q ∣ y.val)
    (i : ZMod p) (hi : i ≠ 0) :
    3 * #(row hd A i) ≤ n/p ∧
      3 * #(row hd A 0) + 36 * #(row hd A i) ≤ 13 * (n/p) + 3 * (n/p/l) := by
  have : NeZero q := ⟨hq.ne_zero⟩
  obtain ⟨hx,hpx⟩ := mem_filter.mp hx
  obtain ⟨hy,hpy⟩ := mem_filter.mp hy
  replace hz := (mem_filter.mp hz).1
  have ht : ZMod.castHom hqd (ZMod q) x ≠ 0 := fun h => hqx ((cast_zero hqd _).mp h)
  have hs' : Symmetric (row hd A 0) := by
    intro t h
    exact mem_filter.mpr ⟨hs _ (mem_filter.mp h).1,by rw [map_neg,(mem_filter.mp h).2,neg_zero]⟩
  have h₁ := adjacent hp hd hq hqd hne hpr hx hy hz
    ((cast_zero hd _).mp hpx) ((cast_zero hd _).mp hpy) hqx hqy i hi
  have h₂ := adjacent hp hd hq hqd hne hpr (hs _ hx) (hs _ hy)
    (by rw [← neg_add]; exact hs _ hz)
    (by rw [← cast_zero hd,map_neg,hpx,neg_zero])
    (by rw [← cast_zero hd,map_neg,hpy,neg_zero])
    (by rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]; exact hqx)
    (by rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]; exact hqy) i hi
  simp only [map_neg] at h₂
  let R := n/p/q/l
  let c := fun j => #(row hqd (row hd A 0) j)
  let c' := fun j => c j - R
  have hb := Seven.cycle_budget hq hq7 ht (fun j => #(row hqd (row hd A i) j))
    c' (n/p/q) h₁ h₂ (by
      intro j k hjk
      have := mixed_kneser hp hd hq hqd hne hl hmod hpr i hi j k hjk
      by_cases he : c (j-k) ≤ R
      · rw [show c' (j-k) = 0 from Nat.sub_eq_zero_of_le he, mul_zero]; exact Nat.zero_le _
      unfold c' c R; unfold c R at he; omega) (by
        intro j
        unfold c' c
        rw [row_symm hqd hs'])
  have hs₀ := sum_le_sum (s := univ) (f := c) (g := fun j => c' j + R)
    (fun j _ => by unfold c'; omega)
  rw [sum_add_distrib,sum_const,card_univ,ZMod.card,smul_eq_mul] at hs₀
  have hc₀ : ∑ j, c j = #(row hd A 0) := sum_column ..
  have hR : q*R ≤ n/p/l := by
    unfold R
    rw [Nat.div_div_eq_div_mul (n/p),mul_comm q l,← Nat.div_div_eq_div_mul]
    exact Nat.mul_div_le ..
  rw [sum_column] at hb
  have := Nat.mul_div_le (n/p) q
  omega

end CoprimeOdd
