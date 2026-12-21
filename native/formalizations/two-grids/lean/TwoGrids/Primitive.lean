module

public import TwoGrids.Mesh
public import TwoGrids.Denominators

/-! Delete lifts whose numerators have a prime factor in common with
their phase denominators. The zero offset was excluded before this step. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

variable {g a b q r : ℕ} {T : ℝ}

theorem primitive_filter (S : Finset ℕ) (f : ℕ → ℕ) (hq : 0 < q)
    (h : load q ≤ 3/8) {C : ℝ} (hc : 0 ≤ C)
    (bound : ∀ p ∈ q.primeFactors, (#{j ∈ S | p ∣ f j} : ℝ) ≤ C/p) :
    (#S : ℝ) - C * (3/8) ≤ #{j ∈ S | (f j).Coprime q} := by
  apply filter_bound
  apply le_trans _ (mul_le_mul_of_nonneg_left h hc)
  unfold load
  rw [mul_sum]
  apply cover_bound (fun p => {j ∈ S | p ∣ f j})
  · intro j hj
    obtain ⟨hj,hn⟩ := mem_filter.mp hj
    by_contra! bad
    exact hn (Sieve.coprime_of_free hq fun p hp dv => bad p hp (mem_filter.mpr ⟨hj,dv⟩))
  · intro p hp
    rw [mul_one_div]
    exact bound p hp

/-- Keep exactly the lifts for which both phase fractions are reduced. -/
def matching (a b g q r : ℕ) (T : ℝ) : Finset ℕ :=
  {j ∈ {i ∈ hits (a*q) (b*r) g T | i.Coprime r} | (j*(a*q)/(b*r)).Coprime q}

theorem matching_count (hb : 0 < b) (hq : 0 < q) (hr : 0 < r)
    (sq : load q ≤ 3/8) (sr : load r ≤ 3/8) (hT : 0 ≤ T) (ht : T < (↑(b*r) : ℝ))
    (hm : ((a*q).gcd (b*r) : ℝ) ≤ T/8) :
    (g : ℝ)*T/8 ≤ #(matching a b g q r T) := by
  let S := hits (a*q) (b*r) g T
  let R := {i ∈ S | i.Coprime r}
  have hbr := Nat.mul_pos hb hr
  have h₁ : (#S : ℝ) - g*T*(3/8) ≤ #R := by
    apply primitive_filter S id hr sr (by positivity)
    intro p hp
    obtain ⟨pr,dv,_⟩ := Nat.mem_primeFactors.mp hp
    rw [mul_div_assoc]
    exact sub_right pr.pos (dvd_mul_of_dvd_right dv _) hbr _ _ hT ht
  have h₂ : (#R : ℝ) - g*T*(3/8) ≤ #(matching a b g q r T) := by
    apply primitive_filter R (fun j => j*(a*q)/(b*r)) hq sq (by positivity)
    intro p hp
    obtain ⟨pr,dv,_⟩ := Nat.mem_primeFactors.mp hp
    rw [mul_div_assoc]
    apply le_trans _ (sub_left pr.pos (dvd_mul_of_dvd_right dv a) hbr g hT ht)
    exact Nat.cast_le.mpr (card_le_card (filter_subset_filter _ (filter_subset ..)))
  have h₀ : (g : ℝ)*(T - (a*q).gcd (b*r)) ≤ #S := hits_lower hbr _ _ ht
  linarith [mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg (α := ℝ) g)]

end
end TwoGrids.Mass
