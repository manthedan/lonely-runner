module

public import TwoGrids.Phase

/-! Rational witnesses for short intervals left by the sieve. -/
@[expose] public section

namespace TwoGrids

variable {a b m n D : ℕ}

/-- Reduce the period of a single step by its common divisor with q. -/
theorem avoid_order {q : ℕ} (hq : 0 < q) (h : n < q / q.gcd b) : Avoid q b n := by
  have hp := Nat.gcd_pos_of_pos_left b hq
  have hc := Nat.coprime_div_gcd_div_gcd hp
  intro j hj jn dv
  apply avoid_coprime hc h j hj jn
  apply Nat.dvd_of_mul_dvd_mul_left hp
  rwa [Nat.mul_div_cancel' (Nat.gcd_dvd_left q b), ← mul_assoc,
    Nat.mul_div_cancel' (Nat.gcd_dvd_right q b)]

theorem odd_candidate (m : ℕ) : ∃ q, m < q ∧ q ≤ m+2 ∧ q.Coprime 2 := by
  by_cases h : m % 2 = 0
  · exact ⟨m+1,by omega,by omega,Nat.coprime_two_right.mpr (Nat.odd_iff.mpr (by omega))⟩
  · exact ⟨m+2,by omega,by omega,Nat.coprime_two_right.mpr (Nat.odd_iff.mpr (by omega))⟩

theorem three_two (hm : 3 ≤ m) : Win 3 2 m 3 (m+3) := by
  by_cases h : m ≤ 5
  · interval_cases m
    · exact win_unit (q := 5) (by decide) (by decide) (by decide) (by decide)
    · exact win_unit (q := 5) (by decide) (by decide) (by decide) (by decide)
    · exact win_unit (q := 7) (by decide) (by decide) (by decide) (by decide)
  obtain ⟨q,hq,hu,hc⟩ : ∃ q, m < q ∧ q ≤ m+2 ∧ q.Coprime 3 := by
    by_cases e : 3 ∣ m+1
    · exact ⟨m+2,by omega,by omega, (Nat.prime_three.coprime_iff_not_dvd.mpr (by omega)).symm⟩
    · exact ⟨m+1,by omega,by omega, (Nat.prime_three.coprime_iff_not_dvd.mpr e).symm⟩
  apply win_ratio (by omega : 0 < q) (by omega) (avoid_coprime hc hq)
  intro j hj jn dv
  have := Nat.le_of_dvd (by omega : 0 < 2*j) dv
  omega

/-- The first phase has order q, and the second has order greater than n. -/
def Candidate (a b m n q : ℕ) : Prop :=
  m < q ∧ q ≤ m+n+1 ∧ q.Coprime a ∧ n < q / q.gcd b

/-- A product lower bound gives a slightly enlarged table covering all residual cases. -/
theorem table (hn : n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 8) (hm : n ≤ m)
    (ha : n < a) (hb : b < a) (hu : a ≤ 2*n) (hc : a.Coprime b)
    (hl : a*m < n*(m+n+1))
    (hp : (if n = 2 then 6 else if n ≤ 4 then 30 else 210) ≤ a*b) :
    Win a b m n (m+n+1) := by
  suffices ∃ q, Candidate a b m n q by
    obtain ⟨q,hq,hD,h₁,h₂⟩ := this
    exact win_ratio (by omega : 0 < q) hD (avoid_coprime h₁ hq) (avoid_order (by omega) h₂)
  have he : a*b < a*a := Nat.mul_lt_mul_of_pos_left hb (by omega)
  rcases hn with rfl | rfl | rfl | rfl
  · interval_cases a <;> norm_num at hp hl
    · have : b = 2 := by omega
      subst b
      by_cases h : m ≤ 4
      · exact ⟨5,⟨by omega,by omega,by decide,by decide⟩⟩
      · exact ⟨7,⟨by omega,by omega,by decide,by decide⟩⟩
    · have : b = 2 ∨ b = 3 := by omega
      rcases this with rfl | rfl
      · exact False.elim ((by decide : ¬Nat.Coprime 4 2) hc)
      · exact ⟨5,⟨by omega,by omega,by decide,by decide⟩⟩
  · have : 6 ≤ a := by norm_num at hp; nlinarith
    have : a = 6 := by omega
    subst a
    norm_num at hp hl
    have : b = 5 := by omega
    subst b
    exact ⟨7,⟨by omega,by omega,by decide,by decide⟩⟩
  · have : 6 ≤ a := by norm_num at hp; nlinarith
    interval_cases a <;> norm_num at hp hl
    · have : b = 5 := by omega
      subst b
      by_cases h : m ≤ 6
      · exact ⟨7,⟨by omega,by omega,by decide,by decide⟩⟩
      · exact ⟨11,⟨by omega,by omega,by decide,by decide⟩⟩
    · have : b = 5 ∨ b = 6 := by omega
      rcases this with rfl | rfl
      · by_cases h : m ≤ 5
        · exact ⟨6,⟨by omega,by omega,by decide,by decide⟩⟩
        · exact ⟨8,⟨by omega,by omega,by decide,by decide⟩⟩
      · by_cases h : m = 4
        · exact ⟨5,⟨by omega,by omega,by decide,by decide⟩⟩
        · exact ⟨10,⟨by omega,by omega,by decide,by decide⟩⟩
    · have : b = 4 ∨ b = 5 ∨ b = 6 ∨ b = 7 := by omega
      rcases this with rfl | rfl | rfl | rfl
      · exact False.elim ((by decide : ¬Nat.Coprime 8 4) hc)
      · exact ⟨7,⟨by omega,by omega,by decide,by decide⟩⟩
      · exact False.elim ((by decide : ¬Nat.Coprime 8 6) hc)
      · exact ⟨5,⟨by omega,by omega,by decide,by decide⟩⟩
  · have : 15 ≤ a := by norm_num at hp; nlinarith
    interval_cases a <;> norm_num at hp hl
    · have : b = 14 := by omega
      subst b
      exact ⟨11,⟨by omega,by omega,by decide,by decide⟩⟩
    · have : b = 14 ∨ b = 15 := by omega
      rcases this with rfl | rfl
      · exact False.elim ((by decide : ¬Nat.Coprime 16 14) hc)
      · exact ⟨11,⟨by omega,by omega,by decide,by decide⟩⟩

end TwoGrids
