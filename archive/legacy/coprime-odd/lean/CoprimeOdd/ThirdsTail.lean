module

public import CoprimeOdd.ThirdsSplit
public import CoprimeOdd.Thirds
public import CoprimeOdd.Trials

/-! # Estimating the exceptional sets in each residue class modulo three -/

@[expose] public section
namespace CoprimeOdd
open Finset
open scoped Pointwise

namespace ThirdsSplit
variable {n p : ℕ} [NeZero n] {A : Finset (ZMod n)}

lemma hit_card (hd : 3 ∣ n) {d : ℕ} (h : d ∣ n) (hc : Nat.Coprime 3 d)
    {r : ZMod 3} {S : Finset (ZMod n)}
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = r) (he : ∀ x ∈ S, d ∣ x.val) :
    #S ≤ n / (3*d) := by
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd h
  have : NeZero d := ⟨(Nat.pos_of_dvd_of_pos h (NeZero.pos n)).ne'⟩
  rcases S.eq_empty_or_nonempty with hh|⟨y,hy⟩
  · simp [hh]
  rw [← card_cast_fiber hd' 0]
  apply card_le_card_of_injOn (fun x => x-y) _ (fun _ _ _ _ e => sub_left_inj.mp e)
  intro x hx
  refine mem_filter.mpr ⟨mem_univ _,?_⟩
  rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
  apply hc.mul_dvd_of_dvd_of_dvd
  · have h : ZMod.castHom hd (ZMod 3) (x-y) = 0 := by rw [map_sub,hr _ hx,hr _ hy,sub_self]
    rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
  · rw [← ZMod.natCast_eq_zero_iff, ZMod.natCast_val, ZMod.cast_sub h,
        ZMod.cast_eq_val, ZMod.cast_eq_val, (ZMod.natCast_eq_zero_iff _ _).mpr (he _ hx),
        (ZMod.natCast_eq_zero_iff _ _).mpr (he _ hy),sub_self]

def tail (n p : ℕ) := ∑ q ∈ (other n).erase p, n / (3*q)
def rest (n p : ℕ) [NeZero n] := ((other n).erase p).biUnion (hits n)

omit [NeZero n] in
lemma other_info (hp : p ∈ other n) : p.Prime ∧ p ∣ n ∧ Nat.Coprime 3 p := by
  obtain ⟨hne,hp⟩ := mem_erase.mp hp
  obtain ⟨hpr,hpd,_⟩ := Nat.mem_primeFactors.mp hp
  exact ⟨hpr,hpd,(Nat.coprime_primes Nat.prime_three hpr).mpr hne.symm⟩

lemma hit_bound (hd : 3 ∣ n) {r : ZMod 3} {S : Finset (ZMod n)}
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = r) (hp : p ∈ other n) :
    #(S ∩ hits n p) ≤ n / (3*p) := by
  obtain ⟨_,hpd,hpc⟩ := other_info hp
  exact hit_card hd hpd hpc (fun _ h => hr _ (mem_inter.mp h).1)
    (fun _ h => (mem_filter.mp (mem_inter.mp h).2).2)

lemma row_bounds (hd : 3 ∣ n) (hp : p ∈ other n) {r : ZMod 3} {S : Finset (ZMod n)}
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = r) :
    #(S ∩ hits n p) ≤ n / (3*p) ∧ #(S ∩ rest n p) ≤ tail n p ∧
      #(S ∩ (hits n p ∩ rest n p)) ≤ tail n p / p := by
  have cover (U : Finset (ZMod n)) :
      #(U ∩ rest n p) ≤ ∑ q ∈ (other n).erase p, #(U ∩ hits n q) := by
    refine (card_le_card ?_).trans (card_biUnion_le (t := fun q => U ∩ hits n q))
    intro x hx
    obtain ⟨hu,he⟩ := mem_inter.mp hx
    obtain ⟨q,hq,hx⟩ := mem_biUnion.mp he
    exact mem_biUnion.mpr ⟨q,hq,mem_inter.mpr ⟨hu,hx⟩⟩
  refine ⟨hit_bound hd hr hp,(cover S).trans (sum_le_sum fun q hq =>
    hit_bound hd hr (mem_erase.mp hq).2),?_⟩
  obtain ⟨hpp,hpd,hpc⟩ := other_info hp
  rw [← inter_assoc]
  apply (cover _).trans
  rw [Nat.le_div_iff_mul_le hpp.pos,sum_mul]
  apply sum_le_sum
  intro q hq
  obtain ⟨hne,hq⟩ := mem_erase.mp hq
  obtain ⟨hqp,hqd,hqc⟩ := other_info hq
  have hc := (Nat.coprime_primes hqp hpp).mpr hne
  have h := hit_card hd (hc.mul_dvd_of_dvd_of_dvd hqd hpd)
    (Nat.coprime_mul_iff_right.mpr ⟨hqc,hpc⟩) (S := S ∩ hits n p ∩ hits n q)
    (fun x hx => hr _ (mem_inter.mp (mem_inter.mp hx).1).1) (by
      intro x hx
      obtain ⟨hx,hq⟩ := mem_inter.mp hx
      exact hc.mul_dvd_of_dvd_of_dvd (mem_filter.mp hq).2 (mem_filter.mp (mem_inter.mp hx).2).2)
  rw [← Nat.mul_assoc,← Nat.div_div_eq_div_mul] at h
  exact (Nat.le_div_iff_mul_le hpp.pos).mp h

