module

public import CoprimeOdd.WaveSmall
public import CoprimeOdd.WaveSmallTests

/-! Two tested primes in an order with arbitrary further divisors.
Choose a comparison prime as row index. The other test contributes
at most a sixth of a row to the occupied differences. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five SmallCycle
open scoped Pointwise

variable {n p q : ℕ} [NeZero n] {A : Finset (ZMod n)}

theorem two_block_comparison (hc : n.Coprime 6) (hp : p ∈ secondPrimes n)
    (hq : q ∈ n.primeFactors) (hne : q ≠ p) (h5 : q ≠ 5)
    (hs : Symmetric A) (hf : Free A) (h : TwoBlocks A p q) : #A ≤ bound n := by
  obtain ⟨hpp,hd,_⟩ := Nat.mem_primeFactors.mp (mem_filter.mp hp).1
  obtain ⟨hqp,hqd,_⟩ := Nat.mem_primeFactors.mp hq
  have : NeZero p := ⟨hpp.ne_zero⟩
  have hp3 : 3 ≤ p := by
    have h2 : p ≠ 2 := by
      rintro rfl
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) hd (by decide) hc
    have := hpp.two_le
    omega
  have hq6 : 6 ≤ q := by
    have h2 : q ≠ 2 := by
      rintro rfl
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) hqd (by decide) hc
    have h3 : q ≠ 3 := by
      rintro rfl
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3) hqd (by decide) hc
    have ho := hqp.odd_of_ne_two h2
    rw [Nat.odd_iff] at ho
    have := hqp.two_le
    omega
  by_cases ht : ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → q ∣ x.val
  · exact supported_upper hc hqd hq6 hs ht
  push Not at ht
  obtain ⟨x,hx,y,hy,hz,hqx⟩ := ht
  obtain ⟨hpx,hpy⟩ := (h x hx y hy hz).resolve_right (fun h => hqx h.1)
  have hb : Tests.Blocks A (insert p {q}) := by
    intro u hu v hv huv
    rcases h u hu v hv huv with h'|h'
    · exact ⟨p,mem_insert_self ..,h'⟩
    exact ⟨q,mem_insert_of_mem (mem_singleton_self _),h'⟩
  by_cases h1 : n/p = 1
  · have hn : n = p := by
      have he := Nat.mul_div_cancel' hd
      rw [h1,mul_one] at he
      exact he.symm
    exact prime_upper (hn.symm ▸ hpp) hf
  have hmin : 3 ≤ (n/p).minFac := by
    have h2 : ¬ 2 ∣ n/p := fun h => Nat.not_coprime_of_dvd_of_dvd
      (by decide : 1 < 2) (h.trans (Nat.div_dvd_of_dvd hd)) (by decide) hc
    have := (Nat.minFac_prime h1).two_le
    have := Nat.minFac_eq_two_iff (n/p)
    omega
  have hm := Nat.div_le_div_left (a := n/p) hmin (by decide)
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
  have hi0 := (mem_erase.mp hI).1
  have h₁ := single_other_triangle hpp hd hqp hqd (by omega) hne hs h hx hy hz hpx hpy hqx i hi0
  have h₂ := Tests.zero hpp hd (singleton_subset_iff.mpr (mem_erase.mpr ⟨hne,hq⟩)) hb hi0
    (h₁.trans (Nat.le_add_right ..))
  have he : 6 * Tests.cost n p {q} ≤ n/p := by
    rw [Tests.cost,sum_singleton]
    exact (Nat.mul_le_mul_right _ hq6).trans (Nat.mul_div_le ..)
  change 3 * a i ≤ n/p at h₁
  change a 0 + 2 * a i ≤ n/p + max (2 * Tests.cost n p {q}) ((n/p)/(n/p).minFac) at h₂
  have h₃ : 3 * #A ≤ n + n/p := by
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hp3
    rw [show p-1 = 2+k by omega,add_mul] at hsum
    have hn : n = 3 * (n/p) + k*(n/p) := by
      rw [← add_mul,← hk,Nat.mul_div_cancel' hd]
    have := Nat.mul_le_mul_left k h₁
    rw [mul_left_comm] at this
    omega
  rw [bound_of_coprime hc]
  have hb' := third_identity (show (secondPrimes n).Nonempty from ⟨p,hp⟩)
  have := Nat.div_le_div_left (a := n) ((secondPrimes n).min'_le p hp)
    (Nat.prime_of_mem_primeFactors (mem_filter.mp ((secondPrimes n).min'_mem ⟨p,hp⟩)).1).pos
  omega

end CoprimeOdd
