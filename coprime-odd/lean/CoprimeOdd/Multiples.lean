module

public import CoprimeOdd.MultiplesAux

/-! # Constructions at multiples of two or three

A sum relation among three points each divisible by one of two fixed
factors forces one factor to divide all three. At multiples of nine a
different construction uses four residue classes.
-/

@[expose] public section
open Finset

namespace CoprimeOdd

variable {n p q : ℕ} [NeZero n]

private def multSet (p n : ℕ) [NeZero n] : Finset (ZMod n) :=
  univ.filter (fun x => p ∣ x.val)

private theorem mem_multSet (x : ZMod n) : x ∈ multSet p n ↔ p ∣ x.val := by
  simp [multSet]

private theorem mult_zero (hp : p ∣ n) (x : ZMod n) :
    x ∈ multSet p n ↔ ZMod.castHom hp (ZMod p) x = 0 := by
  rw [mem_multSet, ZMod.castHom_apply, ZMod.cast_eq_val, ZMod.natCast_eq_zero_iff]

private theorem mult_symm (hp : p ∣ n) : Symmetric (multSet p n) := by
  intro x hx
  rwa [mult_zero hp, map_neg, neg_eq_zero, ← mult_zero]

private theorem mult_card (hp : p ∣ n) : (multSet p n).card = n / p := by
  have : NeZero p := ⟨(Nat.pos_of_dvd_of_pos hp (NeZero.pos n)).ne'⟩
  rw [← card_cast_fiber hp 0]
  congr 1
  ext x
  rw [mem_filter, mult_zero hp]
  exact (and_iff_right (mem_univ x)).symm

