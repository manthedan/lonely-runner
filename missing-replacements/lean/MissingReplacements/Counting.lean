module

public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.Totient
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Tactic.Choose
public import Mathlib.Tactic.Linarith

/-! Count the samples lost to one speed. All estimates here use natural numbers. -/

@[expose] public section

namespace MissingReplacements
open Finset

/-- A hit with positive offset e, after clearing the time denominator. -/
def Hit (n d D r p i e : ℕ) : Prop :=
  0 < e ∧ n * e ≤ r ∧ d ∣ r * p + e ∧
    r * i ≤ D * n * e + D * d ∧ D * n * e ≤ r * i + D * d

theorem Hit.gcd_dvd {n d D r p i e : ℕ} (h : Hit n d D r p i e) :
    d.gcd r ∣ e :=
  (Nat.dvd_add_iff_right (dvd_mul_of_dvd_left (Nat.gcd_dvd_right d r) p)).mpr
    ((Nat.gcd_dvd_left d r).trans h.2.2.1)

/-- A congruence fixes p within each consecutive block of length d / gcd(d,r). -/
theorem residue_unique {d r p q e : ℕ} (hd : 0 < d)
    (hp : d ∣ r * p + e) (hq : d ∣ r * q + e)
    (hb : p / (d / d.gcd r) = q / (d / d.gcd r)) : p = q := by
  have h : r * p + e ≡ r * q + e [MOD d] :=
    (Nat.mod_eq_zero_of_dvd hp).trans (Nat.mod_eq_zero_of_dvd hq).symm
  have hm : p % (d / d.gcd r) = q % (d / d.gcd r) :=
    (h.add_right_cancel' e).cancel_left_div_gcd hd
  have hh := Nat.mod_add_div p (d / d.gcd r)
  rw [hb, hm, Nat.mod_add_div] at hh
  exact hh.symm

theorem index_le {r i j a b : ℕ} (hr : 0 < r)
    (hi : r * i ≤ a + b) (hj : a ≤ r * j + b)
    (hm : i ≡ j [MOD 2 * b / r + 1]) : i ≤ j := by
  by_contra! h
  have hd := (Nat.modEq_iff_dvd' h.le).mp hm.symm
  have hl := Nat.le_of_dvd (Nat.sub_pos_of_lt h) hd
  have ht := (Nat.lt_mul_div_succ (2 * b) hr).trans_le (Nat.mul_le_mul_left r hl)
  rw [Nat.mul_sub] at ht
  omega

/-- Encode a hit by e/h, the block of p, and i modulo the integer interval bound. -/
theorem hit_card {n d D r : ℕ} (hn : 0 < n) (hd : 0 < d) (hr : 0 < r)
    (S : Finset (ℕ × ℕ))
    (hs : ∀ x ∈ S, x.1 < d ∧ ∃ e, Hit n d D r x.1 x.2 e) :
    n * S.card ≤ 2 * (D * d) + r := by
  let h := d.gcd r
  let B := 2 * (D * d) / r + 1
  have hh : 0 < h := Nat.gcd_pos_of_pos_left r hd
  have heq : h * (d / h) = d := Nat.mul_div_cancel' (Nat.gcd_dvd_left d r)
  have hdiv : 0 < d / h := Nat.div_pos (Nat.le_of_dvd hd (Nat.gcd_dvd_left d r)) hh
  choose! e he using fun x hx => (hs x hx).2
  have hcard : S.card ≤ ((Icc 1 (r / n / h)) ×ˢ (range h ×ˢ range B)).card := by
    apply card_le_card_of_injOn (fun x => (e x / h, x.1 / (d / h), x.2 % B))
    · intro x hx
      have hx' := he x hx
      refine mem_product.mpr ⟨mem_Icc.mpr ⟨?_, ?_⟩, mem_product.mpr
        ⟨mem_range.mpr ?_, mem_range.mpr (Nat.mod_lt _ (Nat.succ_pos _))⟩⟩
      · exact Nat.div_pos (Nat.le_of_dvd hx'.1 hx'.gcd_dvd) hh
      · apply Nat.div_le_div_right
        rw [Nat.le_div_iff_mul_le hn, mul_comm]
        exact hx'.2.1
      · rw [Nat.div_lt_iff_lt_mul hdiv, heq]
        exact (hs x hx).1
    · intro x hx y hy hxy
      obtain ⟨he', hp, hi⟩ := Prod.mk.inj hxy |>.imp_right Prod.mk.inj
      have hx' := he x hx
      have hy' := he y hy
      have ee : e x = e y := by
        calc
          e x = e x / h * h := (Nat.div_mul_cancel hx'.gcd_dvd).symm
          _ = e y := by rw [he', Nat.div_mul_cancel hy'.gcd_dvd]
      rw [ee] at hx'
      exact Prod.ext (residue_unique hd hx'.2.2.1 hy'.2.2.1 hp)
        (le_antisymm (index_le hr hx'.2.2.2.1 hy'.2.2.2.2 hi)
          (index_le hr hy'.2.2.2.1 hx'.2.2.2.2 hi.symm))
  rw [card_product, card_product, card_range, card_range, Nat.card_Icc,
    Nat.add_sub_cancel, ← mul_assoc] at hcard
  calc
    n * S.card ≤ n * (r / n * B) := Nat.mul_le_mul_left n
      (hcard.trans (Nat.mul_le_mul_right B (Nat.div_mul_le_self _ _)))
    _ ≤ r * B := by rw [← mul_assoc]; exact Nat.mul_le_mul_right B (Nat.mul_div_le _ _)
    _ ≤ 2 * (D * d) + r := by
      unfold B
      rw [mul_add, mul_one]
      exact Nat.add_le_add_right (Nat.mul_div_le _ _) _

end MissingReplacements
