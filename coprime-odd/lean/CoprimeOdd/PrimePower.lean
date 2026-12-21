module

public import CoprimeOdd.Middle

/-! At prime powers the full period and the exceptional sums can be
charged to disjoint subsets of the multiples of the prime. -/

@[expose] public section
namespace CoprimeOdd
open Finset Kneser
open scoped Pointwise

variable {n p k : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma primitive_label (hf : Free A) {x : ZMod n} (hx : x ∈ A)
    (hcop : x.val.Coprime n) : x ∉ A + A := by
  intro h
  obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp h
  obtain ⟨r,hr,hd,hn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf _ ha _ hb hx)
  obtain ⟨h₁,h₂⟩ := Nat.dvd_gcd_iff.mp hd
  have hd' : r ∣ (a+b).val := by
    rw [ZMod.val_add,Nat.dvd_mod_iff hn]
    exact Nat.dvd_add h₁ h₂
  exact Nat.not_coprime_of_dvd_of_dvd hr.one_lt hd' hn hcop

private lemma period_nonunit {D : Finset (ZMod n)} {x : ZMod n} (hx : x ∉ D)
    (hd : D.Nonempty) {y : ZMod n} (hy : y ∈ period D) : ¬ y.val.Coprime n := by
  intro hc
  have hu : IsUnit y := by
    simpa using (ZMod.isUnit_iff_coprime _ _).mpr hc
  obtain ⟨u,hu⟩ := hu
  obtain ⟨z,hz⟩ := hd
  have h (j : ℕ) : z + j • y ∈ D := by
    induction j with
    | zero => simpa
    | succ j ih =>
      rw [succ_nsmul,← add_assoc]
      exact mem_period.mp hy _ ih
  have he := h ((x-z) * (↑u⁻¹ : ZMod n)).val
  rw [nsmul_eq_mul,ZMod.natCast_zmod_val,← hu,mul_assoc,Units.inv_mul,mul_one,
    add_sub_cancel] at he
  exact hx he

theorem prime_power_bound (hp : p.Prime) (hd : p ∣ n) (he : n = p^k)
    (hf : Free A) : 3*A.card ≤ n + n/p := by
  have : NeZero p := ⟨hp.ne_zero⟩
  let T := univ.filter fun x : ZMod n => ZMod.castHom hd (ZMod p) x = 0
  have ht : T.card = n/p := card_cast_fiber hd 0
  have cop (y : ZMod n) (hy : y ∉ T) : y.val.Coprime n := by
    have hn : ¬ p ∣ y.val := by
      intro hy'
      apply hy
      refine mem_filter.mpr ⟨mem_univ _,?_⟩
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
    exact (congrArg (Nat.Coprime y.val) he).mpr (hp.coprime_pow_of_not_dvd hn)
  by_cases hs : A ⊆ T
  · have ha := (card_le_card hs).trans_eq ht
    have h2 := (Nat.mul_le_mul_right (n/p) hp.two_le).trans_eq (Nat.mul_div_cancel' hd)
    omega
  obtain ⟨x,hx,hxt⟩ := not_subset.mp hs
  have hxd := primitive_label hf hx (cop x hxt)
  let D := A+A
  let P := period D
  have ha : A.Nonempty := ⟨x,hx⟩
  have hP : P ⊆ T := by
    intro y hy
    by_contra hn
    exact period_nonunit hxd (add_nonempty.mpr ⟨ha,ha⟩) hy (cop y hn)
  have hi : A ∩ D ⊆ T := by
    intro y hy
    by_contra hn
    exact primitive_label hf (mem_inter.mp hy).1 (cop y hn) (mem_inter.mp hy).2
  have hdis : Disjoint P (A ∩ D) := by
    apply disjoint_left.mpr
    intro y hy hh
    have hxy : x+y ∈ D := mem_add.mpr ⟨_,hx,_,(mem_inter.mp hh).1,rfl⟩
    exact hxd (by simpa using mem_period.mp (period_neg hy) _ hxy)
  have hh := card_le_card (union_subset hP hi)
  rw [card_union_of_disjoint hdis,ht] at hh
  have h0 : #A ≤ #(A+P) := card_le_card (extend A (zero_period _))
  have h1 : #(A+P) + #(A+P) ≤ #D + #P := kneser ha ha
  have h2 := card_union_add_card_inter A D
  have h3 := card_le_univ (A ∪ D)
  rw [ZMod.card] at h3
  omega

end CoprimeOdd
