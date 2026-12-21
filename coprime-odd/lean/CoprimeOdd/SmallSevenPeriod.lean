module

public import CoprimeOdd.SmallSevenRows

/-! Two large nonzero rows must have a sumset period of index five
inside a fiber. The period moves the residues modulo seven transitively,
giving a sharper budget for the exceptional representations. -/

@[expose] public section
namespace CoprimeOdd.Five
open Finset Kneser
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma repeat_seven {B Y : Finset (ZMod n)} (hp : n.primeFactors.erase 5 = {7})
    (hsize : n = 25 * #(period (B+B))) (hy : Y ⊆ B) (h : ∀ y ∈ Y, 7 ∣ y.val) :
    7 * #Y ≤ #(B + period (B+B)) := by
  have h7 := seven_dvd hp
  let f := ZMod.castHom h7 (ZMod 7)
  let P := period (B+B)
  have he : ∃ u ∈ P, f u ≠ 0 := by
    by_contra! hh
    have hd : #P ∣ n/7 := by
      rw [← card_cast_fiber h7 0]
      apply period_dvd
      intro u hu
      exact mem_period.mpr fun t ht => mem_filter.mpr ⟨mem_univ _,by
        change f (t+u) = 0
        rw [map_add,hh u hu,add_zero]; exact (mem_filter.mp ht).2⟩
    obtain ⟨k,hk⟩ := hd
    change n = 25 * #P at hsize
    have hke : 7*k = 25 := by
      apply Nat.eq_of_mul_eq_mul_right (show 0 < #P by have := NeZero.pos n; omega)
      rw [mul_assoc,mul_comm k,← hk,Nat.mul_div_cancel' h7]
      exact hsize
    omega
  obtain ⟨u,hu,hu'⟩ := he
  have hmul (k : ℕ) : k • u ∈ P := by
    induction k with
    | zero => simp [P]
    | succ k ih => rw [succ_nsmul]; exact period_add ih hu
  have hf (i : ZMod 7) (y : ZMod n) (hyy : y ∈ Y) : f (y + i.val • u) = i * f u := by
    have hz : f y = 0 := by
      unfold f
      rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
      exact h y hyy
    rw [map_add,hz,zero_add,map_nsmul,nsmul_eq_mul,ZMod.natCast_zmod_val]
  rw [← show #(univ : Finset (ZMod 7)) = 7 by simp [ZMod.card], ← card_product]
  apply card_le_card_of_injOn (fun t : ZMod 7 × ZMod n => t.2 + t.1.val • u)
  · intro t ht
    exact mem_add.mpr ⟨_,hy (mem_product.mp ht).2,_,hmul _,rfl⟩
  · rintro ⟨i,y⟩ hi ⟨j,z⟩ hj heq
    change y + i.val • u = z + j.val • u at heq
    have h₁ := congrArg f heq
    rw [hf i y (mem_product.mp hi).2,hf j z (mem_product.mp hj).2] at h₁
    have : Fact (Nat.Prime 7) := ⟨by decide⟩
    obtain rfl := mul_right_cancel₀ hu' h₁
    rw [add_right_cancel heq]

private lemma index_five (hp : n.primeFactors.erase 5 = {7}) (hd : 5 ∣ n)
    {u v b c : ℕ} (hdiv : u ∣ n/5) (hud : u ∣ v) (hm : 5*u ≤ n/5)
    (hb : 5*(n/5) < 14*b) (hc : 5*(n/5) < 14*c)
    (hk : 2*v+c ≤ n/5+u) (hv : b ≤ v) : n = 25*u ∧ v ≤ 2*u := by
  obtain ⟨k,hk'⟩ := hdiv
  have hk1 : k ∣ n := (show k ∣ n/5 by rw [hk']; exact dvd_mul_left _ _).trans
    (Nat.div_dvd_of_dvd hd)
  have hk2 : 5 ≤ k := by
    by_contra! hlt
    have := Nat.mul_le_mul_left u (show k ≤ 4 by omega)
    omega
  have hk3 : k < 14 := by
    by_contra! hge
    have := Nat.mul_le_mul_left u hge
    omega
  have hk4 : ¬11 ∣ k := fun h => by
    have := five_or_seven hp (show Nat.Prime 11 by decide) (h.trans hk1)
    omega
  have hk5 : ¬13 ∣ k := fun h => by
    have := five_or_seven hp (show Nat.Prime 13 by decide) (h.trans hk1)
    omega
  have hk6 : ¬2 ∣ k := fun h => by
    have := five_or_seven hp Nat.prime_two (h.trans hk1)
    omega
  have hk7 : ¬3 ∣ k := fun h => by
    have := five_or_seven hp Nat.prime_three (h.trans hk1)
    omega
  obtain ⟨j,hj⟩ := hud
  have split : v ≤ 2*u ∨ 3*u ≤ v := by
    rcases le_or_gt j 2 with h|h
    · left
      rw [hj,mul_comm 2]
      exact Nat.mul_le_mul_left u h
    · right
      rw [hj,mul_comm 3]
      exact Nat.mul_le_mul_left u h
  obtain h|h : k = 5 ∨ k = 7 := by interval_cases k <;> omega
  · rw [h] at hk'
    omega
  · rw [h] at hk'
    omega

lemma seven_zero_bound (hn : n.Coprime 6) (hd : 5 ∣ n) (hp : n.primeFactors.erase 5 = {7})
    (hf : Free A) (i : ZMod 5) (hi : i ≠ 0) (hz : (row hd A 0).Nonempty)
    (hb : 5*(n/5) < 14*#(row hd A i)) (hc : 5*(n/5) < 14*#(row hd A (i+i)))
    (hdis : Disjoint (row hd A i + row hd A i) (row hd A (i+i))) :
    #(row hd A 0) + 2 * #(row hd A i) ≤ n/5 + (n/5)/5 := by
  have h7 := seven_dvd hp
  have hm := (min_div hn hd).resolve_right (by omega)
  obtain ⟨hp₁,hp₂,hp₃⟩ := double_period hd i (A := A)
    (card_pos.mp (by omega)) (card_pos.mp (by omega)) hdis
  let B := row hd A i
  have he := card_le_card (extend B (zero_period (B+B)))
  obtain ⟨hsize,hv⟩ := index_five hp hd hp₁ (dvd_thickening B (B+B))
    (by omega) hb hc hp₃ he
  have hzero := zero_bound_aux Nat.prime_five hd hf i hi hz (e' := 2*(n/5)/35) (by
    intro Y hY hy
    have h7' (y : ZMod n) (hy' : y ∈ Y) : 7 ∣ y.val := by
      obtain ⟨p,hp',hd'⟩ := hy y hy'
      rw [hp,mem_singleton] at hp'
      exact hp' ▸ hd'
    have hrepeat := repeat_seven hp hsize hY h7'
    change 7*#Y ≤ #(B + period (B+B)) at hrepeat
    change #(B + period (B+B)) ≤ 2 * #(period (B+B)) at hv
    change n = 25 * #(period (B+B)) at hsize
    omega)
  rw [hp,sum_singleton] at hzero
  omega

end CoprimeOdd.Five