private theorem one_factor (hp : p ∣ n) (hp' : 1 < p) :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = n / p := by
  refine ⟨multSet p n, mult_symm hp, ?_, mult_card hp⟩
  intro x hx y hy _
  exact Nat.not_coprime_of_dvd_of_dvd hp'
    (Nat.dvd_gcd ((mem_multSet x).mp hx) ((mem_multSet y).mp hy)) hp

private theorem mult_add (hp : p ∣ n) (x y : ZMod n)
    (hx : x ∈ multSet p n) (hz : x + y ∈ multSet p n) : y ∈ multSet p n := by
  rw [mult_zero hp] at hx hz ⊢
  rwa [map_add, hx, zero_add] at hz

private theorem two_factors_free (hp : p ∣ n) (hq : q ∣ n) (hp' : 1 < p) (hq' : 1 < q) :
    Free (multSet p n ∪ multSet q n) := by
  intro x hx y hy hz hc
  have bad {r : ℕ} (hr : r ∣ n) (hr' : 1 < r) (hx : x ∈ multSet r n) (hy : y ∈ multSet r n) :
      False :=
    Nat.not_coprime_of_dvd_of_dvd hr'
      (Nat.dvd_gcd ((mem_multSet x).mp hx) ((mem_multSet y).mp hy)) hr hc
  rcases mem_union.mp hx with hx | hx <;> rcases mem_union.mp hy with hy | hy
  · exact bad hp hp' hx hy
  · rcases mem_union.mp hz with hz | hz
    · exact bad hp hp' hx (mult_add hp x y hx hz)
    · exact bad hq hq' (mult_add hq y x hy (add_comm x y ▸ hz)) hy
  · rcases mem_union.mp hz with hz | hz
    · exact bad hp hp' (mult_add hp y x hy (add_comm x y ▸ hz)) hy
    · exact bad hq hq' hx (mult_add hq x y hx hz)
  · exact bad hq hq' hx hy

private theorem two_factors (hp : p ∣ n) (hq : q ∣ n)
    (hp' : p.Prime) (hq' : q.Prime) (h : p ≠ q) :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = n / p + (p - 1) * (n / (p*q)) := by
  refine ⟨_, ?_, two_factors_free hp hq hp'.one_lt hq'.one_lt, ?_⟩
  · intro x hx
    exact mem_union.mpr ((mem_union.mp hx).imp (mult_symm hp x) (mult_symm hq x))
  · have hc := (Nat.coprime_primes hp' hq').mpr h
    have hpq := hc.mul_dvd_of_dvd_of_dvd hp hq
    have he : multSet p n ∩ multSet q n = multSet (p*q) n := by
      ext x
      rw [mem_inter, mem_multSet, mem_multSet, mem_multSet]
      exact ⟨fun h => hc.mul_dvd_of_dvd_of_dvd h.1 h.2,
        fun h => ⟨(dvd_mul_right p q).trans h, (dvd_mul_left q p).trans h⟩⟩
    have hu := card_union_add_card_inter (multSet p n) (multSet q n)
    rw [he, mult_card hpq, mult_card hp, mult_card hq] at hu
    have hdiv : p * (n / (p*q)) = n / q := by
      rw [mul_comm p q, ← Nat.div_div_eq_div_mul, Nat.mul_div_cancel']
      exact (Nat.dvd_div_iff_mul_dvd hq).mpr (mul_comm p q ▸ hpq)
    have hle : n / (p*q) ≤ n / q := by
      rw [← hdiv]
      exact Nat.le_mul_of_pos_left _ hp'.pos
    rw [Nat.sub_one_mul, hdiv]
    omega

private def pattern : Finset (ZMod 9) := {1,3,6,8}

private theorem nine (h9 : 9 ∣ n) :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = 4 * (n / 9) := by
  let f := ZMod.castHom h9 (ZMod 9)
  refine ⟨univ.filter (fun x => f x ∈ pattern), ?_, ?_, ?_⟩
  · intro x hx
    have hs : ∀ i ∈ pattern, -i ∈ pattern := by decide
    exact mem_filter.mpr ⟨mem_univ _, by rw [map_neg]; exact hs _ (mem_filter.mp hx).2⟩
  · intro x hx y hy hz
    have he : ∀ i ∈ pattern, ∀ j ∈ pattern, i+j ∈ pattern → 3 ∣ i.val ∧ 3 ∣ j.val := by
      decide
    have hxy := he _ (mem_filter.mp hx).2 _ (mem_filter.mp hy).2
      (by rw [← map_add]; exact (mem_filter.mp hz).2)
    have hd (z : ZMod n) (hz : 3 ∣ (f z).val) : 3 ∣ z.val := by
      unfold f at hz
      rwa [ZMod.castHom_apply, ZMod.cast_eq_val, ZMod.val_natCast,
        Nat.dvd_mod_iff (by decide : 3 ∣ 9)] at hz
    exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
      (Nat.dvd_gcd (hd x hxy.1) (hd y hxy.2)) (dvd_trans (by decide : 3 ∣ 9) h9)
  · rw [card_cast_filter h9 pattern, show pattern.card = 4 by decide]

theorem multiples_lower (n : ℕ) [NeZero n] (h : 2 ∣ n ∨ 3 ∣ n) :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = bound n := by
  unfold bound
  split_ifs with h2 ho h15 h9 hn h3
  · obtain ⟨hne, hmem⟩ := mem_erase.mp ((oddPrimes n).min'_mem ho)
    obtain ⟨hq, hqn, _⟩ := Nat.mem_primeFactors.mp hmem
    simpa using two_factors h2 hqn Nat.prime_two hq hne.symm
  · exact one_factor h2 (by decide)
  · simpa using two_factors (dvd_trans (by decide : 3 ∣ 15) h15)
      (dvd_trans (by decide : 5 ∣ 15) h15) Nat.prime_three Nat.prime_five (by decide)
  · exact nine h9
  · subst n
    exact one_factor (dvd_refl 3) (by decide)
  · have hn1 : n / 3 ≠ 1 := by
      intro hh
      apply hn
      rw [← Nat.mul_div_cancel' h3, hh, mul_one]
    have hq := Nat.minFac_prime hn1
    have hd := (Nat.dvd_div_iff_mul_dvd h3).mp (Nat.minFac_dvd (n/3))
    have hne : 3 ≠ (n/3).minFac := by
      intro he
      rw [← he] at hd
      exact h9 hd
    exact two_factors h3 ((dvd_mul_left _ _).trans hd) Nat.prime_three hq hne
  · exact False.elim (h.elim h2 h3)

end CoprimeOdd
