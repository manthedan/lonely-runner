module

public import CoprimeOdd.SmallSeven

/-! A comparison at any prime two modulo three. If the other prime
tests cost little, every occupied triple of classes except (0,0,0)
has bounded total size. Translate by the heaviest class. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five Kneser
open scoped Pointwise

variable {n p : ℕ} [NeZero n] [NeZero p] {A : Finset (ZMod n)}

private lemma row_average (hp : 3 ≤ p) (a : ZMod p → ℕ) (L : ℕ)
    (hz : ∀ i, i ≠ 0 → a 0 + 2 * a i ≤ L)
    (ht : ∀ i j, i ≠ 0 → j ≠ 0 → i+j ≠ 0 → 0 < a i → 0 < a j → 0 < a (i+j) →
      a i + a j + a (i+j) ≤ L)
    (hs : ∀ i, a (-i) = a i) : 3 * ∑ i, a i ≤ p * L := by
  obtain ⟨i,_,hi⟩ := exists_max_image univ a univ_nonempty
  have hm (j : ZMod p) := hi j (mem_univ _)
  by_cases h : 3 * a i ≤ L
  · simpa [← mul_sum,ZMod.card] using sum_le_sum
      (s := univ) (f := fun j => 3 * a j) (g := fun _ => L) (fun j _ => by have := hm j; omega)
  by_cases h0 : i = 0
  · subst i
    have hsum := sum_le_sum (s := univ.erase (0 : ZMod p))
      (f := fun j => a 0 + 2 * a j) (g := fun _ => L) (fun j hj => hz j (mem_erase.mp hj).1)
    rw [sum_add_distrib,sum_const,← mul_sum,sum_const,card_erase_of_mem (mem_univ _),
      card_univ,ZMod.card,smul_eq_mul,smul_eq_mul] at hsum
    rw [← add_sum_erase _ _ (mem_univ 0)]
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hp
    have e : p-1 = 2+k := by omega
    rw [e] at hsum
    nlinarith [Nat.mul_le_mul_left k (show L ≤ 3*a 0 by omega),congrArg (· * L) hk]
  have hpair (j : ZMod p) : a i + a j + a (i+j) ≤ L := by
    have hi0 := hz i h0
    by_cases hj : j = 0
    · rw [hj,add_zero]; omega
    by_cases hij : i+j = 0
    · have he : j = -i := eq_neg_of_add_eq_zero_left (by rwa [add_comm])
      rw [hij,he,hs]; omega
    have := hm j
    have := hm (i+j)
    by_cases hj' : 0 < a j
    · by_cases hij' : 0 < a (i+j)
      · exact ht _ _ h0 hj hij (by omega) hj' hij'
      omega
    omega
  have hsum := sum_le_sum (s := univ) (fun j _ => hpair j)
  rw [sum_add_distrib,sum_add_distrib,sum_const,sum_const,card_univ,ZMod.card,
    smul_eq_mul,smul_eq_mul,show (∑ j, a (i+j)) = ∑ j, a j from
      Equiv.sum_comp (Equiv.addLeft i) a] at hsum
  have := Nat.mul_le_mul_left p (show L ≤ 3*a i by omega)
  nlinarith

