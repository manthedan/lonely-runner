module

public import CoprimeOdd.WaveSmallCycle

/-! Two tested primes. A triple supported on just the first prime
forces density at most one third in every nonzero class. -/

@[expose] public section
namespace CoprimeOdd
open Finset Five
open scoped Pointwise

variable {n l q : ℕ} [NeZero n] [NeZero l] [NeZero q] {A : Finset (ZMod n)}

def TwoBlocks {n : ℕ} (A : Finset (ZMod n)) (p q : ℕ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → (p ∣ x.val ∧ p ∣ y.val) ∨ (q ∣ x.val ∧ q ∣ y.val)

omit [NeZero l] [NeZero q] in
lemma blocks_of_pair (hf : Free A) (hp : n.primeFactors.erase l = {q}) : TwoBlocks A l q := by
  intro x hx y hy hz
  obtain ⟨r,hr,hg,hd⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx y hy hz)
  by_cases he : r = l
  · exact .inl (he ▸ Nat.dvd_gcd_iff.mp hg)
  have hm := mem_erase.mpr ⟨he,hr.mem_primeFactors hd (NeZero.ne n)⟩
  rw [hp,mem_singleton] at hm
  exact .inr (hm ▸ Nat.dvd_gcd_iff.mp hg)

namespace SmallCycle

omit [NeZero q] [NeZero l] in
lemma cast_zero (hd : l ∣ n) (x : ZMod n) :
    ZMod.castHom hd (ZMod l) x = 0 ↔ l ∣ x.val := by
  rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]

omit [NeZero q] in
omit [NeZero l] [NeZero q] in
lemma obstruction (hd : l ∣ n) (hqd : q ∣ n) (hp : TwoBlocks A l q) {i : ZMod l} (hi : i ≠ 0)
    {x y : ZMod n} (hx : x ∈ row hd A i) (hy : y ∈ A) (hz : x+y ∈ A) :
    ZMod.castHom hqd (ZMod q) x = 0 ∧ ZMod.castHom hqd (ZMod q) y = 0 := by
  obtain ⟨hx,hxi⟩ := mem_filter.mp hx
  rw [cast_zero,cast_zero]
  exact (hp x hx y hy hz).resolve_left fun h => hi (hxi.symm.trans ((cast_zero _ _).mpr h.1))

