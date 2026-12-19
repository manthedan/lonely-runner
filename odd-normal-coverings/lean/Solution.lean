module

public import OddNormalCoverings

open Filter Equiv Finset

@[expose] public section

namespace OddNormalCoverings

/-! ## Unconditional results -/

theorem odd_bound (n : ℕ) [NeZero n] (ho : Odd n) (A : Finset (ZMod n)) (hf : Free A) :
    15 * A.card ≤ 7 * n := by
  -- A common prime downstairs also divides both lifts and the larger modulus.
  have hd : n ∣ 15*n := dvd_mul_left ..
  let π := ZMod.castHom hd (ZMod n)
  let B := univ.filter fun x : ZMod (15*n) => π x ∈ A
  have hb : Free B := by
    intro x hx y hy hz hc
    apply hf (π x) (mem_filter.mp hx).2 (π y) (mem_filter.mp hy).2
      (by rw [← map_add]; exact (mem_filter.mp hz).2)
    by_contra hh
    obtain ⟨p,hp,hg,hpn⟩ := Nat.Prime.not_coprime_iff_dvd.mp hh
    simp only [π, ZMod.castHom_apply, ZMod.cast_eq_val, ZMod.val_natCast,
      Nat.dvd_gcd_iff, Nat.dvd_mod_iff hpn] at hg
    exact Nat.not_coprime_of_dvd_of_dvd hp.one_lt (Nat.dvd_gcd hg.1 hg.2) (hpn.trans hd) hc
  have hodd : Odd (15*n) := (by decide : Odd 15).mul ho
  have h := Rank.fifteen_bound hodd (dvd_mul_right 15 n) hb
  have hc : #B = #A * 15 := by
    rw [show #B = #A * (15*n/n) from card_cast_filter hd A,
      Nat.mul_div_cancel _ (NeZero.pos n)]
  omega

theorem odd_equality (n : ℕ) [NeZero n] (ho : Odd n) (A : Finset (ZMod n)) :
    Free A ∧ 15 * A.card = 7 * n ↔
      15 ∣ n ∧ A = multiples n 3 ∪ multiples n 5 := by
  constructor
  · rintro ⟨hf,he⟩
    have hd : 15 ∣ n := by omega
    exact ⟨hd,Rank.fifteen_rigidity ho hd hf he.ge⟩
  · rintro ⟨hd,rfl⟩
    exact Rank.fifteen_example hd

theorem odd_sparse (ε : ℝ) (hε : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ (n : ℕ) [NeZero n], Odd n → ∀ A : Finset (ZMod n),
      ((triples A).card : ℝ) ≤ δ * n^2 →
      (A.card : ℝ) ≤ (7 / 15 + ε) * n := by
  -- Remove at the original order, then apply the exact pullback bound.
  obtain ⟨_,δ,hδ,hr⟩ := directed_removal ε hε
  refine ⟨δ,hδ,?_⟩
  intro n inst ho A ha
  obtain ⟨S,hs,ht,he⟩ := hr n A ha
  have hc : (#(A \ S) : ℝ) + #S = #A := by exact_mod_cast card_sdiff_add_card_eq_card hs
  have hu : 15 * (#S : ℝ) ≤ 7 * n := by exact_mod_cast odd_bound n ho S ht.free
  linarith only [hc,hu,he]

theorem alternating_upper (n : ℕ) (ho : Odd n) (hd : 15 ∣ n) :
    15 * gamma n ≤ 4 * n + 30 := by
  have := upper_two_primes n 3 5 ho Nat.prime_three Nat.prime_five (by decide)
    (by omega) (by omega)
  omega

theorem alternating_upper_frequently (ε : ℝ) (hε : 0 < ε) :
    ∃ᶠ n : ℕ in atTop, Odd n ∧ (gamma n : ℝ) ≤ (4 / 15 + ε) * n := upper_liminf ε hε

/-! ## Conditional result -/

theorem alternating_liminf (classification : PrimitiveTypes) :
    liminf (fun n : ℕ => (gamma n : ℝ) / n) (atTop ⊓ 𝓟 {n : ℕ | Odd n}) = 4 / 15 := by
  -- Compare 4/15 with the supremum of eventual lower bounds along odd degrees.
  rw [liminf_eq]
  refine csSup_eq_of_forall_le_of_forall_lt_exists_gt
    ⟨0, by rw [Set.mem_ofPred_eq]; exact Eventually.of_forall fun n => by positivity⟩ ?_ ?_
  · intro a ha
    apply le_of_forall_pos_le_add
    intro ε hε
    obtain ⟨n,⟨ho,hu⟩,hl⟩ := ((alternating_upper_frequently ε hε).and_eventually
      (eventually_inf_principal.mp ha)).exists
    exact (hl ho).trans ((div_le_iff₀ (Nat.cast_pos.mpr ho.pos)).mpr hu)
  · -- Every smaller value is exceeded by an eventual lower bound.
    intro w hw
    obtain ⟨a,hwa,ha⟩ := exists_between hw
    refine ⟨a,eventually_inf_principal.mpr ?_,hwa⟩
    obtain ⟨δ,hδ,hs⟩ := odd_sparse (2 * (4/15 - a)) (by linarith)
    filter_upwards [gamma_sparse classification δ hδ] with n hn
    intro ho
    change Odd n at ho
    let : NeZero n := ⟨ho.pos.ne'⟩
    obtain ⟨A,_,_,hc,_,ht⟩ := hn ho
    have hc' : (n : ℝ) + 1 ≤ #A + 2 * (gamma n : ℝ) := by exact_mod_cast hc
    apply (le_div_iff₀ (Nat.cast_pos.mpr ho.pos)).mpr
    linarith only [hc',hs n ho A ht]

end OddNormalCoverings
