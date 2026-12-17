module

public import CoprimeOdd.WaveThirdsFour

/-!
# Four further prime divisors including five

The largest two costs occur at 5, 7, 11 and 13. If the last prime
is at least seventeen then even their combined contribution fits.
-/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit

variable {n : ℕ} [NeZero n]

private lemma five_four_data (ho : Odd n) (h5 : 5 ∣ n)
    (hc : #(n.primeFactors.erase 3) = 4) :
    ∃ q r s : ℕ, 5 < q ∧ q < r ∧ r < s ∧ other n = {5,q,r,s} ∧
      7 ≤ q ∧ 11 ≤ r ∧ 13 ≤ s ∧
      (17 ≤ s ∨ (7 ∣ n ∧ 11 ∣ n ∧ 13 ∣ n)) ∧
      budget n = n/15 + n/(3*q) + n/(3*r) + n/(3*s) := by
  obtain ⟨p,q,r,s,hp,hq,hr,he⟩ := sorted_four hc
  have h5' : 5 ∈ other n :=
    mem_erase.mpr ⟨by decide,Nat.prime_five.mem_primeFactors h5 (NeZero.ne n)⟩
  have h2 : ¬2 ∣ n := by rw [Nat.odd_iff] at ho; omega
  have lp (x : ℕ) (hx : x ∈ other n) :
      5 ≤ x ∧ x % 2 = 1 ∧ x ≠ 9 ∧ x ≠ 15 ∧ x ∣ n := by
    obtain ⟨hxp,hxn,_⟩ := other_info hx
    have hodd := Nat.odd_iff.mp (hxp.odd_of_ne_two (by rintro rfl; contradiction))
    have := (mem_erase.mp hx).1
    have := hxp.two_le
    exact ⟨by omega,hodd,by rintro rfl; exact (by decide : ¬ Nat.Prime 9) hxp,
      by rintro rfl; exact (by decide : ¬ Nat.Prime 15) hxp,hxn⟩
  have hp' := (lp p (by simp [he])).1
  obtain ⟨_,hoq,hq9,_,hqn⟩ := lp q (by simp [he])
  obtain ⟨_,hor,hr9,_,hrn⟩ := lp r (by simp [he])
  obtain ⟨_,hos,_,hs15,hsn⟩ := lp s (by simp [he])
  rw [he] at h5'
  simp only [mem_insert,mem_singleton] at h5'
  have h : p = 5 := by omega
  subst p
  refine ⟨q,r,s,hp,hq,hr,he,by omega,by omega,by omega,?_,?_⟩
  · rcases le_or_gt 17 s with h|h
    · exact .inl h
    rw [show q = 7 by omega] at hqn
    rw [show r = 11 by omega] at hrn
    rw [show s = 13 by omega] at hsn
    exact .inr ⟨hqn,hrn,hsn⟩
  · rw [budget,he,sum_insert (by simp [hp.ne,(hp.trans hq).ne,((hp.trans hq).trans hr).ne]),
      sum_insert (by simp [hq.ne,(hq.trans hr).ne]),sum_pair hr.ne,← Nat.add_assoc,
      ← Nat.add_assoc]

private lemma five_four_cost {q r s : ℕ}
    (hp : 5 < q) (hq : q < r) (hr : r < s) (he : other n = {5,q,r,s})
    (hq' : 7 ≤ q) (hr' : 11 ≤ r) (hs' : 13 ≤ s) :
    5005 * #(doubleHits n) ≤ 397 * n ∧
      (17 ≤ s → 27 * #(doubleHits n) ≤ 2*n) := by
  have heq := four_exact he hp hq hr
  norm_num at heq
  have hq₀ : 0 < (q:ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hr₀ : 0 < (r:ℝ) := by exact_mod_cast (show 0 < r by omega)
  have hs₀ : 0 < (s:ℝ) := by exact_mod_cast (show 0 < s by omega)
  have hq₁ : 7 ≤ (q:ℝ) := by exact_mod_cast hq'
  have hr₁ : 11 ≤ (r:ℝ) := by exact_mod_cast hr'
  have hc (a b : ℕ) (h :
      (a:ℝ)*(5*q+5*r+5*s+(q:ℝ)*r+q*s+r*s-2*(5+q+r+s)+3) ≤ b*5*(q:ℝ)*r*s) :
      a * #(doubleHits n) ≤ b * n := by
    suffices (a:ℝ) * #(doubleHits n) ≤ (b:ℝ)*n by exact_mod_cast this
    apply le_of_mul_le_mul_right _ (show 0 < 5*(q:ℝ)*r*s by positivity)
    linarith only [congrArg (fun z : ℝ => (a:ℝ)*z) heq,
      mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) n)]
  have main : 5005 * #(doubleHits n) ≤ 397 * n := by
    apply hc
    have hs₁ : 13 ≤ (s:ℝ) := by exact_mod_cast hs'
    obtain ⟨b,hb,hb'⟩ := exists_nonneg_add_of_le hq₁
    obtain ⟨c,hc,hc'⟩ := exists_nonneg_add_of_le hr₁
    obtain ⟨d,hd,hd'⟩ := exists_nonneg_add_of_le hs₁
    rw [← hb',← hc',← hd',← sub_nonneg]
    norm_num only [Nat.cast_ofNat]
    ring_nf
    positivity
  refine ⟨main,fun hs => ?_⟩
  apply hc
  have hs₁ : 17 ≤ (s:ℝ) := by exact_mod_cast hs
  obtain ⟨b,hb,hb'⟩ := exists_nonneg_add_of_le hq₁
  obtain ⟨c,hc,hc'⟩ := exists_nonneg_add_of_le hr₁
  obtain ⟨d,hd,hd'⟩ := exists_nonneg_add_of_le hs₁
  rw [← hb',← hc',← hd',← sub_nonneg]
  norm_num only [Nat.cast_ofNat]
  ring_nf
  positivity

theorem five_four_exact (ho : Odd n) (hd : 3 ∣ n) (h5 : 5 ∣ n)
    (hc : #(n.primeFactors.erase 3) = 4) :
    5005 * #(doubleHits n) ≤ 397 * n ∧ 5005 * budget n ≤ 2556 * (n/3) ∧
    (#(doubleHits n) + budget n / 3 ≤ 2 * (n/15) ∨ (7 ∣ n ∧ 11 ∣ n ∧ 13 ∣ n)) := by
  obtain ⟨q,r,s,hp,hq,hr,he,hq',hr',hs',halt,hb⟩ := five_four_data ho h5 hc
  obtain ⟨ha,hc'⟩ := five_four_cost hp hq hr he hq' hr' hs'
  have hu : n/(3*q) ≤ n/21 := Nat.div_le_div_left (by omega) (by decide)
  have hv : n/(3*r) ≤ n/33 := Nat.div_le_div_left (by omega) (by decide)
  have hw : n/(3*s) ≤ n/39 := Nat.div_le_div_left (by omega) (by decide)
  refine ⟨ha,by omega,?_⟩
  rcases halt with hs|hs
  · have hd' := hc' hs
    have hw' : n/(3*s) ≤ n/51 := Nat.div_le_div_left (by omega) (by decide)
    left
    omega
  exact .inr hs

theorem five_four_bound (ho : Odd n) (hd : 3 ∣ n) (h5 : 5 ∣ n)
    (hc : #(n.primeFactors.erase 3) = 4) :
    126 * #(doubleHits n) ≤ 10*n ∧ 1000 * budget n ≤ 511*(n/3) := by
  obtain ⟨ha,hb,_⟩ := five_four_exact ho hd h5 hc
  omega

end CoprimeOdd
