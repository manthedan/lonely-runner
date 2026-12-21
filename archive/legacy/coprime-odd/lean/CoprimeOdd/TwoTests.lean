module

public import CoprimeOdd.WaveAway
public import CoprimeOdd.WaveAwayGood
public import CoprimeOdd.WaveTestComparison
public import CoprimeOdd.WaveSmallMixed
public import CoprimeOdd.WaveThirdsFour

/-! At orders of type III choose the larger prime as the row index.
Its twelve or more nonzero rows pay for the excess of the zero row. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five SmallCycle

variable {n p q l : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma comparison_parameter (hc : n.Coprime 6) :
    ∃ l : ℕ, 0 < l ∧ (∀ d : ℕ, d ∣ n → d % 3 = 1 ∨ l ≤ d) ∧
      (∀ k : ℕ, 3*k ≤ n+n/l → k ≤ bound n) := by
  let l := if h : (secondPrimes n).Nonempty then (secondPrimes n).min' h else n+1
  have hp (h : (secondPrimes n).Nonempty) :
      l.Prime := by
    rw [show l = _ from dite_eq_left h]
    exact Nat.prime_of_mem_primeFactors (mem_filter.mp (min'_mem _ h)).1
  refine ⟨l,?_,?_,?_⟩
  · by_cases h : (secondPrimes n).Nonempty
    · exact (hp h).pos
    simp [l,h]
  · intro d hd
    have h₃ : ¬3 ∣ d := fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
      (h.trans hd) (by decide) hc
    by_cases he : d % 3 = 1
    · exact .inl he
    obtain ⟨r,hr,hdr,hmod⟩ := prime_two_mod_three (m := d) (by omega)
    have hm : r ∈ secondPrimes n :=
      mem_filter.mpr ⟨hr.mem_primeFactors (hdr.trans hd) (NeZero.ne n),hmod⟩
    have hh : (secondPrimes n).Nonempty := ⟨r,hm⟩
    unfold l
    rw [dite_eq_left hh]
    exact .inr ((min'_le _ _ hm).trans (Nat.le_of_dvd
      (Nat.pos_of_dvd_of_pos hd (NeZero.pos _)) hdr))
  · intro k hk
    rw [bound_of_coprime hc]
    unfold l at hk
    split at hk
    · rename_i h
      have := third_identity h
      omega
    · rename_i h
      rw [Nat.div_eq_of_lt (by omega : n < n+1)] at hk
      rw [thirdSize,dite_eq_right h]
      omega

omit [NeZero n] in
private lemma sum_twelve [NeZero p] (hd : p ∣ n) (hp : 13 ≤ p)
    (h : ∀ i : ZMod p, i ≠ 0 → 3*#(row hd A i) ≤ n/p ∧
       3*#(row hd A 0)+36*#(row hd A i) ≤ 13*(n/p) + 3*(n/p/l)) :
    3 * #A ≤ n + n/l := by
  let a := fun i => #(row hd A i)
  let I := univ.erase (0 : ZMod p)
  have hi : #I = p-1 := by rw [card_erase_of_mem (mem_univ _),card_univ,ZMod.card]
  obtain ⟨i,hI,hi'⟩ := exists_max_image I a (card_pos.mp (by omega))
  have hsum : #A ≤ a 0 + (p-1) * a i := by
    have hs : ∑ i, a i = #A := by
      simpa only [a,row,filter_true_of_mem (fun _ _ => mem_univ _)] using
        sum_card_fiberwise_eq_card_filter A univ (ZMod.castHom hd (ZMod p))
    rw [← hs,← add_sum_erase _ _ (mem_univ 0)]
    exact Nat.add_le_add_left ((sum_le_card_nsmul I _ _ hi').trans_eq (by rw [hi]; rfl)) _
  obtain ⟨h₁,h₂⟩ := h i (mem_erase.mp hI).1
  change 3 * a i ≤ n/p at h₁
  change 3 * a 0 + 36 * a i ≤ 13*(n/p) + 3*(n/p/l) at h₂
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hp
  rw [show p-1 = 12+k by omega,add_mul] at hsum
  have hn : n = 13 * (n/p) + k*(n/p) := by rw [← add_mul,← hk,Nat.mul_div_cancel' hd]
  have := Nat.mul_le_mul_left k h₁
  rw [mul_left_comm] at this
  have he : 3*(n/p/l) ≤ n/l := by
    rw [Nat.div_div_eq_div_mul,mul_comm p l,← Nat.div_div_eq_div_mul]
    exact (Nat.mul_le_mul_right _ (by omega : 3 ≤ p)).trans (Nat.mul_div_le ..)
  omega

private lemma type_three_pair (hc : n.Coprime 6) (hp : p.Prime) (hd : p ∣ n)
    (hq : q.Prime) (hqd : q ∣ n) (hlt : q < p)
    (hpr : TwoBlocks A p q) (hpm : p % 3 = 1) (hqm : q % 3 = 1)
    (hs : Symmetric A) : #A ≤ bound n := by
  have : NeZero p := ⟨hp.ne_zero⟩
  have : NeZero q := ⟨hq.ne_zero⟩
  have hq7 : 7 ≤ q := by
    have := hq.two_le
    have := hq.eq_two_or_odd
    omega
  have hp13 : 13 ≤ p := by
    have := hp.eq_two_or_odd
    omega
  by_cases ht : ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → q ∣ x.val
  · exact supported_upper hc hqd (by omega) hs ht
  push Not at ht
  obtain ⟨x,hx,y,hy,hz,hqx⟩ := ht
  obtain ⟨h₁,h₂⟩ := (hpr _ hx _ hy hz).resolve_right fun h => hqx h.1
  obtain ⟨l,hl,hmod,hbound⟩ := comparison_parameter hc
  have hu : x ∈ row hd A 0 := mem_filter.mpr ⟨hx,(cast_zero hd _).mpr h₁⟩
  have hv : y ∈ row hd A 0 := mem_filter.mpr ⟨hy,(cast_zero hd _).mpr h₂⟩
  have hw : x+y ∈ row hd A 0 := mem_filter.mpr ⟨hz,by
    rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,add_zero]⟩
  refine hbound _ (sum_twelve (l := l) hd hp13 ?_)
  by_cases hqy : q ∣ y.val
  · exact mixed_budget hp hd hq hqd hq7 hlt.ne hl hmod hs hpr hu hv hw hqx hqy
  by_cases hqz : q ∣ (x+y).val
  · have hneg {w : ZMod n} (h : w ∈ row hd A 0) : -w ∈ row hd A 0 :=
      mem_filter.mpr ⟨hs _ (mem_filter.mp h).1,by rw [map_neg,(mem_filter.mp h).2,neg_zero]⟩
    exact mixed_budget hp hd hq hqd hq7 hlt.ne hl hmod hs hpr hu (hneg hw)
      (by rw [show x + -(x+y) = -y by abel]; exact hneg hv) hqx
      (by rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]; exact hqz)
  intro i hi
  obtain ⟨h₁,h₂⟩ := good_row hc hd hq hq7 hqd hpr hu hv hw hqx hqy hqz i hi
  exact ⟨h₁,h₂.trans (Nat.le_add_right ..)⟩

/-- The two primes need only cover the ordinary triples of the set.
Further prime divisors of the order are unrestricted. -/
theorem two_block_upper (hc : n.Coprime 6) (hp : p ∈ n.primeFactors)
    (hq : q ∈ n.primeFactors) (hne : p ≠ q)
    (hs : Symmetric A) (hf : Free A) (h : TwoBlocks A p q) : #A ≤ bound n := by
  have h' : TwoBlocks A q p := fun x hx y hy hz => (h x hx y hy hz).symm
  by_cases h5 : p = 5
  · exact two_block_comparison hc (mem_filter.mpr ⟨hp,by rw [h5]⟩) hq hne.symm
      (by omega) hs hf h
  by_cases h5' : q = 5
  · exact two_block_comparison hc (mem_filter.mpr ⟨hq,by rw [h5']⟩) hp hne h5 hs hf h'
  by_cases hp2 : p % 3 = 2
  · exact two_block_comparison hc (mem_filter.mpr ⟨hp,hp2⟩) hq hne.symm h5' hs hf h
  by_cases hq2 : q % 3 = 2
  · exact two_block_comparison hc (mem_filter.mpr ⟨hq,hq2⟩) hp hne h5 hs hf h'
  obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp hp
  obtain ⟨hq,hqd,_⟩ := Nat.mem_primeFactors.mp hq
  have h3 : ¬3 ∣ n := fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
    h (by decide) hc
  have hpm : p % 3 = 1 := by have : ¬3 ∣ p := fun h => h3 (h.trans hd); omega
  have hqm : q % 3 = 1 := by have : ¬3 ∣ q := fun h => h3 (h.trans hqd); omega
  rcases lt_or_gt_of_ne hne with hlt|hlt
  · exact type_three_pair hc hq hqd hp hd hlt h' hqm hpm hs
  exact type_three_pair hc hp hd hq hqd hlt h hpm hqm hs

theorem two_prime_upper (h : #n.primeFactors ≤ 2) (hs : Symmetric A) (hf : Free A) :
    #A ≤ bound n := by
  by_cases h₂ : 2 ∣ n
  · exact even_upper h₂ hf
  by_cases h₃ : 3 ∣ n
  · exact thirds_all_three_upper h₃ ((card_erase_le ..).trans (by omega)) hs hf
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h₂).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr h₃).symm⟩
  rcases lt_or_eq_of_le h with h|h
  · exact single_prime_upper hc (by omega) hf
  obtain ⟨p,q,hne,he⟩ := card_eq_two.mp h
  exact two_block_upper hc (by simp [he] : p ∈ n.primeFactors)
    (by simp [he] : q ∈ n.primeFactors) hne hs hf
    (blocks_of_pair hf (by simp [he,hne]))

end CoprimeOdd
