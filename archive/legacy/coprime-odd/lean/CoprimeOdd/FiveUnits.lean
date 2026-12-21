module

public import CoprimeOdd.SmallRows

/-! The zero class cannot be large in a near-extremal set.
A separate count of nonunits in each other class then gives
enough units for the period argument. -/

@[expose] public section
namespace CoprimeOdd.Five
open Finset

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

def unitsIn (A : Finset (ZMod n)) := A.filter fun x => x.val.Coprime n

lemma other_prime (ht : 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n)
    {q : ℕ} (hq : q.Prime) (hd : q ∣ n) (hne : q ≠ 5) : 11 ≤ q := by
  have hm := mem_erase.mpr ⟨hne,hq.mem_primeFactors hd (NeZero.ne n)⟩
  have hb : n/q ≤ ∑ p ∈ n.primeFactors.erase 5, n/p :=
    single_le_sum (f := fun p => n/p) (fun _ _ => Nat.zero_le _) hm
  apply Nat.le_of_mul_le_mul_right _ (Nat.div_pos (Nat.le_of_dvd (NeZero.pos n) hd) hq.pos)
  rw [Nat.mul_div_cancel' hd]
  omega

lemma many_units (hd : 5 ∣ n)
    (ht : 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n)
    (hf : Free A) (ha : 3999*n ≤ 10000*#A) :
    2402*n < 10000*#(unitsIn A) := by
  have hn := NeZero.pos n
  let I := (univ : Finset (ZMod 5)).erase 0
  have hc : #I = 4 := by decide
  have sum_rows (B : Finset (ZMod n)) : #(row hd B 0) + ∑ i ∈ I, #(row hd B i) = #B := by
    have h := sum_card_fiberwise_eq_card_filter B univ (ZMod.castHom hd (ZMod 5))
    rw [filter_true_of_mem (fun _ _ => mem_univ _),
      ← add_sum_erase _ _ (mem_univ 0)] at h
    exact h
  have hzero : 10000 * #(row hd A 0) ≤ 801 * n := by
    rcases (row hd A 0).eq_empty_or_nonempty with h|hz
    · simp [h]
    have hmin : (n/5)/(n/5).minFac ≤ n/5/5 ∨ n/5 = 1 := by
      by_cases he : n/5 = 1
      · exact .inr he
      have hp := Nat.minFac_prime he
      have hpn := (Nat.minFac_dvd (n/5)).trans (Nat.div_dvd_of_dvd hd)
      exact .inl (Nat.div_le_div_left (by
        by_cases h : (n/5).minFac = 5
        · exact h.ge
        have := other_prime ht hp hpn h
        omega) (by decide))
    rcases hmin with hmin|he
    · have hsum := sum_le_sum (s := I) (fun i hi =>
        zero_bound Nat.prime_five hd hf i (mem_erase.mp hi).1 hz)
      rw [sum_add_distrib,sum_const,← mul_sum,sum_const,hc,smul_eq_mul,smul_eq_mul] at hsum
      have := sum_rows A
      omega
    · have h5 : n = 5 := by omega
      have hpr : n.Prime := h5.symm ▸ Nat.prime_five
      have h0 : (0 : ZMod n) ∈ A := by
        obtain ⟨x,hx⟩ := hz
        obtain ⟨hx,he⟩ := mem_filter.mp hx
        rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at he
        rwa [show x = 0 from (ZMod.val_eq_zero x).mp
          (Nat.eq_zero_of_dvd_of_lt he (by have := x.val_lt; omega))] at hx
      have hs : A ⊆ {0} := by
        intro x hx
        obtain ⟨p,hp,hpx,hpn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx 0 h0 (by simpa))
        rw [ZMod.val_zero,Nat.gcd_zero_right] at hpx
        have he := (Nat.prime_dvd_prime_iff_eq hp hpr).mp hpn
        exact mem_singleton.mpr ((ZMod.val_eq_zero _).mp
          (Nat.eq_zero_of_dvd_of_lt (he ▸ hpx) x.val_lt))
      have := card_le_card hs
      rw [card_singleton] at this
      omega
  let V := A \ unitsIn A
  have hv (i) (hi : i ∈ I) : 5 * #(row hd V i) ≤ ∑ q ∈ n.primeFactors.erase 5, n/q := by
    apply exceptional Nat.prime_five hd _ i (fun _ h => (mem_filter.mp h).2)
    intro x hx
    obtain ⟨hx,hr⟩ := mem_filter.mp hx
    obtain ⟨hx,hu⟩ := mem_sdiff.mp hx
    obtain ⟨q,hq,hqx,hqn⟩ := Nat.Prime.not_coprime_iff_dvd.mp
      (show ¬x.val.Coprime n from fun h => hu (mem_filter.mpr ⟨hx,h⟩))
    have hne : q ≠ 5 := by
      rintro rfl
      rw [ZMod.castHom_apply,ZMod.cast_eq_val,(ZMod.natCast_eq_zero_iff _ _).mpr hqx] at hr
      exact (mem_erase.mp hi).1 hr.symm
    exact ⟨q,mem_erase.mpr ⟨hne,hq.mem_primeFactors hqn (NeZero.ne n)⟩,hqx⟩
  have hsum := sum_le_sum hv
  rw [← mul_sum,sum_const,hc,smul_eq_mul] at hsum
  have h0 : #(row hd V 0) ≤ #(row hd A 0) := card_le_card (filter_subset_filter _ sdiff_subset)
  have := sum_rows V
  have : #V + #(unitsIn A) = #A := card_sdiff_add_card_eq_card (filter_subset ..)
  omega

end CoprimeOdd.Five
