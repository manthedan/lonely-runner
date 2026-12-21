module

public import OddNormalCoverings.MultiplesAux

/-! # The union of multiples of two distinct prime factors -/

@[expose] public section
open Finset

namespace OddNormalCoverings

variable {n p q : ℕ} [NeZero n]

private theorem mem_multiples (x : ZMod n) : x ∈ multiples n p ↔ p ∣ x.val := by
  simp [multiples]

private theorem mult_zero (hp : p ∣ n) (x : ZMod n) :
    x ∈ multiples n p ↔ ZMod.castHom hp (ZMod p) x = 0 := by
  rw [mem_multiples, ZMod.castHom_apply, ZMod.cast_eq_val, ZMod.natCast_eq_zero_iff]

private theorem mult_symm (hp : p ∣ n) : Symmetric (multiples n p) := by
  intro x hx
  rwa [mult_zero hp, map_neg, neg_eq_zero, ← mult_zero]

theorem mult_card (hp : p ∣ n) : (multiples n p).card = n / p := by
  have : NeZero p := ⟨(Nat.pos_of_dvd_of_pos hp (NeZero.pos n)).ne'⟩
  rw [← card_cast_fiber hp 0]
  congr 1
  ext x
  rw [mem_filter, mult_zero hp]
  exact (and_iff_right (mem_univ x)).symm

private theorem mult_add (hp : p ∣ n) (x y : ZMod n)
    (hx : x ∈ multiples n p) (hz : x + y ∈ multiples n p) : y ∈ multiples n p := by
  rw [mult_zero hp] at hx hz ⊢
  rwa [map_add, hx, zero_add] at hz

private theorem two_factors_free (hp : p ∣ n) (hq : q ∣ n) (hp' : 1 < p) (hq' : 1 < q) :
    Free (multiples n p ∪ multiples n q) := by
  intro x hx y hy hz hc
  have bad {r : ℕ} (hr : r ∣ n) (hr' : 1 < r) (hx : x ∈ multiples n r) (hy : y ∈ multiples n r) :
      False :=
    Nat.not_coprime_of_dvd_of_dvd hr'
      (Nat.dvd_gcd ((mem_multiples x).mp hx) ((mem_multiples y).mp hy)) hr hc
  rcases mem_union.mp hx with hx | hx <;> rcases mem_union.mp hy with hy | hy
  · exact bad hp hp' hx hy
  · rcases mem_union.mp hz with hz | hz
    · exact bad hp hp' hx (mult_add hp x y hx hz)
    · exact bad hq hq' (mult_add hq y x hy (add_comm x y ▸ hz)) hy
  · rcases mem_union.mp hz with hz | hz
    · exact bad hp hp' (mult_add hp y x hy (add_comm x y ▸ hz)) hy
    · exact bad hq hq' hx (mult_add hq x y hx hz)
  · exact bad hq hq' hx hy

theorem two_factors_result (hp : p ∣ n) (hq : q ∣ n)
    (hp' : p.Prime) (hq' : q.Prime) (h : p ≠ q) :
    Symmetric (multiples n p ∪ multiples n q) ∧ Free (multiples n p ∪ multiples n q) ∧
      (multiples n p ∪ multiples n q).card = n / p + (p - 1) * (n / (p*q)) := by
  refine ⟨?_, two_factors_free hp hq hp'.one_lt hq'.one_lt, ?_⟩
  · intro x hx
    exact mem_union.mpr ((mem_union.mp hx).imp (mult_symm hp x) (mult_symm hq x))
  · have hc := (Nat.coprime_primes hp' hq').mpr h
    have hpq := hc.mul_dvd_of_dvd_of_dvd hp hq
    have he : multiples n p ∩ multiples n q = multiples n (p*q) := by
      ext x
      rw [mem_inter, mem_multiples, mem_multiples, mem_multiples]
      exact ⟨fun h => hc.mul_dvd_of_dvd_of_dvd h.1 h.2,
        fun h => ⟨(dvd_mul_right p q).trans h, (dvd_mul_left q p).trans h⟩⟩
    have hu := card_union_add_card_inter (multiples n p) (multiples n q)
    rw [he, mult_card hpq, mult_card hp, mult_card hq] at hu
    have hdiv : p * (n / (p*q)) = n / q := by
      rw [mul_comm p q, ← Nat.div_div_eq_div_mul, Nat.mul_div_cancel']
      exact (Nat.dvd_div_iff_mul_dvd hq).mpr (mul_comm p q ▸ hpq)
    have hle : n / (p*q) ≤ n / q := by
      rw [← hdiv]
      exact Nat.le_mul_of_pos_left _ hp'.pos
    rw [Nat.sub_one_mul, hdiv]
    omega

end OddNormalCoverings
