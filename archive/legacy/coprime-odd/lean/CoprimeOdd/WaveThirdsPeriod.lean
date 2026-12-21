module

public import CoprimeOdd.ThirdsPairs

/-!
# A large period after deletion

If the loss in the difference estimate exceeds a fifth of the row,
the stabilizer must have index three. Both the difference set and
each translate of the original set then lie in individual cosets.
-/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset Kneser
open scoped Pointwise

variable {n : ℕ} [NeZero n] {D : Finset (ZMod n)}

lemma period_cast {m : ℕ} [NeZero m] (hd : m ∣ n) (hc : m * #(period D) = n) :
    period D = univ.filter fun x => ZMod.castHom hd (ZMod m) x = 0 := by
  refine eq_of_subset_of_card_le ?_ (by
    rw [card_cast_fiber]
    exact ((congrArg (· / m) hc.symm).trans (Nat.mul_div_cancel_left _ (NeZero.pos m))).le)
  intro y hy
  let H : AddSubgroup (ZMod n) := {
    carrier := ↑(period D)
    zero_mem' := zero_period D
    add_mem' := fun hx hy => period_add hx hy
    neg_mem' := fun hx => period_neg hx }
  let : Fintype H := Fintype.ofFinset (period D) (fun _ => Iff.rfl)
  have h : #(period D) • y = 0 := by
    have he : Fintype.card H = #(period D) := Fintype.card_ofFinset ..
    rw [← he]
    exact congrArg (fun z : H => (z : ZMod n)) (card_nsmul_eq_zero (x := (⟨y,hy⟩ : H)))
  have hh : n ∣ #(period D) * y.val := by
    rw [← ZMod.natCast_eq_zero_iff, Nat.cast_mul,ZMod.natCast_zmod_val,← nsmul_eq_mul]
    exact h
  have hpos : 0 < #(period D) := card_pos.mpr ⟨0,zero_period _⟩
  refine mem_filter.mpr ⟨mem_univ _,?_⟩
  rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
  apply Nat.dvd_of_mul_dvd_mul_left hpos
  rwa [mul_comm _ m,hc]

lemma period_three (hd : 9 ∣ n) {B : Finset (ZMod n)}
    (hb : B.Nonempty) (hlt : #(B-B) < n/3) (hc : 9 * #(period (B-B)) = n) :
    B - B = univ.filter fun x => ZMod.castHom hd (ZMod 9) x = 0 := by
  let H := period (B-B)
  change 9 * #H = n at hc
  have hz : (0 : ZMod n) ∈ B-B := by
    obtain ⟨x,hx⟩ := hb
    exact mem_sub.mpr ⟨x,hx,x,hx,sub_self _⟩
  have hH : H ⊆ B - B := fun x hx => by simpa using mem_period.mp hx _ hz
  have hk := kneser hb hb.neg
  rw [← sub_eq_add_neg] at hk
  change #(B + H) + #(-B + H) ≤ #(B - B) + #H at hk
  have h₁ : #B ≤ #(B + H) := card_le_card (extend _ (zero_period _))
  have hdB : #H ∣ #(B + H) := dvd_thickening ..
  have hpos := card_pos.mpr hb
  have hsB : #(B + H) = #H := by
    have he : #(B + H) = #(-B + H) := by
      have hn : -H = H := by
        ext x
        exact ⟨fun h => by obtain ⟨y,hy,rfl⟩ := mem_neg.mp h; exact period_neg hy,
          fun h => mem_neg.mpr ⟨-x,period_neg h,neg_neg _⟩⟩
      rw [← hn,← neg_add,card_neg,hn]
    obtain ⟨k,hk'⟩ := hdB
    rcases lt_or_ge k 2 with h|h
    · interval_cases k <;> omega
    · have := Nat.mul_le_mul_left (#H) h
      omega
  have hsub : B - B ⊆ H := by
    intro x hx
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hx
    have he : ({v} : Finset (ZMod n)) + H = B + H :=
      eq_of_subset_of_card_le (add_subset_add_right (singleton_subset_iff.mpr hv))
        (by rw [card_singleton_add,hsB])
    apply in_coset.mp
    rw [he]
    exact extend _ (zero_period _) hu
  exact (Subset.antisymm hsub hH).trans (period_cast hd hc)

/-- A proper difference set beating the index-five threshold occupies
exactly the zero class modulo nine. -/
lemma large_loss (ho : Odd n) (hd : 9 ∣ n) {B T : Finset (ZMod n)}
    (hb : B.Nonempty) (ht : #T = n/3)
    (hadd : ∀ x ∈ T, ∀ y ∈ T, x+y ∈ T) (hs : B - B ⊆ T)
    (hlt : #(B - B) < #T) (h : #(B - B) + n/15 < 2 * #B) :
    B - B = univ.filter fun x => ZMod.castHom hd (ZMod 9) x = 0 := by
  let H := period (B - B)
  have hz : (0 : ZMod n) ∈ B - B := by
    obtain ⟨x,hx⟩ := hb
    exact mem_sub.mpr ⟨x,hx,x,hx,sub_self _⟩
  have hH : H ⊆ B - B := fun x hx => by simpa using mem_period.mp hx _ hz
  have hdv : #H ∣ #T := by
    apply period_dvd
    intro x hx
    exact mem_period.mpr fun y hy => hadd y hy x (hs (hH hx))
  have hk := kneser hb hb.neg
  rw [← sub_eq_add_neg] at hk
  change #(B + H) + #(-B + H) ≤ #(B - B) + #H at hk
  have h₁ : #B ≤ #(B + H) := card_le_card (extend _ (zero_period _))
  have h₂ : #B ≤ #(-B + H) := (card_neg B).symm.le.trans
    (card_le_card (extend _ (zero_period _)))
  have h₃ := card_le_card hH
  obtain ⟨m,hm⟩ := hdv
  have hm' : m ∣ n := (show m ∣ #T by rw [hm]; exact dvd_mul_left _ _).trans
    (by rw [ht]; exact Nat.div_dvd_of_dvd (show 3 ∣ n by omega))
  have hodd := (Nat.odd_iff.mp ho)
  have h2 : ¬2 ∣ m := fun h => by have := h.trans hm'; omega
  have h5 : m < 5 := by
    by_contra! hh
    have := Nat.mul_le_mul_left (#H) hh
    omega
  have he : m = 3 := by
    have h1 : 1 < m := by
      by_contra! hh
      have := Nat.mul_le_mul_left (#H) hh
      omega
    omega
  rw [he] at hm
  have hc : 9 * #H = n := by omega
  exact period_three hd hb (ht ▸ hlt) hc

end CoprimeOdd.ThirdsSplit