lemma double_row_card (hl : l.Prime) (hd : l ∣ n) (hq : q.Prime)
    (hqd : q ∣ n) (hne : q ≠ l) (i : ZMod l) (j : ZMod q) :
    #(row hqd (row hd univ i) j) ≤ n/l/q := by
  let S := row hqd (row hd univ i) j
  rcases S.eq_empty_or_nonempty with he|⟨y,hy⟩
  · change #S ≤ _
    simp [he]
  have hc := (Nat.coprime_primes hl hq).mpr hne.symm
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd hqd
  rw [Nat.div_div_eq_div_mul,← card_cast_fiber hd' 0]
  apply card_le_card_of_injOn (· - y) _ sub_left_injective.injOn
  intro x hx
  refine mem_filter.mpr ⟨mem_univ _,(cast_zero hd' _).mpr (hc.mul_dvd_of_dvd_of_dvd ?_ ?_)⟩
  · rw [← cast_zero hd,map_sub,(mem_filter.mp (mem_filter.mp hx).1).2,
      (mem_filter.mp (mem_filter.mp hy).1).2,sub_self]
  · rw [← cast_zero hqd,map_sub,(mem_filter.mp hx).2,(mem_filter.mp hy).2,sub_self]

lemma adjacent (hl : l.Prime) (hd : l ∣ n) (hq : q.Prime) (hqd : q ∣ n)
    (hne : q ≠ l) (hp : TwoBlocks A l q)
    {x y : ZMod n} (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hlx : l ∣ x.val) (hly : l ∣ y.val) (hqx : ¬ q ∣ x.val) (hqy : q ∣ y.val)
    (i : ZMod l) (hi : i ≠ 0) (j : ZMod q) (hj : j ≠ 0) :
    2 * #(row hqd (row hd A i) j) +
      #(row hqd (row hd A i) (j + ZMod.castHom hqd (ZMod q) x)) ≤ n/l/q := by
  let g := ZMod.castHom hqd (ZMod q)
  rw [← cast_zero hd] at hlx hly
  rw [← cast_zero hqd] at hqx hqy
  refine le_trans (packing (u := x) (v := x+y) ?_ ?_ ?_ ?_ ?_ ?_)
    (double_row_card hl hd hq hqd hne i (j+g x))
  · exact filter_subset_filter _ (filter_subset_filter _ (subset_univ _))
  · intro w hw
    obtain ⟨ha,he⟩ := mem_filter.mp hw
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp ha).2,hlx,add_zero]⟩,by rw [map_add,he]⟩
  · intro w hw
    obtain ⟨ha,he⟩ := mem_filter.mp hw
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,map_add,(mem_filter.mp ha).2,hlx,hly,add_zero,add_zero]⟩,by
      rw [map_add,map_add,he,hqy,add_zero]⟩
  · intro w hw hz'
    exact hqx (obstruction hd hqd hp hi (mem_filter.mp hw).1 hx
      (mem_filter.mp (mem_filter.mp hz').1).1).2
  · intro w hw hz'
    have := (obstruction hd hqd hp hi (mem_filter.mp hw).1 hz
      (mem_filter.mp (mem_filter.mp hz').1).1).2
    rw [map_add,hqy,add_zero] at this
    contradiction
  · intro w hw hz'
    rw [add_sub_cancel_left] at hz'
    exact hj ((mem_filter.mp hw).2.symm.trans (obstruction hd hqd hp hi
      (mem_filter.mp hw).1 hy (mem_filter.mp (mem_filter.mp hz').1).1).1)

end SmallCycle

open SmallCycle

omit [NeZero q] in
theorem single_other_triangle (hl : l.Prime) (hd : l ∣ n) (hq : q.Prime)
    (hqd : q ∣ n) (hq3 : 3 ≤ q) (hne : q ≠ l) (hs : Symmetric A) (hp : TwoBlocks A l q) {x y : ZMod n}
    (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hlx : l ∣ x.val) (hly : l ∣ y.val) (hqx : ¬ q ∣ x.val)
    (i : ZMod l) (hi : i ≠ 0) : 3 * #(row hd A i) ≤ n/l := by
  have : NeZero q := ⟨hq.ne_zero⟩
  let g := ZMod.castHom hqd (ZMod q)
  let B := row hd A i
  have ht : g x ≠ 0 := fun he => hqx ((cast_zero hqd x).mp he)
  have mixed {u : ZMod n} (hu : u ∈ A) (hv : x+u ∈ A)
      (hlu : l ∣ u.val) (hqu : q ∣ u.val) : 3 * #B ≤ n/l := by
    let a := fun j => #(row hqd B j)
    have h : ∑ j, a j = #B := by
      simpa only [a,row,g,filter_true_of_mem (fun _ _ => mem_univ _)] using
        sum_card_fiberwise_eq_card_filter B univ g
    rw [← h]
    refine (cycle hq hq3 a ht (n/l/q)
      (adjacent hl hd hq hqd hne hp hx hu hv hlx hlu hqx hqu i hi) ?_).trans
      (Nat.mul_div_le ..)
    intro j hj
    have h' := adjacent hl hd hq hqd hne hp (hs _ hx) (hs _ hu)
      (by rw [← neg_add]; exact hs _ hv)
      (by rw [← cast_zero hd,map_neg,neg_eq_zero,cast_zero]; exact hlx)
      (by rw [← cast_zero hd,map_neg,neg_eq_zero,cast_zero]; exact hlu)
      (by rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]; exact hqx)
      (by rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]; exact hqu) i hi j hj
    rw [map_neg] at h'
    exact h'
  by_cases hqy : q ∣ y.val
  · exact mixed hy hz hly hqy
  rw [← cast_zero hd] at hlx hly
  by_cases hqz : q ∣ (x+y).val
  · refine mixed (hs _ hz) (by rw [show x + -(x+y) = -y by abel]; exact hs _ hy) ?_ ?_
    · rw [← cast_zero hd,map_neg,map_add,hlx,hly,zero_add,neg_zero]
    · rw [← cast_zero hqd,map_neg,neg_eq_zero,cast_zero]
      exact hqz
  let T := univ.filter fun x => ZMod.castHom hd (ZMod l) x = i
  have hT : #T = n/l := card_cast_fiber hd _
  rw [← hT,show 3 * #(row hd A i) = 2 * #B + #B by unfold B; omega]
  refine packing (u := x) (v := x+y) (filter_subset_filter _ (subset_univ _)) ?_ ?_ ?_ ?_ ?_
  · intro w hw
    exact mem_filter.mpr ⟨mem_univ _,by rw [map_add,(mem_filter.mp hw).2,hlx,add_zero]⟩
  · intro w hw
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,map_add,(mem_filter.mp hw).2,hlx,hly,add_zero,add_zero]⟩
  · exact fun _ hw h => ht (obstruction hd hqd hp hi hw hx (mem_filter.mp h).1).2
  · exact fun _ hw h => hqz ((cast_zero hqd _).mp
      (obstruction hd hqd hp hi hw hz (mem_filter.mp h).1).2)
  · rw [add_sub_cancel_left]
    exact fun _ hw h => hqy ((cast_zero hqd _).mp
      (obstruction hd hqd hp hi hw hy (mem_filter.mp h).1).2)

end CoprimeOdd
