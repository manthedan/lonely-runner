module

public import CoprimeOdd.WaveThirdsFourCount

/-! # Uniform arithmetic bounds for four primes at least seven -/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset

private lemma absolute_four {p q r s : ℝ} (hp : 7 ≤ p) (hq : 11 ≤ q)
    (hr : 13 ≤ r) (hs : 17 ≤ s) :
    45*(p*q+p*r+p*s+q*r+q*s+r*s-2*(p+q+r+s)+3) ≤ 2*p*q*r*s := by
  obtain ⟨a,ha,rfl⟩ := exists_nonneg_add_of_le hp
  obtain ⟨b,hb,rfl⟩ := exists_nonneg_add_of_le hq
  obtain ⟨c,hc,rfl⟩ := exists_nonneg_add_of_le hr
  obtain ⟨d,hd,rfl⟩ := exists_nonneg_add_of_le hs
  rw [← sub_nonneg]
  ring_nf
  positivity

private lemma relative_four {p q r s : ℝ} (hq : 11 ≤ q) (hr : 13 ≤ r) (hs : 17 ≤ s)
    (hd : p = 7 ∨ (p = 11 ∧ 13 ≤ q ∧ 17 ≤ r ∧ 19 ≤ s) ∨
      (13 ≤ p ∧ p+2 ≤ q ∧ q+2 ≤ r ∧ r+2 ≤ s)) :
    3*(p*q+p*r+p*s+q*r+q*s+r*s-2*(p+q+r+s)+3) ≤ q*r*s := by
  rw [← sub_nonneg]
  rcases hd with rfl | ⟨rfl,hq',hr',hs'⟩ | ⟨hp,hq',hr',hs'⟩
  · obtain ⟨b,hb,rfl⟩ := exists_nonneg_add_of_le hq
    obtain ⟨c,hc,rfl⟩ := exists_nonneg_add_of_le hr
    obtain ⟨d,hd,rfl⟩ := exists_nonneg_add_of_le hs
    ring_nf
    positivity
  · obtain ⟨b,hb,rfl⟩ := exists_nonneg_add_of_le hq'
    obtain ⟨c,hc,rfl⟩ := exists_nonneg_add_of_le hr'
    obtain ⟨d,hd,rfl⟩ := exists_nonneg_add_of_le hs'
    ring_nf
    positivity
  · obtain ⟨a,ha,rfl⟩ := exists_nonneg_add_of_le hp
    obtain ⟨b,hb,rfl⟩ := exists_nonneg_add_of_le hq'
    obtain ⟨c,hc,rfl⟩ := exists_nonneg_add_of_le hr'
    obtain ⟨d,hd,rfl⟩ := exists_nonneg_add_of_le hs'
    ring_nf
    positivity

variable {n p q r s : ℕ} [NeZero n]

lemma four_bound (ho : other n = {p,q,r,s}) (hp : p < q) (hq : q < r) (hr : r < s)
    (he : ¬2 ∣ n) (h5 : ¬5 ∣ n) :
    7 ≤ p ∧ 45 * #(doubleHits n) ≤ 2*n ∧ 3*p*#(doubleHits n) ≤ n := by
  have lp (x : ℕ) (hx : x ∈ other n) :
      7 ≤ x ∧ x % 2 = 1 ∧ x ≠ 9 ∧ x ≠ 15 := by
    obtain ⟨hxp,hxn,_⟩ := other_info hx
    have hodd := Nat.odd_iff.mp (hxp.odd_of_ne_two (by rintro rfl; contradiction))
    have := (mem_erase.mp hx).1
    have := hxp.two_le
    have h5' : x ≠ 5 := by rintro rfl; contradiction
    exact ⟨by omega,hodd,by rintro rfl; exact (by decide : ¬ Nat.Prime 9) hxp,
      by rintro rfl; exact (by decide : ¬ Nat.Prime 15) hxp⟩
  obtain ⟨hp',hop,hp9,_⟩ := lp p (by simp [ho])
  obtain ⟨_,hoq,hq9,_⟩ := lp q (by simp [ho])
  obtain ⟨_,hor,_,hr15⟩ := lp r (by simp [ho])
  obtain ⟨_,hos,_,hs15⟩ := lp s (by simp [ho])
  have hq' : 11 ≤ (q:ℝ) := by exact_mod_cast (show 11 ≤ q by omega)
  have hr' : 13 ≤ (r:ℝ) := by exact_mod_cast (show 13 ≤ r by omega)
  have hs' : 17 ≤ (s:ℝ) := by exact_mod_cast (show 17 ≤ s by omega)
  have hpd : (p:ℝ) = 7 ∨ ((p:ℝ) = 11 ∧ 13 ≤ (q:ℝ) ∧ 17 ≤ (r:ℝ) ∧ 19 ≤ (s:ℝ)) ∨
      (13 ≤ (p:ℝ) ∧ (p:ℝ)+2 ≤ q ∧ (q:ℝ)+2 ≤ r ∧ (r:ℝ)+2 ≤ s) := by
    exact_mod_cast (show p = 7 ∨ (p = 11 ∧ 13 ≤ q ∧ 17 ≤ r ∧ 19 ≤ s) ∨
      (13 ≤ p ∧ p+2 ≤ q ∧ q+2 ≤ r ∧ r+2 ≤ s) by omega)
  have heq := four_exact ho hp hq hr
  have ha := absolute_four (by exact_mod_cast hp' : (7:ℝ) ≤ p) hq' hr' hs'
  have hb := relative_four hq' hr' hs' hpd
  have hp₀ : 0 < (p:ℝ) := by exact_mod_cast (show 0 < p by omega)
  have hq₀ : 0 < (q:ℝ) := by linarith
  have hr₀ : 0 < (r:ℝ) := by linarith
  have hs₀ : 0 < (s:ℝ) := by linarith
  refine ⟨hp',?_,?_⟩
  · suffices (45:ℝ) * #(doubleHits n) ≤ 2*n by exact_mod_cast this
    apply le_of_mul_le_mul_right _ (show 0 < (p:ℝ)*q*r*s by positivity)
    linarith only [heq,mul_le_mul_of_nonneg_left ha (Nat.cast_nonneg (α := ℝ) n)]
  · suffices (3:ℝ)*p*#(doubleHits n) ≤ n by exact_mod_cast this
    apply le_of_mul_le_mul_right _ (show 0 < (q:ℝ)*r*s by positivity)
    linarith only [heq,mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg (α := ℝ) n)]

end CoprimeOdd.ThirdsSplit
