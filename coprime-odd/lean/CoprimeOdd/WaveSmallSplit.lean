module

public import CoprimeOdd.WaveSmallTests
public import CoprimeOdd.ThirdsSplit
public import CoprimeOdd.Trials

/-! Split the tests into two families. Counting their intersection
lets the two-translate argument bound the zero row more sharply. -/

@[expose] public section
namespace CoprimeOdd.Tests
open Finset Five SmallCycle ThirdsSplit
open scoped Pointwise

variable {n p : ℕ} [NeZero n] [NeZero p] {A : Finset (ZMod n)}
  {R U V : Finset ℕ}

def unionHits (n : ℕ) [NeZero n] (U : Finset ℕ) := U.biUnion (hits n)

omit [NeZero n] [NeZero p] in
lemma scaled {k : ℕ} (hp : 0 < p) (hu : k * (∑ q ∈ U, n/q) ≤ n) :
    k * cost n p U ≤ n/p := by
  apply (Nat.le_div_iff_mul_le hp).mpr
  rw [mul_assoc]
  refine (Nat.mul_le_mul_left k ?_).trans hu
  unfold cost
  rw [sum_mul]
  apply sum_le_sum
  intro q _
  rw [Nat.div_div_eq_div_mul,mul_comm p q,← Nat.div_div_eq_div_mul]
  exact Nat.div_mul_le_self ..

private lemma row_hits (hp : p.Prime) (hd : p ∣ n) (hu : U ⊆ n.primeFactors.erase p)
    (i : ZMod p) : #(row hd A i ∩ unionHits n U) ≤ cost n p U := by
  apply count hp hd hu i (fun _ h => (mem_filter.mp (mem_inter.mp h).1).2)
  intro y hy
  obtain ⟨q,hq,he⟩ := mem_biUnion.mp (mem_inter.mp hy).2
  exact ⟨q,hq,(mem_filter.mp he).2⟩