omit [NeZero p] in
private lemma thin_min (hp : p.Prime) (hd : p ∣ n)
    (he : 2 * (∑ q ∈ n.primeFactors.erase p, n/q) ≤ n/p)
    (hn : ¬ n.Prime) : (n/p)/(n/p).minFac ≤ (n/p)/p := by
  have hne : n/p ≠ 1 := fun h => hn (by
    have h' := Nat.mul_div_cancel' hd
    rw [h,mul_one] at h'
    exact h' ▸ hp)
  let q := (n/p).minFac
  have hq : q.Prime := Nat.minFac_prime hne
  have hqn : q ∣ n := (Nat.minFac_dvd _).trans (Nat.div_dvd_of_dvd hd)
  apply Nat.div_le_div_left _ hp.pos
  by_contra! hlt
  have hm := mem_erase.mpr ⟨hlt.ne,hq.mem_primeFactors hqn (NeZero.ne n)⟩
  have h₁ : n/q ≤ ∑ r ∈ n.primeFactors.erase p, n/r :=
    single_le_sum (f := fun r => n/r) (fun _ _ => Nat.zero_le _) hm
  have h₂ : n/p ≤ n/q := Nat.div_le_div_left (a := n) hlt.le hq.pos
  have := Nat.div_pos (Nat.le_of_dvd (NeZero.pos _) hd) hp.pos
  omega

omit [NeZero p] in
theorem comparison_upper (hn : n.Coprime 6) (hp : p ∈ secondPrimes n)
    (he : 2 * (∑ q ∈ n.primeFactors.erase p, n/q) ≤ n/p)
    (hs : Symmetric A) (hf : Free A) : #A ≤ bound n := by
  by_cases hpr : n.Prime
  · exact prime_upper hpr hf
  obtain ⟨hpp,hd,_⟩ := Nat.mem_primeFactors.mp (mem_filter.mp hp).1
  have : NeZero p := ⟨hpp.ne_zero⟩
  have hp3 : 3 ≤ p := by
    have h2 : p ≠ 2 := by
      rintro rfl
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) hd (by decide) hn
    have := hpp.two_le
    omega
  have hmin := thin_min hpp hd he hpr
  have hb : n + n/p ≤ 3 * bound n := by
    rw [bound_of_coprime hn,third_identity ⟨p,hp⟩]
    exact Nat.add_le_add_left (Nat.div_le_div_left (min'_le _ p hp)
      (Nat.prime_of_mem_primeFactors (mem_filter.mp (min'_mem _ ⟨p,hp⟩)).1).pos) _
  let f := ZMod.castHom hd (ZMod p)
  by_cases htr : ∃ x ∈ A, ∃ y ∈ A, x+y ∈ A ∧ f x ≠ 0 ∧ f y ≠ 0 ∧ f (x+y) ≠ 0
  · obtain ⟨x,hx,y,hy,hz,hx',hy',hz'⟩ := htr
    have hne (z : ZMod n) (h : f z ≠ 0) : ¬ p ∣ z.val := by
      unfold f at h
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,Ne,ZMod.natCast_eq_zero_iff] at h
    have := triple_away_upper hf hx hy hz (hne _ hx') (hne _ hy') (hne _ hz')
    omega
  by_cases hz : (row hd A 0).Nonempty
  swap
  · have h (x : ZMod n) (hx : x ∈ A) : f x ≠ 0 := fun e => hz ⟨x,mem_filter.mpr ⟨hx,e⟩⟩
    exact ordinary_upper hn fun x hx y hy hxy => htr ⟨x,hx,y,hy,hxy,h x hx,h y hy,h _ hxy⟩
  let a := fun i => #(row hd A i)
  let L := n/p + (n/p)/p
  have h0 (i) (hi : i ≠ 0) : a 0 + 2 * a i ≤ L := by
    have h := zero_bound hpp hd hf i hi hz
    have he' : 2 * ((∑ q ∈ n.primeFactors.erase p, n/q)/p) ≤ (n/p)/p := by
      apply (Nat.le_div_iff_mul_le hpp.pos).mpr
      rw [mul_assoc]
      exact (Nat.mul_le_mul_left 2 (Nat.div_mul_le_self ..)).trans he
    exact h.trans (Nat.add_le_add_left (max_le he' hmin) _)
  have ht (i j) (hi : i ≠ 0) (hj : j ≠ 0) (hij : i+j ≠ 0)
      (h₁ : 0 < a i) (h₂ : 0 < a j) (h₃ : 0 < a (i+j)) :
      a i + a j + a (i+j) ≤ L := by
    have hdis : Disjoint (row hd A i + row hd A j) (row hd A (i+j)) := by
      refine disjoint_left.mpr fun x hx hx' => ?_
      obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp hx
      exact htr ⟨u,(mem_filter.mp hu).1,v,(mem_filter.mp hv).1,(mem_filter.mp hx').1,
        by rw [(mem_filter.mp hu).2]; exact hi, by rw [(mem_filter.mp hv).2]; exact hj,
        by rw [(mem_filter.mp hx').2]; exact hij⟩
    obtain ⟨_,hP,hk⟩ := sum_period hd i j (card_pos.mp h₁) (card_pos.mp h₃) (card_pos.mp h₂) hdis
    have h₄ := card_le_card (extend (row hd A i) (zero_period (row hd A i + row hd A j)))
    have h₅ := card_le_card (extend (row hd A j) (zero_period (row hd A i + row hd A j)))
    unfold a L
    omega
  have hu := row_average hp3 a L h0 ht (row_symm hd hs)
  have ha : ∑ i, a i = #A := by
    simpa only [a,row,f,filter_true_of_mem (fun _ _ => mem_univ _)] using
      sum_card_fiberwise_eq_card_filter A univ f
  rw [ha,show p * L = n + p * (n/p/p) by unfold L; rw [mul_add,Nat.mul_div_cancel' hd]] at hu
  have := Nat.mul_div_le (n/p) p
  omega

end CoprimeOdd
