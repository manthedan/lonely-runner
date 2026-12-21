module

public import TwoGrids.Interval
public import TwoGrids.Sieve

/-! Order the grids by length. The overlap parameter s only needs the two
inequalities a*s ≤ n and b*s ≤ m. -/
@[expose] public section

namespace TwoGrids

variable {a b m n D s : ℕ}

theorem contained (ha : 0 < a) (hb : 0 < b) (hm : m < D) (h : b*n ≤ m) :
    Win a (a*b) m n D := by
  have hp : (0 : ℝ) < a := by positivity
  refine ⟨1/a, ?_, ?_⟩
  · rw [mul_one_div, div_self hp.ne']
    apply safe_window le_rfl
    simpa using (show (m : ℝ)+1 ≤ D by exact_mod_cast hm)
  · rw [Nat.cast_mul, mul_comm (a : ℝ), mul_assoc, mul_one_div, div_self hp.ne', mul_one]
    apply safe_window (by exact_mod_cast hb)
    rw [mul_comm]
    exact_mod_cast h.trans_lt hm

theorem one_extra (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b)
    (hn : 0 < n) (hm : n ≤ m) (has : a*s ≤ n) (hbs : b*s ≤ m)
    (hs : s+1 = n) (hl : a*(m+2) < n*(m+2) + a*(n+1)) :
    Win a b m n (m+2) := by
  by_cases h : n = 1
  · subst h
    by_cases e : a = 1
    · subst a
      rcases le_or_gt b 1 with h | h
      · simpa using (contained (a := 1) (by decide) hb (by omega : m < m+2)
          (by omega : b*1 ≤ m))
      · exact win_interval (by decide) h hm le_rfl (Or.inr rfl) (by omega)
    · have h₁ : 2 ≤ a := by omega
      have h₂ : a*m < m+2 := by nlinarith
      have h₃ : m = 1 := by nlinarith
      subst m
      have : a = 2 := by omega
      subst a
      by_cases h : 3 ≤ b
      · exact (win_lift hb hc.symm (by decide : 1 < 1+2) (by omega : 1*(1+2)+b*(1+1) ≤ b*(1+2))).swap
      · have : b = 1 := by
          by_contra! e
          have : b = 2 := by omega
          subst b
          exact (by decide : ¬Nat.Coprime 2 2) hc
        subst b
        exact win_unit (q := 3) (by decide) (by decide) (by decide) (by decide)
  have hs' : 1 ≤ s := by omega
  by_cases e : a = 1
  · subst a
    have hbn : b*n ≤ 2*m := by nlinarith [Nat.mul_le_mul_left b hs']
    obtain ⟨q,hq,hu,ne⟩ : ∃ q, m < q ∧ q ≤ m+2 ∧ b*n ≠ q := by
      by_cases h : b*n = m+1
      · exact ⟨m+2,by omega⟩
      · exact ⟨m+1,by omega⟩
    refine win_ratio (by omega : 0 < q) hu (avoid_coprime (Nat.coprime_one_right _) hq) ?_
    intro j hj jn dv
    have hle := Nat.le_of_dvd (Nat.mul_pos hb hj) dv
    rcases jn.eq_or_lt with rfl | hlt
    · exact ne (Nat.eq_of_dvd_of_lt_two_mul (Nat.mul_pos hb hj).ne' dv (by omega))
    · have := Nat.mul_le_mul_left b (show j ≤ s by omega)
      omega
  · have h₂ : 2 ≤ a := by omega
    have h₃ : s = 1 := by nlinarith
    subst s
    have : a = 2 := by omega
    subst a
    obtain ⟨q,hq,hu,hc⟩ := odd_candidate m
    refine win_ratio (by omega : 0 < q) hu (avoid_coprime hc hq) ?_
    intro j hj jn dv
    have e : q ∣ b := by
      rcases (show j = 1 ∨ j = 2 by omega) with rfl | rfl
      · simpa using dv
      · exact hc.dvd_of_dvd_mul_right dv
    have := Nat.le_of_dvd hb e
    omega

theorem ordered (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b)
    (hn : 0 < n) (hm : n ≤ m) (has : a*s ≤ n) (hbs : b*s ≤ m)
    (hD : D+s = m+n+1) : Win a b m n D := by
  have hs : s ≤ n := by nlinarith
  have hmd : m < D := by omega
  by_cases h : s = n
  · subst s
    have : a = 1 := by nlinarith
    subst a
    simpa using contained (by decide : 0 < 1) hb hmd hbs
  by_cases hl : n*D + a*(n+1) ≤ a*D
  · exact win_lift ha hc hmd hl
  by_cases h₁ : s+1 = n
  · have : D = m+2 := by omega
    subst D
    exact one_extra ha hb hc hn hm has hbs h₁ (by omega)
  have hd : m+3 ≤ D := by omega
  have hn' : 2 ≤ n := by omega
  have hu : a ≤ 2*n := by
    by_contra! e
    have : s = 0 := by by_contra! ne; nlinarith [show 1 ≤ s by omega]
    subst s
    have hD' : D = m+n+1 := by omega
    subst D
    nlinarith [Nat.mul_le_mul_right m (show 2*n+1 ≤ a by omega)]
  rcases lt_trichotomy b a with hba | hba | hab
  · have hL : 2*s ≤ n := by nlinarith [show 2 ≤ a by omega]
    exact sieve_win ha hb hc hn' hm hu (Or.inl hba) has hD hL hd (by omega)
  · subst b
    have := (Nat.coprime_self a).mp hc
    subst a
    exact win_unit (q := D) hm hmd le_rfl (by simp)
  · by_cases he : 2*n ≤ D
    · exact win_interval ha hab (by omega) (by omega) (Or.inl hd) he
    have hs2 : 2 ≤ s := by omega
    have hb' : 2*b ≤ n := by
      obtain ⟨k,rfl⟩ : ∃ k, b = k+1 := ⟨b-1,by omega⟩
      nlinarith only [hbs, hD, he, Nat.mul_le_mul_left k hs2]
    by_cases h2 : b = 2
    · subst b
      have : a = 1 := by omega
      subst a
      obtain ⟨q,hq,hu,hc⟩ := odd_candidate m
      exact win_unit hm hq (by omega) (by simpa using hc)
    have hL : 2*s ≤ n := by nlinarith [show 3 ≤ b by omega]
    exact sieve_win ha hb hc hn' hm hu (Or.inr hb') has hD hL hd (by omega)

end TwoGrids
