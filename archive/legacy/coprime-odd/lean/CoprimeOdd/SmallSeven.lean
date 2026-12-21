module

public import CoprimeOdd.SmallSevenPeriod

/-! The sharp bound for odd orders with prime support exactly five and seven. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five
open scoped Pointwise

variable {n : ℕ} [NeZero n]

theorem five_seven_upper (hn : n.Coprime 6) (hd : 5 ∣ n)
    (hprime : n.primeFactors.erase 5 = {7})
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  have hm : 5 ∈ secondPrimes n := mem_filter.mpr
    ⟨Nat.prime_five.mem_primeFactors hd (NeZero.ne _),by decide⟩
  have ht := third_identity (show (secondPrimes n).Nonempty from ⟨5,hm⟩)
  have hl := (secondPrimes n).min'_le 5 hm
  have hp := Nat.prime_of_mem_primeFactors
    (mem_filter.mp ((secondPrimes n).min'_mem ⟨5,hm⟩)).1
  have hcmp := Nat.div_le_div_left (a := n) hl hp.pos
  rw [bound_of_coprime hn]
  let f := ZMod.castHom hd (ZMod 5)
  by_cases htr : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A ∧ f x ≠ 0 ∧ f y ≠ 0 ∧ f (x+y) ≠ 0
  · obtain ⟨x,hx,y,hy,hz,hx',hy',hz'⟩ := htr
    have hne (z : ZMod n) (h : f z ≠ 0) : ¬ 5 ∣ z.val := by
      rwa [show f z = (z.val : ZMod 5) by rw [show f = _ from rfl,ZMod.castHom_apply,
        ZMod.cast_eq_val], Ne, ZMod.natCast_eq_zero_iff] at h
    have := seven_triangle hd hprime hf hx hy hz (hne _ hx') (hne _ hy') (hne _ hz')
    omega
  have hdbl (i : ZMod 5) (hi : i ≠ 0) (hii : i+i ≠ 0) :
      Disjoint (row hd A i + row hd A i) (row hd A (i+i)) := by
    refine disjoint_left.mpr fun x hx hx' => ?_
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp hx
    exact htr ⟨a,(mem_filter.mp ha).1,b,(mem_filter.mp hb).1,(mem_filter.mp hx').1,
      by rw [(mem_filter.mp ha).2]; exact hi, by rw [(mem_filter.mp hb).2]; exact hi,
      by rw [(mem_filter.mp hx').2]; exact hii⟩
  have h7 := seven_dvd hprime
  have hmin := (min_div hn hd).resolve_right (by omega)
  have hd' := decompose hd hs
  have hrow (i : ZMod 5) : #(row hd A i) ≤ n/5 := by
    rw [← card_cast_fiber hd i]
    exact card_le_card (fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩)
  have hz (i : ZMod 5) (hi : i ≠ 0) :
      #(row hd A 0) + 2 * #(row hd A i) ≤ n/5 + 2*(n/35) ∨ #(row hd A 0) = 0 := by
    rcases (row hd A 0).eq_empty_or_nonempty with h|h
    · exact .inr (card_eq_zero.mpr h)
    have := zero_bound Nat.prime_five hd hf i hi h
    rw [hprime,sum_singleton] at this
    omega
  have hz₁ := hz 1 (by decide)
  have hz₂ := hz 2 (by decide)
  have h₁ := hrow 1
  have h₂ := hrow 2
  rcases (row hd A 1).eq_empty_or_nonempty with h|hb
  · have := card_eq_zero.mpr h
    omega
  rcases (row hd A 2).eq_empty_or_nonempty with h|hc
  · have := card_eq_zero.mpr h
    omega
  have hd₁ := double_bound hd 1 hb (by rwa [show (1:ZMod 5)+1 = 2 by decide])
    (hdbl 1 (by decide) (by decide))
  have hd₂ := double_bound hd 2 hc (by
    rw [show (2:ZMod 5)+2 = -1 by decide,← card_pos,row_symm hd hs]
    exact card_pos.mpr hb) (hdbl 2 (by decide) (by decide))
  rw [show (1:ZMod 5)+1 = 2 by decide] at hd₁
  rw [show (2:ZMod 5)+2 = -1 by decide,row_symm hd hs] at hd₂
  by_contra! hhigh
  have h0 : (row hd A 0).Nonempty := card_pos.mp (by omega)
  have hbig₁ : 5*(n/5) < 14*#(row hd A 1) := by omega
  have hbig₂ : 5*(n/5) < 14*#(row hd A 2) := by omega
  have hs₁ := seven_zero_bound hn hd hprime hf 1 (by decide) h0 hbig₁
    (by rwa [show (1:ZMod 5)+1 = 2 by decide]) (hdbl 1 (by decide) (by decide))
  have hs₂ := seven_zero_bound hn hd hprime hf 2 (by decide) h0 hbig₂
    (by rwa [show (2:ZMod 5)+2 = -1 by decide,row_symm hd hs])
    (hdbl 2 (by decide) (by decide))
  omega

end CoprimeOdd