private lemma cross_hits (hp : p.Prime) (hd : p ∣ n) (hu : U ⊆ n.primeFactors.erase p)
    (hv : V ⊆ n.primeFactors.erase p) (hdis : Disjoint U V)
    (i : ZMod p) :
    #(row hd A i ∩ (unionHits n U ∩ unionHits n V)) ≤
      ∑ q ∈ U, ∑ r ∈ V, n/p/q/r := by
  let B := row hd A i
  let D := fun q r => (B ∩ hits n q) ∩ hits n r
  have hsub : B ∩ (unionHits n U ∩ unionHits n V) ⊆
      U.biUnion (fun q => V.biUnion (D q)) := by
    intro x hx
    obtain ⟨hx,h⟩ := mem_inter.mp hx
    obtain ⟨q,hq,hxq⟩ := mem_biUnion.mp (mem_inter.mp h).1
    obtain ⟨r,hr,hxr⟩ := mem_biUnion.mp (mem_inter.mp h).2
    exact mem_biUnion.mpr ⟨q,hq,mem_biUnion.mpr
      ⟨r,hr,mem_inter.mpr ⟨mem_inter.mpr ⟨hx,hxq⟩,hxr⟩⟩⟩
  refine ((card_le_card hsub).trans card_biUnion_le).trans (sum_le_sum ?_)
  intro q hq
  refine card_biUnion_le.trans (sum_le_sum ?_)
  intro r hr
  obtain ⟨hne,hqm⟩ := mem_erase.mp (hu hq)
  obtain ⟨hne',hrm⟩ := mem_erase.mp (hv hr)
  obtain ⟨hqp,hqd,_⟩ := Nat.mem_primeFactors.mp hqm
  obtain ⟨hrp,hrd,_⟩ := Nat.mem_primeFactors.mp hrm
  have hc := (Nat.coprime_primes hp hqp).mpr hne.symm
  have hc' := Nat.coprime_mul_iff_left.mpr
    ⟨(Nat.coprime_primes hp hrp).mpr hne'.symm,
      (Nat.coprime_primes hqp hrp).mpr (by rintro rfl; exact disjoint_left.mp hdis hq hr)⟩
  have hd' := hc'.mul_dvd_of_dvd_of_dvd (hc.mul_dvd_of_dvd_of_dvd hd hqd) hrd
  have : NeZero q := ⟨hqp.ne_zero⟩
  have : NeZero r := ⟨hrp.ne_zero⟩
  rcases (D q r).eq_empty_or_nonempty with he|⟨y,hy⟩
  · simp [he]
  rw [Nat.div_div_eq_div_mul,Nat.div_div_eq_div_mul,← mul_assoc,← card_cast_fiber hd' 0]
  apply card_le_card_of_injOn (· - y) _ sub_left_injective.injOn
  intro x hx
  obtain ⟨hx,hxr⟩ := mem_inter.mp hx
  obtain ⟨hy,hyr⟩ := mem_inter.mp hy
  obtain ⟨hx,hxq⟩ := mem_inter.mp hx
  obtain ⟨hy,hyq⟩ := mem_inter.mp hy
  refine mem_filter.mpr ⟨mem_univ _,(cast_zero hd' _).mpr
    (hc'.mul_dvd_of_dvd_of_dvd (hc.mul_dvd_of_dvd_of_dvd ?_ ?_) ?_)⟩
  · rw [← cast_zero hd,map_sub,(mem_filter.mp hx).2,(mem_filter.mp hy).2,sub_self]
  · rw [← cast_zero hqd,map_sub,(cast_zero hqd _).mpr (mem_filter.mp hxq).2,
      (cast_zero hqd _).mpr (mem_filter.mp hyq).2,sub_self]
  · rw [← cast_zero hrd,map_sub,(cast_zero hrd _).mpr (mem_filter.mp hxr).2,
      (cast_zero hrd _).mpr (mem_filter.mp hyr).2,sub_self]

private lemma weights {a b c l m : ℕ} (hl : 0 < l)
    (ha : (2*l+1)*a ≤ m) (hb : (2*l+1)*b ≤ m) (hc : (2*l+1)*c ≤ a)
    (hm : l ≤ m.minFac) :
    max (max (2*a) (a+b+2*c)) (max (2*b) (m/m.minFac)) ≤ m/l ∧ a+b ≤ m/l := by
  have h₁ : 2*a ≤ m/l := (Nat.le_div_iff_mul_le hl).mpr (by nlinarith)
  have h₂ : 2*b ≤ m/l := (Nat.le_div_iff_mul_le hl).mpr (by nlinarith)
  have h₃ : a+b+2*c ≤ m/l := by
    apply (Nat.le_div_iff_mul_le hl).mpr
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*l+1 by omega)
    have := Nat.mul_le_mul_left l ha
    have := Nat.mul_le_mul_left l hb
    have := Nat.mul_le_mul_left (2*l) hc
    linarith
  have h₄ := Nat.div_le_div_left (a := m) hm hl
  omega

lemma split_center {l : ℕ} (hp : p.Prime) (hd : p ∣ n) (hl : 0 < l)
    (hm : l ≤ (n/p).minFac)
    (hr : R ⊆ n.primeFactors.erase p) (hb : Blocks A (insert p R))
    {i : ZMod p} (hi : i ≠ 0) (ht : 3 * #(row hd A i) ≤ n/p + cost n p R)
    (huv : R = U ∪ V) (hdis : Disjoint U V)
    (hU : (2*l+1) * (∑ q ∈ U, n/q) ≤ n)
    (hV : (2*l+1) * (∑ q ∈ V, n/q) ≤ n) :
    #(row hd A 0) + 2 * #(row hd A i) ≤ n/p + (n/p)/l ∧
      3 * #(row hd A i) ≤ n/p + (n/p)/l := by
  have hu : U ⊆ n.primeFactors.erase p := (union_subset_iff.mp
    (show U ∪ V ⊆ n.primeFactors.erase p by rwa [← huv])).1
  have hv : V ⊆ n.primeFactors.erase p := (union_subset_iff.mp
    (show U ∪ V ⊆ n.primeFactors.erase p by rwa [← huv])).2
  have hc : (2*l+1)*(∑ q ∈ U, ∑ r ∈ V, n/p/q/r) ≤ cost n p U := by
    rw [mul_sum]
    apply sum_le_sum
    intro q hq
    have hq' := (Nat.prime_of_mem_primeFactors (mem_erase.mp (hu hq)).2).pos
    have h := scaled hq' (scaled hp.pos hV)
    exact h
  obtain ⟨h₁,h₂⟩ := weights hl (scaled hp.pos hU) (scaled hp.pos hV) hc hm
  rw [huv,cost,sum_union hdis] at ht
  change 3 * _ ≤ n/p + (cost n p U + cost n p V) at ht
  refine ⟨?_,ht.trans (Nat.add_le_add_left h₂ _)⟩
  let T := univ.filter fun u => ZMod.castHom hd (ZMod p) u = 0
  let S := row hd A 0
  let B := row hd A i
  have hT : #T = n/p := card_cast_fiber hd _
  have hs : S ⊆ T := filter_subset_filter _ (subset_univ _)
  have hD : B-B ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩
  have hblk : Blocked S B (unionHits n U) (unionHits n V) := by
    intro y hy z hz hyz
    obtain ⟨q,hq,hqy,hqz⟩ := blocked hd hb hi hy (mem_filter.mp hz).1 (mem_filter.mp hyz).1
    have hqd := Nat.dvd_of_mem_primeFactors (mem_erase.mp (hr hq)).2
    have hqyz : q ∣ (y+z).val := by
      rw [ZMod.val_add,Nat.dvd_mod_iff hqd]
      exact Nat.dvd_add hqy hqz
    have hhit {W : Finset ℕ} (hqw : q ∈ W) (u : ZMod n) (hqu : q ∣ u.val) :
        u ∈ unionHits n W := mem_biUnion.mpr ⟨q,hqw,mem_filter.mpr ⟨mem_univ _,hqu⟩⟩
    rw [huv,mem_union] at hq
    rcases hq with h|h
    · exact .inl ⟨hhit h _ hqy,hhit h _ hqz,hhit h _ hqyz⟩
    · exact .inr ⟨hhit h _ hqy,hhit h _ hqz,hhit h _ hqyz⟩
  have hclose (u) (hu : u ∈ T) (v) (hv : v ∈ T) : u+v ∈ T :=
    mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,zero_add]⟩
  have h := split_count hs hD hclose hblk (row_hits hp hd hu _) (row_hits hp hd hv _)
    (cross_hits hp hd hu hv hdis _) (row_hits hp hd hu _) (row_hits hp hd hv _)
    (cross_hits hp hd hu hv hdis _) (by unfold B; omega)
  rw [hT] at h
  exact h.trans (Nat.add_le_add_left h₁ _)

end CoprimeOdd.Tests