lemma prime_obstruction (hd : 3 ∣ n) (hf : Free A) {x y : ZMod n}
    (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hr : ZMod.castHom hd (ZMod 3) x = 1) :
    ∃ q ∈ other n, q ∣ x.val ∧ q ∣ y.val ∧ q ∣ (x+y).val := by
  obtain ⟨q,hq,hxy,hn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx y hy hz)
  obtain ⟨hqx,hqy⟩ := Nat.dvd_gcd_iff.mp hxy
  have hne : q ≠ 3 := by
    rintro rfl
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,(ZMod.natCast_eq_zero_iff _ _).mpr hqx] at hr
    exact zero_ne_one hr
  have hqz : q ∣ (x+y).val := by
    rw [ZMod.val_add,Nat.dvd_mod_iff hn]
    exact Nat.dvd_add hqx hqy
  exact ⟨q,mem_erase.mpr ⟨hne,hq.mem_primeFactors hn (NeZero.ne _)⟩,hqx,hqy,hqz⟩

lemma obstruct (hd : 3 ∣ n) (hf : Free A) {x y : ZMod n}
    (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hr : ZMod.castHom hd (ZMod 3) x = 1) :
    (x ∈ hits n p ∧ y ∈ hits n p ∧ x+y ∈ hits n p) ∨
    (x ∈ rest n p ∧ y ∈ rest n p ∧ x+y ∈ rest n p) := by
  obtain ⟨q,hq,hqx,hqy,hqz⟩ := prime_obstruction hd hf hx hy hz hr
  by_cases he : q = p
  · subst q
    left
    simpa [hits] using And.intro hqx (And.intro hqy hqz)
  have hmem : q ∈ (other n).erase p := mem_erase.mpr
    ⟨he,hq⟩
  have hit (u : ZMod n) (hu : q ∣ u.val) : u ∈ rest n p :=
    mem_biUnion.mpr ⟨q,hmem,mem_filter.mpr ⟨mem_univ _,hu⟩⟩
  exact .inr ⟨hit x hqx, hit y hqy, hit _ hqz⟩

/-- The three occupied classes and the full zero class. -/
lemma rows (hd : 3 ∣ n) (hs : Symmetric A) :
    ∃ S B C T : Finset (ZMod n),
      #A = #S + 2 * #B ∧ #T = n/3 ∧ S ⊆ T ∧ B - B ⊆ T ∧
      (∀ x ∈ T, ∀ y ∈ T, x+y ∈ T) ∧
      (∀ x ∈ S, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 0) ∧
      (∀ x ∈ B, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 1) ∧
      (∀ x ∈ C, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = -1) ∧ #C = #B := by
  let f := ZMod.castHom hd (ZMod 3)
  let T := univ.filter fun x => f x = 0
  let S := A.filter fun x => f x = 0
  let B := A.filter fun x => f x = 1
  let C := A.filter fun x => f x = -1
  have hc : -B = C := by
    ext x
    rw [mem_neg,mem_filter]
    constructor
    · rintro ⟨y,hy,rfl⟩
      exact ⟨hs _ (mem_filter.mp hy).1, by rw [map_neg,(mem_filter.mp hy).2]⟩
    · rintro ⟨hx,he⟩
      exact ⟨-x,mem_filter.mpr ⟨hs _ hx,by rw [map_neg,he,neg_neg]⟩,neg_neg _⟩
  have hcard : A.card = S.card + 2*B.card := by
    have hn := sum_card_fiberwise_eq_card_filter A univ f
    rw [filter_true_of_mem (fun _ _ => mem_univ _),
      show (univ : Finset (ZMod 3)) = {0,1,-1} by decide,
      sum_insert (by decide),sum_insert (by decide),sum_singleton] at hn
    change #S + (#B + #C) = #A at hn
    rw [← hc, card_neg] at hn
    omega
  have ht : T.card = n/3 := card_cast_fiber hd 0
  have hS : S ⊆ T := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hD : B - B ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩
  have hT : ∀ x ∈ T, ∀ y ∈ T, x+y ∈ T := by
    intro u hu v hv
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,zero_add]⟩
  exact ⟨S,B,C,T,hcard,ht,hS,hD,hT,fun _ h => mem_filter.mp h,
    fun _ h => mem_filter.mp h,fun _ h => mem_filter.mp h,hc ▸ card_neg _⟩

