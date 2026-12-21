module

public import CoprimeOdd.FiveUnits

/-! The sum of the set with its units misses the set itself.
Kneser then forces the period of this sum to have index five. -/

@[expose] public section
namespace CoprimeOdd.Five
open Finset Kneser
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma kernel_of_size (hd : 5 ∣ n) (D : Finset (ZMod n))
    (hc : 5 * #(period D) = n) :
    period D = univ.filter fun x => ZMod.castHom hd (ZMod 5) x = 0 := by
  refine eq_of_subset_of_card_le ?_ (by rw [card_cast_fiber]; omega)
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
  rwa [mul_comm _ 5,hc]

lemma two_rows (hd : 5 ∣ n) (ht : 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n)
    (hf : Free A) (ha : 3999*n ≤ 10000*#A) :
    #(A.image (ZMod.castHom hd (ZMod 5))) ≤ 2 := by
  let U := unitsIn A
  let D := A + U
  let H := period D
  have hu : 2402*n < 10000*#U := many_units hd ht hf ha
  have hne : U.Nonempty := card_pos.mp (by omega)
  have hne' : A.Nonempty := hne.mono (filter_subset ..)
  have hdis : Disjoint (A + H) D := by
    refine disjoint_left.mpr fun x hx hx' => ?_
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp hx
    have haD : a ∈ D := by simpa using mem_period.mp (period_neg hb) _ hx'
    obtain ⟨y,hy,z,hz,rfl⟩ := mem_add.mp haD
    exact hf y hy z (mem_filter.mp hz).1 ha ((mem_filter.mp hz).2.gcd_left _)
  have hb : #(A + H) + #D ≤ n := by
    rw [← card_union_of_disjoint hdis]
    simpa [ZMod.card] using card_le_univ ((A + H) ∪ D)
  have hk : #(A + H) + #(U + H) ≤ #D + #H := kneser hne' hne
  have hA : #A ≤ #(A + H) := card_le_card (extend A (zero_period _))
  have hU : #U ≤ #(U + H) := card_le_card (extend U (zero_period _))
  have hi : #H ≤ #(U + H) := card_le_card_add_left hne
  have hlarge : n < 25*#H := by omega
  have hm : #H ∣ n := by
    have h : period D ⊆ period univ := fun _ _ => mem_period.mpr fun _ _ => mem_univ _
    simpa [ZMod.card] using period_dvd h
  obtain ⟨m,hm⟩ := hm
  have h1 : 1 < m := by
    have hh : #H ≤ #(A + H) := card_le_card_add_left hne'
    have hD : 0 < #D := card_pos.mpr (add_nonempty.mpr ⟨hne',hne⟩)
    by_contra! h
    have := Nat.mul_le_mul_left (#H) h
    omega
  have hl : m < 25 := by
    by_contra! h
    have := Nat.mul_le_mul_left (#H) h
    rw [← hm, mul_comm] at this
    omega
  have hmn : m ∣ n := by rw [hm]; exact dvd_mul_left ..
  have h2 : ¬2 ∣ m := fun h => by
    have := other_prime ht Nat.prime_two (h.trans hmn) (by decide)
    omega
  have h3 : ¬3 ∣ m := fun h => by
    have := other_prime ht Nat.prime_three (h.trans hmn) (by decide)
    omega
  have h7 : ¬7 ∣ m := fun h => by
    have := other_prime ht (by decide : Nat.Prime 7) (h.trans hmn) (by decide)
    omega
  obtain ⟨k,hk'⟩ := dvd_thickening A D
  change #(A+H) = #H * k at hk'
  have hpos : 0 < #H := card_pos.mpr ⟨0,zero_period _⟩
  have hlow : 3999*m ≤ 10000*k := by
    apply Nat.le_of_mul_le_mul_left _ hpos
    rw [mul_left_comm,mul_left_comm (#H) 10000,← hm,← hk']
    omega
  have hhigh : 20000*k + 2402*m < 10000*(m+1) := by
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le (#H))
    rw [mul_add,mul_left_comm,mul_left_comm (#H) 2402,mul_left_comm (#H) 10000,
      Nat.mul_succ,← hm,← hk']
    omega
  have he : m = 5 := by interval_cases m <;> omega
  have hc : 5 * #H = n := by rw [he,mul_comm] at hm; exact hm.symm
  let f := ZMod.castHom hd (ZMod 5)
  have hs : (univ.filter fun x => f x ∈ A.image f) ⊆ A + H := by
    intro x hx
    obtain ⟨a,ha,ha'⟩ := mem_image.mp (mem_filter.mp hx).2
    refine mem_add.mpr ⟨a,ha,x-a,?_,add_sub_cancel ..⟩
    unfold H
    rw [kernel_of_size hd D hc]
    exact mem_filter.mpr ⟨mem_univ _,by change f (x-a) = 0; rw [map_sub,ha',sub_self]⟩
  have h := card_le_card hs
  rw [card_cast_filter hd] at h
  change #(A.image f) ≤ 2
  by_contra! ht'
  have := Nat.mul_le_mul_right (n/5) ht'
  omega

end CoprimeOdd.Five
