module

public import CoprimeOdd.Ordinary

/-! Recover the period correction in Kneser's inequality by rounding
the saturated sizes for indices one modulo three. The remaining
indices are handled by an explicit bound on their period sizes. -/

@[expose] public section
namespace CoprimeOdd
open Finset Kneser
open scoped Pointwise

private lemma rounded_third {r k t u u' : ℕ}
    (hm : k % 3 = 1) (hk : t = r*k) (hu : r ∣ u') (hle : u ≤ u') :
    r ≤ t-3*u ∨ t+2*r ≤ 3*u' := by
  obtain ⟨l,hl⟩ := hu
  rcases le_or_gt (3*l) k with h|h
  · have := Nat.mul_le_mul_left r (show 3*l+1 ≤ k by omega)
    left
    have h' : 3*u'+r ≤ t := by rw [hl,hk]; nlinarith
    omega
  · have := Nat.mul_le_mul_left r (show k+2 ≤ 3*l by omega)
    right
    rw [hk,hl]
    nlinarith

variable {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G]
    {S T U V : Finset G}

/-- If a subset of a coset misses all differences between two sets,
its excess over one third is controlled by their deficits. The first
deficit pays for a small period, the second for a period large enough
to force the first set to grow upon saturation. -/
theorem deficit_kneser_max_slack {R : ℕ} (ht : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x-y+z ∈ T)
    (hmod : ∀ r d : ℕ, #T = r*d → d % 3 = 1 ∨ r ≤ R)
    (hs : S ⊆ T) (huv : U - V ⊆ T) (hd : Disjoint S (U-V)) :
    3 * #S ≤ #T + max (4 * (#T - 3 * #U) + (#T - 3 * #V)) (2 * (#T - 3 * #V)) +
      3 * R := by
  have hst := card_le_card hs
  rcases U.eq_empty_or_nonempty with h|hu
  · rw [h,card_empty]
    omega
  rcases V.eq_empty_or_nonempty with h|hv
  · rw [h,card_empty]
    omega
  let P := period (U-V)
  have hsub : P ⊆ period T := by
    intro z hz
    obtain ⟨u,h₀⟩ := hu
    obtain ⟨v,h₁⟩ := hv
    have hw : u-v ∈ U-V := mem_sub.mpr ⟨u,h₀,v,h₁,rfl⟩
    refine mem_period.mpr fun t h => ?_
    simpa [← add_assoc] using ht t h _ (huv hw) _ (huv (mem_period.mp hz _ hw))
  have hdiv : #P ∣ #T := period_dvd hsub
  have h₁ : #U ≤ #(U + P) := card_le_card (extend _ (zero_period _))
  have h₂ : #V ≤ #(-V + P) := by
    simpa using card_le_card (extend (-V) (zero_period (U-V)))
  have hk := kneser hu hv.neg
  rw [← sub_eq_add_neg] at hk
  change #(U+P) + #(-V+P) ≤ #(U-V) + #P at hk
  have hc := card_le_card (union_subset hs huv)
  rw [card_union_of_disjoint hd] at hc
  obtain ⟨k,he⟩ := hdiv
  rcases hmod _ _ he with hm|hm
  swap
  · omega
  rcases rounded_third (u' := #(U+P)) hm he (dvd_thickening U (U-V)) h₁ with h|h
  · omega
  rcases rounded_third (u' := #(-V+P)) hm he (dvd_thickening (-V) (U-V)) h₂ with h'|h'
  · omega
  · omega

theorem deficit_kneser_slack {R : ℕ} (ht : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x-y+z ∈ T)
    (hmod : ∀ r d : ℕ, #T = r*d → d % 3 = 1 ∨ r ≤ R)
    (hs : S ⊆ T) (huv : U - V ⊆ T) (hd : Disjoint S (U-V)) :
    3 * #S ≤ #T + 4 * (#T - 3 * #U) + 2 * (#T - 3 * #V) + 3 * R := by
  have := deficit_kneser_max_slack ht hmod hs huv hd
  omega

theorem deficit_kneser_max (ht : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x-y+z ∈ T)
    (hmod : ∀ d : ℕ, d ∣ #T → d % 3 = 1)
    (hs : S ⊆ T) (huv : U - V ⊆ T) (hd : Disjoint S (U-V)) :
    3 * #S ≤ #T + max (4 * (#T - 3 * #U) + (#T - 3 * #V)) (2 * (#T - 3 * #V)) := by
  simpa using deficit_kneser_max_slack (R := 0) ht (fun r d h =>
    .inl (hmod d (by rw [h]; exact dvd_mul_left ..))) hs huv hd

theorem deficit_kneser (ht : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x-y+z ∈ T)
    (hmod : ∀ d : ℕ, d ∣ #T → d % 3 = 1)
    (hs : S ⊆ T) (huv : U - V ⊆ T) (hd : Disjoint S (U-V)) :
    3 * #S ≤ #T + 4 * (#T - 3 * #U) + 2 * (#T - 3 * #V) := by
  have := deficit_kneser_max ht hmod hs huv hd
  omega

theorem deficit_kneser_pair (ht : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x-y+z ∈ T)
    (hmod : ∀ d : ℕ, d ∣ #T → d % 3 = 1)
    (hs : S ⊆ T) (huv : U - V ⊆ T) (hd : Disjoint S (U-V))
    (h₁ : 2 * #U + #V ≤ #T) (h₂ : #U + 2 * #V ≤ #T) :
    3 * #S ≤ #T + 4 * (2 * #T - (3 * #U + 3 * #V)) := by
  have h := deficit_kneser ht hmod hs huv hd
  have he : -V - -U = U - V := by rw [sub_eq_add_neg,neg_neg,add_comm,sub_eq_add_neg]
  have h' := deficit_kneser (U := -V) (V := -U) ht hmod hs (by rwa [he]) (by rwa [he])
  rw [card_neg,card_neg] at h'
  omega

end CoprimeOdd
