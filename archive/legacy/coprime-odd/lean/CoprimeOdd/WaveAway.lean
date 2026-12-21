module

public import CoprimeOdd.WaveAwayRows

/-! Prime support of labels in a coprime-sum-free set. When every
label is divisible by at most one tested prime, an ordinary triple
forces a whole family of forbidden differences. This covers all
prime powers and extends to products of two primes by treating zero
separately. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five
open scoped Pointwise

variable {n p q : ℕ} [NeZero n] {A : Finset (ZMod n)}

omit [NeZero n] in
private lemma five_le_prime (hc : n.Coprime 6) (hp : p.Prime) (hd : p ∣ n) :
    5 ≤ p := by
  have h2 : p ≠ 2 := by
    rintro rfl
    exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) hd (by decide) hc
  have h3 : p ≠ 3 := by
    rintro rfl
    exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3) hd (by decide) hc
  have h := hp.odd_of_ne_two h2
  rw [Nat.odd_iff] at h
  have := hp.two_le
  omega

private lemma five_floor (hc : n.Coprime 6) (hd : 5 ∣ n) : 2 * (n/5) ≤ bound n := by
  have hm : 5 ∈ secondPrimes n := mem_filter.mpr
    ⟨Nat.prime_five.mem_primeFactors hd (NeZero.ne _),by decide⟩
  have ht := third_identity (show (secondPrimes n).Nonempty from ⟨5,hm⟩)
  have hl := (secondPrimes n).min'_le 5 hm
  have hp := Nat.prime_of_mem_primeFactors
    (mem_filter.mp ((secondPrimes n).min'_mem ⟨5,hm⟩)).1
  have hcmp := Nat.div_le_div_left (a := n) hl hp.pos
  rw [bound_of_coprime hc]
  omega

private lemma support_five (hc : n.Coprime 6) (hd : 5 ∣ n)
    (htr : ∃ x ∈ row hd A 0, ∃ y ∈ row hd A 0, x+y ∈ row hd A 0)
    (hdis : ∀ i : ZMod 5, i ≠ 0 → Disjoint (row hd A 0) (row hd A i - row hd A i)) :
    #A ≤ bound n := by
  let I := (univ : Finset (ZMod 5)).erase 0
  have hI : #I = 4 := by decide
  have hsum := sum_le_sum (s := I) (fun i hi =>
    (support_row hc hd htr i (hdis i (mem_erase.mp hi).1)).2)
  rw [sum_add_distrib,sum_const,← mul_sum,sum_const,hI,smul_eq_mul,smul_eq_mul] at hsum
  have ha : #(row hd A 0) + ∑ i ∈ I, #(row hd A i) = #A := by
    have h := sum_card_fiberwise_eq_card_filter A univ (ZMod.castHom hd (ZMod 5))
    rw [filter_true_of_mem (fun _ _ => mem_univ _),← add_sum_erase _ _ (mem_univ 0)] at h
    exact h
  have := five_floor hc hd
  omega

/-- Only the prime support of the entries of the occupied zero row
matters. Other entries may be divisible by many primes. -/
theorem single_test_upper [NeZero p] (hc : n.Coprime 6) (hf : Free A)
    (hp : p.Prime) (hd : p ∣ n)
    (htr : ∃ x ∈ row hd A 0, ∃ y ∈ row hd A 0, x+y ∈ row hd A 0)
    (ht : ∀ z ∈ A, p ∣ z.val → ∀ q ∈ n.primeFactors, q ∣ z.val → p = q) :
    #A ≤ bound n := by
  have hdis (i : ZMod p) (hi : i ≠ 0) :
      Disjoint (row hd A 0) (row hd A i - row hd A i) := by
    refine disjoint_left.mpr fun z hz hh => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hh
    obtain ⟨hz,hz'⟩ := mem_filter.mp hz
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at hz'
    have he := hf v (mem_filter.mp hv).1 _ hz
      (by rw [add_sub_cancel]; exact (mem_filter.mp hu).1)
    obtain ⟨q,hq,hg,hqn⟩ := Nat.Prime.not_coprime_iff_dvd.mp he
    obtain ⟨hqv,hqz⟩ := Nat.dvd_gcd_iff.mp hg
    have heq := ht _ hz hz' q (hq.mem_primeFactors hqn (NeZero.ne n)) hqz
    apply hi
    rw [← (mem_filter.mp hv).2,ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
    exact heq.symm ▸ hqv
  rcases (five_le_prime hc hp hd).eq_or_lt with h|h
  · subst p
    exact support_five hc hd htr hdis
  exact support_upper hc hd h htr hdis

/-- A free set of size above the bound has a label divisible by two
different primes dividing the order. -/
theorem thin_support_upper (hc : n.Coprime 6) (hf : Free A)
    (ht : ∀ z ∈ A, ∀ p ∈ n.primeFactors, ∀ q ∈ n.primeFactors,
      p ∣ z.val → q ∣ z.val → p = q) :
    #A ≤ bound n := by
  by_cases h : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A
  swap
  · push Not at h
    exact ordinary_upper hc h
  obtain ⟨x,hx,y,hy,hz⟩ := h
  obtain ⟨p,hp,hg,hd⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf _ hx _ hy hz)
  have : NeZero p := ⟨hp.ne_zero⟩
  obtain ⟨hpx,hpy⟩ := Nat.dvd_gcd_iff.mp hg
  have hm {z : ZMod n} (h : z ∈ A) (hdz : p ∣ z.val) : z ∈ row hd A 0 := by
    refine mem_filter.mpr ⟨h,?_⟩
    rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
  refine single_test_upper hc hf hp hd ⟨x,hm hx hpx,y,hm hy hpy,hm hz ?_⟩ ?_
  · rw [ZMod.val_add,Nat.dvd_mod_iff hd]
    exact Nat.dvd_add hpx hpy
  · intro z hz hd' q hq hqz
    exact ht z hz p (hp.mem_primeFactors hd (NeZero.ne n)) q hq hd' hqz

theorem single_prime_upper (hc : n.Coprime 6) (h : #n.primeFactors ≤ 1)
    (hf : Free A) : #A ≤ bound n := by
  apply thin_support_upper hc hf
  exact fun _ _ _ hp _ hq _ _ => card_le_one.mp h _ hp _ hq

theorem semiprime_upper (hc : n.Coprime 6) (hp : p.Prime) (hq : q.Prime)
    (he : n = p*q) (hf : Free A) : #A ≤ bound n := by
  have hd : p ∣ n := he ▸ dvd_mul_right _ _
  have hd' : q ∣ n := he ▸ dvd_mul_left _ _
  have primes {r : ℕ} (hr : r.Prime) (hd : r ∣ n) : r = p ∨ r = q := by
    rw [he] at hd
    exact (hr.dvd_mul.mp hd).imp (Nat.prime_dvd_prime_iff_eq hr hp).mp
      (Nat.prime_dvd_prime_iff_eq hr hq).mp
  by_cases h0 : (0 : ZMod n) ∈ A
  swap
  · apply thin_support_upper hc hf
    intro z hz r hr s hs hrz hsz
    by_contra hne
    have hrs : r * s = n := by
      rcases primes (Nat.prime_of_mem_primeFactors hr) (Nat.dvd_of_mem_primeFactors hr)
        with h | h <;>
        rcases primes (Nat.prime_of_mem_primeFactors hs) (Nat.dvd_of_mem_primeFactors hs)
          with h' | h' <;> rw [h,h'] at hne ⊢ <;>
          first | contradiction | exact he.symm | exact (mul_comm ..).trans he.symm
    have hcop := (Nat.coprime_primes (Nat.prime_of_mem_primeFactors hr)
      (Nat.prime_of_mem_primeFactors hs)).mpr hne
    have hdiv := hcop.mul_dvd_of_dvd_of_dvd hrz hsz
    rw [hrs] at hdiv
    exact h0 ((ZMod.val_eq_zero z).mp (Nat.eq_zero_of_dvd_of_lt hdiv z.val_lt) ▸ hz)
  have : NeZero p := ⟨hp.ne_zero⟩
  have : NeZero q := ⟨hq.ne_zero⟩
  have hs : A ⊆ (univ.filter fun x => ZMod.castHom hd (ZMod p) x = 0) ∪
      (univ.filter fun x => ZMod.castHom hd' (ZMod q) x = 0) := by
    intro x hx
    obtain ⟨r,hr,hg,hrn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf _ hx _ h0 (by simpa))
    have h := (Nat.dvd_gcd_iff.mp hg).1
    simp only [mem_union,mem_filter,mem_univ,true_and,ZMod.castHom_apply,ZMod.cast_eq_val,
      ZMod.natCast_eq_zero_iff]
    rcases primes hr hrn with h' | h'
    · exact Or.inl (h' ▸ h)
    · exact Or.inr (h' ▸ h)
  have hle := (card_le_card hs).trans (card_union_le ..)
  rw [card_cast_fiber hd,card_cast_fiber hd'] at hle
  have hp5 := five_le_prime hc hp hd
  have hq5 := five_le_prime hc hq hd'
  by_cases h5 : 5 ∣ n
  · have := Nat.div_le_div_left (a := n) hp5 (by decide)
    have := Nat.div_le_div_left (a := n) hq5 (by decide)
    have := five_floor hc h5
    omega
  have hp6 : 6 ≤ p := by by_contra! h; exact h5 (by rwa [show p = 5 by omega] at hd)
  have hq6 : 6 ≤ q := by by_contra! h; exact h5 (by rwa [show q = 5 by omega] at hd')
  have := Nat.div_le_div_left (a := n) hp6 (by decide)
  have := Nat.div_le_div_left (a := n) hq6 (by decide)
  exact upper_of_three_mul hc (by omega)

end CoprimeOdd
