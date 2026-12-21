module

public import TwoGroups.Fibers

/-! Central coordinates, including the previously split direct factors. -/
@[expose] public section
open Finset

namespace TwoGroups
variable {G : Type*} [Group G]

def liftBit (z : G) (i : Bit) : G := if i = 1 then 1 else z

theorem lift_mul {z : G} (hz : z * z = 1) (i j : Bit) :
    liftBit z (i*j) = liftBit z i * liftBit z j := by
  rcases bit_cases i with rfl | rfl <;> rcases bit_cases j with rfl | rfl <;>
    simp [liftBit, high_ne, high_sq, hz]

theorem pair_mul {z : G} (hz : z * z = 1) (hc : ∀ x, x * z = z * x)
    (x y : G) (i j : Bit) :
    x * liftBit z i * (y * liftBit z j) = x * y * liftBit z (i*j) := by
  have comm : liftBit z i * y = y * liftBit z i := by
    unfold liftBit
    split
    · simp
    · exact (hc y).symm
  rw [lift_mul hz, mul_assoc x, ← mul_assoc (liftBit z i), comm]
  simp only [mul_assoc]

variable [Fintype G]

theorem central_bit {n : ℕ} (hG : Fintype.card G = 2^(n+1)) :
    ∃ z : G, orderOf z = 2 ∧ z ∈ Subgroup.center G := by
  classical
  rw [← Nat.card_eq_fintype_card] at hG
  obtain ⟨k,hk,hc⟩ := IsPGroup.card_center_eq_prime_pow hG (Nat.succ_pos n)
  rw [Nat.card_eq_fintype_card] at hc
  obtain ⟨z,hz⟩ := exists_prime_orderOf_dvd_card (G := Subgroup.center G) 2
    (hc.symm ▸ dvd_pow_self 2 hk.ne')
  exact ⟨z, (Subgroup.orderOf_coe z).trans hz, z.property⟩

/-- A section gives twisted binary coordinates. The twist depends only on
the quotient pair, since the kernel is central. -/
theorem coordinates {Q : Type*} [Group Q] [Fintype Q] (π : G →* Q)
    (surj : Function.Surjective π) (size : Fintype.card G = Fintype.card Q * 2)
    (z : G) (hz : orderOf z = 2) (hc : z ∈ Subgroup.center G) (hk : π z = 1) :
    ∃ e : Q × Bit ≃ G, ∀ x y, ∃ c, ∀ i j, e (x,i) * e (y,j) = e (x*y,c*(i*j)) := by
  let s := Function.surjInv surj
  have hs : ∀ x, π (s x) = x := Function.surjInv_eq surj
  let f := fun p : Q × Bit => s p.1 * liftBit z p.2
  have proj (p : Q × Bit) : π (f p) = p.1 := by
    simp only [f, map_mul, hs, liftBit]
    split <;> simp [hk]
  have nz : z ≠ 1 := fun h => by simp [h] at hz
  have inj : Function.Injective f := by
    rintro ⟨x,i⟩ ⟨y,j⟩ he
    have xy : x = y := (proj (x,i)).symm.trans ((congrArg π he).trans (proj (y,j)))
    subst y
    have ij : liftBit z i = liftBit z j := mul_left_cancel (a := s x) he
    rcases bit_cases i with rfl | rfl <;> rcases bit_cases j with rfl | rfl <;>
      simp_all only [liftBit, high_ne, ↓reduceIte, ne_eq, Ne.symm nz]
  have bij : Function.Bijective f := by
    rw [Fintype.bijective_iff_injective_and_card, Fintype.card_prod, size,
      show Fintype.card Bit = 2 by decide]
    exact ⟨inj, rfl⟩
  refine ⟨Equiv.ofBijective f bij, fun x y => ?_⟩
  obtain ⟨⟨t,c⟩,he⟩ := bij.2 (s x * s y)
  have ht : t = x * y := by rw [← show π (f (t,c)) = t from proj _, he, map_mul, hs, hs]
  subst t
  have zz : z * z = 1 := by simpa [hz, pow_two] using pow_orderOf_eq_one z
  change s (x*y) * liftBit z c = s x * s y at he
  refine ⟨c, fun i j => ?_⟩
  change s x * liftBit z i * (s y * liftBit z j) = s (x*y) * liftBit z (c*(i*j))
  rw [pair_mul zz (Subgroup.mem_center_iff.mp hc), ← he, mul_assoc, ← lift_mul zz]

variable {E : Type*} [Group E] [Fintype E] [DecidableEq E] [DecidableEq G]

theorem split_step {Q : Type*} [Group Q] [Fintype Q] [DecidableEq Q]
    (e : Q × Bit ≃ G)
    (twist : ∀ x y, ∃ c, ∀ i j, e (x,i) * e (y,j) = e (x*y,c*(i*j)))
    (A : Finset (G × E)) :
    ∃ B : Finset (Q × E × Bit), B.card = A.card ∧ schur A ≤ schur B := by
  let l : (Q × E) × Bit ≃ G × E :=
    ((Equiv.prodAssoc Q E Bit).trans
      (Equiv.prodCongr (Equiv.refl Q) (Equiv.prodComm E Bit))).trans
      ((Equiv.prodAssoc Q Bit E).symm.trans (Equiv.prodCongr e (Equiv.refl E)))
  let d := Equiv.prodAssoc Q E Bit
  refine ⟨compress l d A, compress_card l d A, compress_le l d A ?_ (by intros; rfl)⟩
  rintro ⟨x,a⟩ ⟨y,b⟩
  obtain ⟨c,hc⟩ := twist x y
  exact ⟨c, fun i j => Prod.ext (hc i j) rfl⟩

end TwoGroups