/-- Compare a translate of the one class with the minus-one class. -/
lemma translate_bound (hd : 3 ∣ n) {B C : Finset (ZMod n)}
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 1)
    (hc : ∀ x ∈ C, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = -1)
    (he : #C = #B) {x : ZMod n} (hx : x ∈ B) :
    2 * #B ≤ n/3 + #(B.filter fun y => x+y ∈ C) := by
  let D := B.image (x + ·)
  have hu : #(C ∪ D) ≤ n/3 := by
    rw [← card_cast_fiber hd (-1)]
    apply card_le_card
    intro y hy
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rcases mem_union.mp hy with hy|hy
    · exact (hc _ hy).2
    obtain ⟨z,hz,rfl⟩ := mem_image.mp hy
    change ZMod.castHom hd (ZMod 3) (x+z) = -1
    rw [map_add,(hb _ hx).2,(hb _ hz).2]
    decide
  have hi : C ∩ D ⊆ (B.filter fun y => x+y ∈ C).image (x + ·) := by
    intro z hz
    obtain ⟨ha,hh⟩ := mem_inter.mp hz
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hh
    exact mem_image.mpr ⟨y,mem_filter.mpr ⟨hy,ha⟩,rfl⟩
  have hi' := (card_le_card hi).trans card_image_le
  have he' : #D = #B := card_image_of_injective _ (add_right_injective x)
  have := card_union_add_card_inter C D
  omega

theorem tail_bound (hd : 3 ∣ n) (hp : p ∈ other n) (hs : Symmetric A) (hf : Free A) :
    let a := n / (3*p)
    let b := tail n p
    A.card ≤ n / 3 + max (max (2*a) (a+b+2*(b/p))) (max (2*b) ((n/3) / (n/3).minFac)) := by
  obtain ⟨S,B,C,T,hcard,ht,hS,hD,hT,hs',hb₀,hc₀,hcb⟩ := rows hd hs
  have hblocked : Blocked S B (hits n p) (rest n p) := by
    intro y hy z hz hh
    exact obstruct hd hf (hb₀ _ hy).1 (hs' _ hz).1
      (hb₀ _ hh).1 (hb₀ _ hy).2
  obtain ⟨ha,hb,hd'⟩ := row_bounds hd hp (S := S) (r := 0) (fun _ h => (hs' _ h).2)
  obtain ⟨ha',hb',hd''⟩ := row_bounds hd hp (S := B) (r := 1) (fun _ h => (hb₀ _ h).2)
  dsimp only
  rw [hcard,← ht]
  refine split_count hS hD hT hblocked ha hb hd' ha' hb' hd'' ?_
  rcases B.eq_empty_or_nonempty with hh|⟨x,hx⟩
  · simp [hh]
  rw [ht]
  refine (translate_bound hd hb₀ hc₀ hcb hx).trans ?_
  have hi : (B.filter fun y => x+y ∈ C) ⊆ (B ∩ hits n p) ∪ (B ∩ rest n p) := by
    intro y hy
    obtain ⟨hy,ha⟩ := mem_filter.mp hy
    rcases obstruct (p := p) hd hf (hb₀ _ hx).1 (hb₀ _ hy).1
        (hc₀ _ ha).1 (hb₀ _ hx).2 with h|h
    · exact mem_union_left _ (mem_inter.mpr ⟨hy,h.2.1⟩)
    · exact mem_union_right _ (mem_inter.mpr ⟨hy,h.2.1⟩)
  have hi' := (card_le_card hi).trans (card_union_le ..)
  omega

end ThirdsSplit
end CoprimeOdd
