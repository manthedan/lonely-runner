module

public import TwoGrids.Short
public import TwoGrids.Long
public import TwoGrids.Exceptions

/-! Apply the two sieve bounds and close the small exceptional cases. -/
@[expose] public section

namespace TwoGrids

open Sieve

variable {a b m n D s w : ℕ}

theorem large_step_short (hn : 2 ≤ n) (hm : n ≤ m) (ha : n < a) (hb : b < a)
    (hu : a ≤ 2*n) (hc : a.Coprime b) (hl : a*m < n*(m+n+1))
    (hw : w ≤ 7) (hp : primorial w ≤ a*b) (hs : n+1 < width w) :
    Win a b m n (m+n+1) := by
  have he : a*b < 4*n^2 := by
    have h := Nat.mul_lt_mul_of_pos_left hb (by omega : 0 < a)
    nlinarith
  have aux : (n = 2 ∧ 6 ≤ a*b) ∨ ((n = 3 ∨ n = 4) ∧ 30 ≤ a*b) ∨ (n = 8 ∧ 210 ≤ a*b) := by
    interval_cases w <;> norm_num [width, primorial, primeBound] at hp hs
    all_goals try omega
    · right; right; constructor
      · by_contra! bad
        nlinarith only [he,hp,Nat.pow_le_pow_left (show n ≤ 7 by omega) 2]
      · assumption
    all_goals nlinarith only [he,hp,hs]
  apply table (by omega) hm ha hb hu hc hl
  split_ifs <;> omega

theorem small_step_short (hn : 2 ≤ n) (hm : n ≤ m) (ha : a ≤ n)
    (hab : b < a ∨ 2*b ≤ n) (has : a*s ≤ n)
    (hD : D+s = m+n+1) (hL : 2*s ≤ n) (hd : m+3 ≤ D)
    (hw : w ≤ 7) (hp : primorial w ≤ a*b) (hs : D < m + width w) :
    Win a b m n D := by
  have hb : b ≤ n := by omega
  have he : a*b ≤ n^2 := by rw [sq]; exact Nat.mul_le_mul ha hb
  have h₁ : s ≤ 1 := by
    by_contra! ht
    have h₂ : 2*a ≤ n := by nlinarith
    have h₃ : 2*b ≤ n := by omega
    have h₄ := Nat.mul_le_mul h₂ h₃
    have e : n+4 ≤ 2 * width w := by omega
    interval_cases w <;> norm_num [width, primorial, primeBound] at hp e <;>
      first | omega | nlinarith only [h₄, hp, e]
  have e : n < width w := by omega
  have aux : n = 3 ∧ 6 ≤ a*b ∧ w = 2 := by
    interval_cases w <;> norm_num [width, primorial, primeBound] at hp e
    all_goals try omega
    · exact ⟨by by_contra! bad; nlinarith [show n ≤ 2 by omega], hp, rfl⟩
    all_goals nlinarith only [he,hp,e]
  obtain ⟨rfl,hle,rfl⟩ := aux
  have ha3 : a = 3 := by
    by_contra! bad
    have : b ≤ 1 := by omega
    nlinarith
  subst a
  have hb2 : b = 2 := by omega
  subst b
  have : D = m+3 := by norm_num [width] at hs; omega
  subst D
  exact three_two hm

theorem sieve_win (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b)
    (hn : 2 ≤ n) (hm : n ≤ m) (hu : a ≤ 2*n) (hab : b < a ∨ 2*b ≤ n)
    (has : a*s ≤ n) (hD : D+s = m+n+1) (hL : 2*s ≤ n) (hd : m+3 ≤ D)
    (hl : a*D < n*D+a*(n+1)) : Win a b m n D := by
  let w := (a*b).primeFactors.card
  have hp := Nat.mul_pos ha hb
  have he : primorial w ≤ a*b := primorial_dvd_bound hp
  by_cases hw : 8 ≤ w
  · have hb' : b ≤ 2*n := by omega
    have u : a*b < 16*(D-m)^2 := by
      have e : n < 2*(D-m) := by omega
      nlinarith [Nat.mul_le_mul hu hb',Nat.mul_lt_mul_of_pos_left e (by omega : 0 < n)]
    obtain ⟨q,hq,hq',h⟩ := long_sieve hp hw (by omega : m ≤ D) u
    exact win_unit hm hq hq' h
  have hw' : w ≤ 7 := by omega
  by_cases hs : m + width w ≤ D
  · obtain ⟨q,hq,hq',h⟩ := short_sieve hp hw' hs
    exact win_unit hm hq hq' h
  rcases le_or_gt a n with h | h
  · exact small_step_short hn hm h hab has hD hL hd hw' he (by omega)
  · have hz : s = 0 := by by_contra! e; nlinarith [show 1 ≤ s by omega]
    have hD' : D = m+n+1 := by omega
    subst D
    exact large_step_short hn hm h (by omega) hu hc (by nlinarith) hw' he (by omega)

end TwoGrids
