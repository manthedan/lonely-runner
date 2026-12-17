module

public import CoprimeOdd.WaveSmallSplit
public import CoprimeOdd.Comparison

/-! A comparison by a minimal family of tests. Only one copy of the
remaining reciprocal sum is charged to a triangle outside the center. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five SmallCycle Tests

namespace Tests

variable {n p l : ℕ} [NeZero n] {A : Finset (ZMod n)} {R : Finset ℕ}

omit [NeZero n] in
private lemma arithmetic {a b c m e : ℕ} (hl : 3 ≤ l) (hle : l ≤ p)
    (hd : l ∣ n) (hp : p*m = n)
    (hs : a ≤ c + (p-1)*b) (ht : 3*b ≤ m + e)
    (hz : c+2*b ≤ m+max (2*e) (m/m.minFac))
    (he : (l+3)*e ≤ m) (hmin : l ≤ m.minFac) :
    3*a ≤ n+n/l := by
  have hmax : (l+3)*max (2*e) (m/m.minFac) ≤ 2*m := by
    rw [mul_max_of_nonneg _ _ (Nat.zero_le _)]
    refine max_le ?_ ?_
    · rw [mul_left_comm]
      omega
    · have h' := Nat.mul_le_mul_right (m/m.minFac) (show l+3 ≤ 2*m.minFac by omega)
      rw [mul_assoc] at h'
      have := Nat.mul_div_le m m.minFac
      omega
  have h₁ := Nat.mul_le_mul_left (l+3) ht
  have h₂ := Nat.mul_le_mul_left (l+3) hz
  rw [mul_add,mul_left_comm (l+3) 2,mul_add] at h₂
  rw [mul_left_comm (l+3) 3,mul_add] at h₁
  have h₃ : 3*((l+3)*b) ≤ (l+3)*m + m := by omega
  have h₄ : 3*((l+3)*c) + 6*((l+3)*b) ≤ 3*((l+3)*m) + 6*m := by omega
  have h₅ := Nat.mul_le_mul_left (p-3) h₃
  have h₆ := Nat.mul_le_mul_left (3*(l+3)) hs
  have h₇ : (l+3)*(3*a) ≤ (l+3)*n + n + 3*m := by
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show 3 ≤ p by omega)
    rw [show p-3 = k by omega] at h₅
    rw [show p-1 = k+2 by omega] at h₆
    rw [← hp,hk]
    linarith only [h₄,h₅,h₆]
  have hm : m ≤ n/l := (Nat.le_div_iff_mul_le (by omega)).mpr
    (by rw [mul_comm]; exact (Nat.mul_le_mul_right _ hle).trans_eq hp)
  apply Nat.le_of_mul_le_mul_left _ (show 0 < l+3 by omega)
  rw [mul_add (l+3) n,add_mul l 3 (n/l),Nat.mul_div_cancel' hd]
  omega

lemma minimal (hf : Free A) (h : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A)
    (l : ℕ) :
    ∃ p ∈ n.primeFactors, ∃ R ⊆ n.primeFactors.erase p,
      R ⊆ n.primeFactors.erase l ∧ Blocks A (insert p R) ∧
      ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A ∧ p ∣ x.val ∧ p ∣ y.val ∧
        ∀ q ∈ R, q ∣ x.val → ¬q ∣ y.val := by
  classical
  let F := n.primeFactors.powerset.filter (Blocks A)
  have hF : n.primeFactors ∈ F := by
    refine mem_filter.mpr ⟨mem_powerset.mpr Subset.rfl,?_⟩
    intro x hx y hy hz
    obtain ⟨q,hq,hg,hqd⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx y hy hz)
    exact ⟨q,hq.mem_primeFactors hqd (NeZero.ne n),Nat.dvd_gcd_iff.mp hg⟩
  obtain ⟨S,hS,hmin⟩ := exists_min_image F card ⟨_,hF⟩
  obtain ⟨hsub,hb⟩ := mem_filter.mp hS
  replace hsub := mem_powerset.mp hsub
  obtain ⟨p,hp,hpl⟩ : ∃ p ∈ S, l ∈ S → l = p := by
    by_cases hl : l ∈ S
    · exact ⟨l,hl,fun _ => rfl⟩
    obtain ⟨x,hx,y,hy,hz⟩ := h
    obtain ⟨p,hp,_⟩ := hb x hx y hy hz
    exact ⟨p,hp,fun he => (hl he).elim⟩
  have he : ¬ Blocks A (S.erase p) := by
    intro h'
    have hh := hmin _ (mem_filter.mpr ⟨mem_powerset.mpr ((erase_subset ..).trans hsub),h'⟩)
    exact (not_lt_of_ge hh) (card_lt_card (erase_ssubset hp))
  unfold Blocks at he
  push Not at he
  obtain ⟨x,hx,y,hy,hz,ht⟩ := he
  obtain ⟨r,hr,hx',hy'⟩ := hb x hx y hy hz
  have he : r = p := by
    by_contra hne
    exact ht _ (mem_erase.mpr ⟨hne,hr⟩) hx' hy'
  subst r
  refine ⟨p,hsub hp,S.erase p,erase_subset_erase _ hsub,?_,by rw [insert_erase hp]; exact hb,
    x,hx,y,hy,hz,hx',hy',ht⟩
  intro q hq
  obtain ⟨hne,hq⟩ := mem_erase.mp hq
  exact mem_erase.mpr ⟨by rintro rfl; exact hne (hpl hq),hsub hq⟩

end Tests

/-- Partition the remaining primes into two families, each having
reciprocal sum at most 1/(2l+1). -/
def SplitComparison (n l : ℕ) : Prop :=
  ∃ U ⊆ n.primeFactors.erase l,
    (2*l+1) * (∑ q ∈ U, n/q) ≤ n ∧
    (2*l+1) * (∑ q ∈ n.primeFactors.erase l \ U, n/q) ≤ n

theorem comparison_cut {n l : ℕ} [NeZero n] {A : Finset (ZMod n)}
    (hc : n.Coprime 6) (hl : l ∈ secondPrimes n)
    (he : (l+3) * (∑ q ∈ n.primeFactors.erase l, n/q) ≤ n ∨ SplitComparison n l)
    (hf : Free A) : #A ≤ bound n := by
  by_cases hn : n.Prime
  · exact prime_upper hn hf
  by_cases ht : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  swap
  · push Not at ht
    exact ordinary_upper hc ht
  obtain ⟨hlp,hld,_⟩ := Nat.mem_primeFactors.mp (mem_filter.mp hl).1
  have hl3 : 3 ≤ l := by
    have h2 : l ≠ 2 := by
      rintro rfl
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) hld (by decide) hc
    have := hlp.two_le
    omega
  have htotal : l * (∑ q ∈ n.primeFactors.erase l, n/q) ≤ n := by
    rcases he with h|⟨U,hu,ha,hb⟩
    · exact (Nat.mul_le_mul_right _ (show l ≤ l+3 by omega)).trans h
    rw [← sum_sdiff hu,mul_add]
    rw [add_mul,one_mul,mul_assoc] at ha hb
    omega
  have hlq (q) (hq : q ∈ n.primeFactors) : l ≤ q := by
    by_cases h : q = l
    · exact h.ge
    obtain ⟨hqp,hqd,_⟩ := Nat.mem_primeFactors.mp hq
    have h₁ : n/q ≤ ∑ r ∈ n.primeFactors.erase l, n/r :=
      single_le_sum (f := fun r => n/r) (fun _ _ => Nat.zero_le _) (mem_erase.mpr ⟨h,hq⟩)
    have h₂ := (Nat.mul_le_mul_left _ h₁).trans htotal
    apply Nat.le_of_mul_le_mul_right _ (Nat.div_pos (Nat.le_of_dvd (NeZero.pos n) hqd) hqp.pos)
    rw [Nat.mul_div_cancel' hqd]
    exact h₂
  obtain ⟨p,hp,R,hr,hr',hb,x,hx,y,hy,hz,hpx,hpy,ht⟩ := Tests.minimal hf ht l
  obtain ⟨hpp,hd,_⟩ := Nat.mem_primeFactors.mp hp
  have : NeZero p := ⟨hpp.ne_zero⟩
  have hm : l ≤ (n/p).minFac := by
    have hne : n/p ≠ 1 := by
      intro h
      have h' := Nat.mul_div_cancel' hd
      rw [h,mul_one] at h'
      exact hn (h' ▸ hpp)
    exact hlq _ ((Nat.minFac_prime hne).mem_primeFactors
      ((Nat.minFac_dvd _).trans (Nat.div_dvd_of_dvd hd)) (NeZero.ne n))
  let I := univ.erase (0 : ZMod p)
  have hi : #I = p-1 := by rw [card_erase_of_mem (mem_univ _),card_univ,ZMod.card]
  let a := fun i => #(row hd A i)
  obtain ⟨i,hI,hi'⟩ := exists_max_image I a (card_pos.mp (by have := hpp.two_le; omega))
  have hsum : #A ≤ a 0 + (p-1) * a i := by
    have hs : ∑ i, a i = #A := by
      simpa only [a,row,filter_true_of_mem (fun _ _ => mem_univ _)] using
        sum_card_fiberwise_eq_card_filter A univ (ZMod.castHom hd (ZMod p))
    rw [← hs,← add_sum_erase _ _ (mem_univ 0)]
    exact Nat.add_le_add_left ((sum_le_card_nsmul I _ _ hi').trans_eq (by rw [hi]; rfl)) _
  have hi0 := (mem_erase.mp hI).1
  have h₁ := Tests.triangle hpp hd hr hb hi0
    (mem_filter.mpr ⟨hx,(cast_zero hd x).mpr hpx⟩)
    (mem_filter.mpr ⟨hy,(cast_zero hd y).mpr hpy⟩) hz ht
  have h₃ : 3 * #A ≤ n + n/l := by
    rcases he with h|⟨U,_,ha,hb'⟩
    · have hcost := scaled hpp.pos ((Nat.mul_le_mul_left _ (sum_le_sum_of_subset hr')).trans h)
      have h₂ := Tests.zero hpp hd hr hb hi0 h₁
      exact Tests.arithmetic hl3 (hlq _ hp) hld (Nat.mul_div_cancel' hd) hsum h₁ h₂ hcost hm
    have hU : R ∩ U ⊆ U := inter_subset_right
    have hV : R \ U ⊆ n.primeFactors.erase l \ U := sdiff_subset_sdiff hr' Subset.rfl
    have hdUV : Disjoint (R ∩ U) (R \ U) := disjoint_left.mpr fun _ h h' =>
      (mem_sdiff.mp h').2 (mem_inter.mp h).2
    obtain ⟨h₂,h₃⟩ := split_center hpp hd hlp.pos hm hr hb hi0 h₁
      (show R = R ∩ U ∪ R \ U by ext; simp) hdUV
      ((Nat.mul_le_mul_left _ (sum_le_sum_of_subset hU)).trans ha)
      ((Nat.mul_le_mul_left _ (sum_le_sum_of_subset hV)).trans hb')
    change a 0 + 2*a i ≤ n/p + n/p/l at h₂
    change 3*a i ≤ n/p + n/p/l at h₃
    have hm' : p*(n/p/l) ≤ n/l := by
      rw [Nat.div_div_eq_div_mul,mul_comm p l,← Nat.div_div_eq_div_mul]
      exact Nat.mul_div_le ..
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (hl3.trans (hlq _ hp))
    rw [show p-1 = 2+k by omega] at hsum
    have h₄ : (3+k)*(n/p) = n := by rw [← hk,Nat.mul_div_cancel' hd]
    have h₅ : (3+k)*(n/p/l) ≤ n/l := by rw [← hk]; exact hm'
    linarith only [hsum,h₂,Nat.mul_le_mul_left k h₃,h₄,h₅]
  rw [bound_of_coprime hc]
  have hb' := third_identity (show (secondPrimes n).Nonempty from ⟨l,hl⟩)
  have := Nat.div_le_div_left (a := n) ((secondPrimes n).min'_le l hl)
    (Nat.prime_of_mem_primeFactors (mem_filter.mp ((secondPrimes n).min'_mem ⟨l,hl⟩)).1).pos
  omega

/-- A reciprocal sum at most 1/(l+3) suffices. -/
theorem comparison_tail {n l : ℕ} [NeZero n] {A : Finset (ZMod n)}
    (hc : n.Coprime 6) (hl : l ∈ secondPrimes n)
    (he : (l+3) * (∑ q ∈ n.primeFactors.erase l, n/q) ≤ n)
    (hf : Free A) : #A ≤ bound n :=
  comparison_cut hc hl (.inl he) hf

end CoprimeOdd
